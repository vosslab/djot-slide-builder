#!/usr/bin/env python3
"""Print one random cool-day idea for a calendar date."""

# Standard library
import argparse
import calendar
import csv
import datetime
import json
import pathlib
import random
import re
import sys


ROSTER_PATH = pathlib.Path(__file__).resolve().parents[1] / "evergreen" / "cool_days.csv"
REQUIRED_FIELDS = frozenset({"month", "day", "year", "rule", "name", "hook", "source", "holiday"})
ORDINALS = {"first": 1, "second": 2, "third": 3, "fourth": 4, "last": -1}
WEEKDAYS = {"monday": 0, "tuesday": 1, "wednesday": 2, "thursday": 3, "friday": 4, "saturday": 5, "sunday": 6}
RULE_PATTERN = re.compile(r"(first|second|third|fourth|last) ([A-Za-z]+)")


def parse_date(raw_date: str) -> tuple[datetime.date, bool]:
	"""Validate a fixed or year-specific calendar date."""
	if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", raw_date):
		includes_year = True
	elif re.fullmatch(r"[0-9]{1,2}[-/][0-9]{1,2}", raw_date):
		raw_date = f"2000-{raw_date.replace('/', '-')}"
		includes_year = False
	else:
		raise argparse.ArgumentTypeError("date must use MM-DD, M/D, or YYYY-MM-DD")
	try:
		return datetime.datetime.strptime(raw_date, "%Y-%m-%d").date(), includes_year
	except ValueError as error:
		raise argparse.ArgumentTypeError("date must be a real calendar date") from error


def number(value: str, field: str, row_number: int, lower: int, upper: int) -> int | None:
	"""Return an optional bounded integer cell from the roster."""
	if not value:
		return None
	if not value.isascii() or not value.isdigit() or not lower <= int(value) <= upper:
		raise ValueError(f"row {row_number}: {field} must be {lower} through {upper}")
	return int(value)


def rule_date(rule: str, year: int, month: int, row_number: int) -> datetime.date:
	"""Resolve a supported yearly rule to its calendar date."""
	if rule == "Friday after Thanksgiving":
		if month != 11:
			raise ValueError(f"row {row_number}: Friday after Thanksgiving needs month 11")
		return rule_date("fourth Thursday", year, month, row_number) + datetime.timedelta(days=1)
	match = RULE_PATTERN.fullmatch(rule)
	if not match or match[2].lower() not in WEEKDAYS:
		raise ValueError(f"row {row_number}: unsupported rule {rule!r}")
	ordinal = ORDINALS[match[1]]
	weekday = WEEKDAYS[match[2].lower()]
	if ordinal == -1:
		day = calendar.monthrange(year, month)[1]
		day -= (datetime.date(year, month, day).weekday() - weekday) % 7
		return datetime.date(year, month, day)
	first_weekday = datetime.date(year, month, 1).weekday()
	day = 1 + (weekday - first_weekday) % 7 + 7 * (ordinal - 1)
	return datetime.date(year, month, day)


def load_ideas(date_value: datetime.date, includes_year: bool, include_holidays: bool) -> list[dict[str, str]]:
	"""Load, validate, and filter editable roster rows for one date."""
	try:
		with ROSTER_PATH.open(encoding="utf-8-sig", newline="") as roster_file:
			reader = csv.DictReader(roster_file, strict=True)
			if (
				reader.fieldnames is None
				or len(reader.fieldnames) != len(set(reader.fieldnames))
				or not REQUIRED_FIELDS.issubset(reader.fieldnames)
			):
				raise ValueError("roster header must include " + ", ".join(sorted(REQUIRED_FIELDS)))
			rows = list(reader)
	except (OSError, UnicodeError, csv.Error) as error:
		raise ValueError(f"could not read {ROSTER_PATH}: {error}") from error

	# ASVS 2.2.1: validate spreadsheet cells before matching them to a date.
	ideas = []
	for row_number, row in enumerate(rows, start=2):
		if None in row:
			raise ValueError(f"row {row_number}: too many cells")
		values = {field: (row.get(field) or "").strip() for field in REQUIRED_FIELDS}
		if not any(values.values()):
			continue
		if not all(values[field] for field in ("month", "name", "hook", "source")):
			raise ValueError(f"row {row_number}: month, name, hook, and source are required")
		month = number(values["month"], "month", row_number, 1, 12)
		day = number(values["day"], "day", row_number, 1, 31)
		year = number(values["year"], "year", row_number, 1, 9999)
		rule = values["rule"]
		if values["holiday"] not in ("", "yes"):
			raise ValueError(f"row {row_number}: holiday must be blank or yes")
		if day is not None:
			try:
				datetime.date(year or 2000, month, day)
			except ValueError as error:
				raise ValueError(f"row {row_number}: invalid month and day") from error
			if rule:
				raise ValueError(f"row {row_number}: fixed dates cannot have a rule")
		elif not rule:
			raise ValueError(f"row {row_number}: day or rule is required")
		elif year is not None:
			raise ValueError(f"row {row_number}: rule rows cannot have a year")

		if values["holiday"] == "yes" and not include_holidays:
			continue
		if month != date_value.month:
			continue
		if rule:
			matches = includes_year and rule_date(rule, date_value.year, month, row_number) == date_value
		else:
			matches = day == date_value.day and (year is None or (includes_year and year == date_value.year))
		if matches:
			ideas.append({field: values[field] for field in ("name", "hook", "source")})
	if not ideas:
		label = date_value.isoformat() if includes_year else date_value.strftime("%m-%d")
		raise ValueError(f"no cool-day ideas are recorded for {label}")
	return ideas


def parse_args() -> argparse.Namespace:
	"""Return command-line arguments."""
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("date", type=parse_date, help="calendar date as MM-DD, M/D, or YYYY-MM-DD")
	parser.add_argument("--include-holidays", action="store_true", help="include U.S. and cultural holidays")
	return parser.parse_args()


def main() -> None:
	"""Select and print a cool-day idea."""
	args = parse_args()
	date_value, includes_year = args.date
	try:
		ideas = load_ideas(date_value, includes_year, args.include_holidays)
	except ValueError as error:
		raise SystemExit(str(error)) from error
	json.dump(random.choice(ideas), sys.stdout, ensure_ascii=True)
	sys.stdout.write("\n")


if __name__ == "__main__":
	main()
