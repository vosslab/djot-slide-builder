"""Preview or refresh the next Northern Illinois LEGO Train Club show in announcement decks."""

import argparse
import datetime
import difflib
import hashlib
import http.client
import io
import pathlib
import random
import re
import time
import urllib.error
import urllib.parse
import urllib.request
import zoneinfo

import lxml.etree
import lxml.html
import PIL.Image

import slide_lib.djot_sources
import slide_lib.refresh_podcast
import slide_lib.refresh_weather


PAGE_URL = "https://niltc.org/upcoming-shows"
FACEBOOK_URL = "https://www.facebook.com/NILTC/"
ASSETS = "shared/assets/niltc_shows"
TITLE = "# Northern Illinois LEGO Train Club"
MONTH_DATE = re.compile(r"^[A-Za-z]+ \d{1,2}, \d{4}")


def allowed_url(url: str) -> bool:
	"""Limit downloads and redirects to the two publisher sites and Facebook's image CDN."""
	parts = urllib.parse.urlsplit(url)
	host = parts.hostname or ""
	return (parts.scheme == "https" and parts.netloc == host and
		(host in {"niltc.org", "www.facebook.com"} or host.endswith(".fbcdn.net")))


class PublisherRedirect(urllib.request.HTTPRedirectHandler):
	def redirect_request(self, req: urllib.request.Request, fp: http.client.HTTPResponse,
			code: int, msg: str, headers: http.client.HTTPMessage, newurl: str) -> urllib.request.Request | None:
		if not allowed_url(newurl):
			raise ValueError("Show resource redirected outside the publisher's sites")
		return super().redirect_request(req, fp, code, msg, headers, newurl)


def download(url: str, limit: int) -> bytes:
	if not allowed_url(url):
		raise ValueError("Expected an official show resource")
	time.sleep(random.random())
	request = urllib.request.Request(url, headers={"User-Agent": "djot-slide-builder/1.0"})
	with urllib.request.build_opener(PublisherRedirect()).open(request, timeout=12) as response:
		data = response.read(limit + 1)
	if len(data) > limit:
		raise ValueError("Show resource exceeds its size limit")
	return data


def next_show(data: bytes, today: datetime.date) -> dict[str, str]:
	"""Select a listing through its final day, preserving each day's hours."""
	root = lxml.html.fromstring(data, parser=lxml.html.HTMLParser(encoding="utf-8", no_network=True))
	for heading in root.xpath("//article//h2"):
		days = []
		dates = []
		address = ""
		for element in heading.itersiblings():
			if element.tag == "h2":
				break
			if element.tag != "p":
				continue
			for br in element.xpath(".//br"):
				br.tail = "\n" + (br.tail or "")
			lines = [" ".join(line.split()) for line in element.text_content().splitlines() if line.strip()]
			for line in lines:
				match = MONTH_DATE.match(line)
				if match:
					dates.append(datetime.datetime.strptime(match[0], "%B %d, %Y").date())
					days.append(line)
			if lines and re.search(r"\b[A-Z]{2},?\s+\d{5}\b", lines[-1]):
				address = ", ".join(lines)
		if dates and max(dates) >= today:
			if not address:
				raise ValueError("Upcoming show has no published address")
			venue = " ".join(heading.text_content().split())
			slug = re.sub(r"[^a-z0-9]+", "-", venue.lower()).strip("-")
			return {"venue": venue, "days": "\n".join(days), "address": address,
				"key": f"{min(dates).isoformat()}-{slug}"}
	raise ValueError("No upcoming dated show found on the NILTC schedule")


def facebook_flyer_url(data: bytes, show: dict[str, str]) -> str | None:
	"""Accept an unambiguous image associated with the venue and opening date."""
	root = lxml.html.fromstring(data)
	day = datetime.date.fromisoformat(show["key"][:10])
	labels = (day.strftime("%B %-d"), day.strftime("%b %-d"), day.strftime("%-m/%-d"))
	matches = set()
	for img in root.xpath("//img[@src]"):
		posts = img.xpath('ancestor::*[self::article or @role="article"][1]')
		parent = posts[0] if posts else img.getparent()
		if parent is None:
			continue
		context = " ".join((img.get("alt", ""), parent.text_content())).casefold()
		url = img.get("src")
		if (show["venue"].casefold() in context and
				any(re.search(re.escape(label.casefold()) + r"(?!\d)", context) for label in labels)
				and allowed_url(url) and urllib.parse.urlsplit(url).hostname.endswith(".fbcdn.net")):
			matches.add(url)
	return matches.pop() if len(matches) == 1 else None


def encode_flyer(data: bytes) -> bytes:
	with PIL.Image.open(io.BytesIO(data), formats=("JPEG", "PNG", "WEBP")) as image:
		if image.width * image.height > 40_000_000:
			raise ValueError("Flyer exceeds 40 megapixels")
		image.thumbnail((1600, 1600))
		output = io.BytesIO()
		image.convert("RGB").save(output, format="WEBP", quality=90)
	return output.getvalue()


def public_flyer(show: dict[str, str]) -> bytes | None:
	try:
		url = facebook_flyer_url(download(FACEBOOK_URL, 3_000_000), show)
		if url:
			return encode_flyer(download(url, 12_000_000))
	except (OSError, ValueError, lxml.etree.ParserError, PIL.Image.DecompressionBombError) as error:
		print(f"Public flyer unavailable: {error}")
	return None


def update_source(source: str, slide: str) -> str:
	parts = re.split(r"(?m)(?=^=== (?:layout|include):)", source)
	parts = [part for part in parts if TITLE not in part.splitlines()]
	general = [i for i, part in enumerate(parts) if "# General Announcements" in part.splitlines()]
	if len(general) != 1:
		raise ValueError("Expected one General Announcements section")
	end = next((i for i in range(general[0] + 1, len(parts))
		if re.match(r"=== layout: (?:section|theend)\b", parts[i])), len(parts))
	parts.insert(end, slide)
	return "".join(parts)


def show_slide(show: dict[str, str], image: str, visitor_note: str) -> str:
	literal = slide_lib.refresh_podcast.djot_text
	rows = []
	full_dates = []
	for day in show["days"].splitlines():
		match = MONTH_DATE.match(day)
		date = datetime.datetime.strptime(match[0], "%B %d, %Y")
		times = day[match.end():].strip(" -\u2013\u2014")
		times = re.sub(r"\b(\d{1,2})(:\d{2})?\s*([ap])m?\b",
			lambda m: m[1] + (m[2] if m[2] and m[2] != ":00" else "") + m[3].lower() + "m",
			times, flags=re.I)
		times = re.sub(r"(?<=m)\s*[-\u2013\u2014]\s*(?=\d)", " to ", times)
		# Glenside advertises a 4pm Sunday finish for its December 2026 exhibit.
		if show["venue"] == "Glenside Library" and date.date() == datetime.date(2026, 12, 13) and times == "1pm to 5pm":
			times = "1pm to 4pm"
		full_dates.append(match[0])
		row = f"*{literal(date.strftime('%a, %b %-d'))}*"
		if times:
			row += f" from {literal(times)}"
		rows.append(row)
	hours = "\n\n".join(rows)
	notes = "\n".join(full_dates)
	visual = (f"![NILTC show flyer](repo:{ASSETS}/{image})" if image else
		"## Running LEGO trains\n\nSee the club's brick-built layout in person.")
	return (f"=== layout: two-panels\n\n{TITLE}\n\n@left\n\n## {literal(show['venue'])}\n\n"
		f"{hours}\n\n{literal(show['address'])}\n\n{visitor_note}"
		f"[niltc.org/upcoming-shows]({PAGE_URL})\n\n@right\n\n{visual}\n\n"
		f"@speaker-notes\n\n{notes}\n\n")


def refresh(paths: list[pathlib.Path], write: bool, flyer: pathlib.Path | None,
		today: datetime.date) -> None:
	show = next_show(download(PAGE_URL, 2_000_000), today)
	data = encode_flyer(flyer.read_bytes()) if flyer else public_flyer(show)
	key = show["key"]
	updates = []
	for path in paths:
		assets = slide_lib.djot_sources.repository_root(path) / ASSETS
		source = path.read_text()
		if data:
			name = f"{key}-{hashlib.sha256(data).hexdigest()[:16]}.webp"
		else:
			saved = sorted(assets.glob(f"{key}-*.webp"))
			name = next((p.name for p in saved if p.name in source), "")
			if not name and len(saved) == 1:
				name = saved[0].name
		note = assets / f"{key}.txt"
		visitor_note = note.read_text().strip() + "\n\n" if note.is_file() else ""
		updated = update_source(source, show_slide(show, name, visitor_note))
		print(f"{path.name}: {show['venue']} ({key[:10]}), flyer: {name or 'unavailable'}")
		print("".join(difflib.unified_diff(source.splitlines(True), updated.splitlines(True))), end="")
		updates.append((path, updated, source, assets / name))
	if write:
		for path, updated, original, asset in updates:
			if data and not asset.exists():
				slide_lib.refresh_podcast.save(asset, data)
			if updated != original:
				slide_lib.refresh_podcast.save(path, updated.encode())


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("decks", nargs="+", help="lect##a announcements files or lecture folders")
	parser.add_argument("--flyer", type=pathlib.Path, help="local image of the selected show's flyer")
	parser.add_argument("--write", action="store_true", help="save changes (default: preview)")
	args = parser.parse_args()
	paths = slide_lib.refresh_weather.announcement_paths(args.decks)
	today = datetime.datetime.now(zoneinfo.ZoneInfo("America/Chicago")).date()
	refresh(paths, args.write, args.flyer, today)


if __name__ == "__main__":
	main()
