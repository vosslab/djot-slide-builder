#!/usr/bin/env python3
"""Generate Open Lecture Content image credits and a local audit from reviewed evidence."""

# Standard Library
import argparse
import collections
import csv
import dataclasses
import hashlib
import html
import os
import pathlib
import re
import sys
import urllib.parse

# Local Modules
import slide_lib.djot_parser
import slide_lib.djot_sources
import slide_lib.layout_source_facts
import slide_lib.native_model


EVIDENCE_FIELDS = ("sha256", "asset", "component", "origin", "creator", "title", "source",
	"license", "changes", "evidence", "action")
AUDIT_FIELDS = ("record", "deck", "source_slide", "visible_slide", "hidden", "image_on_slide",
	"source_djot", "image_line", "asset", "sha256", "gif_fallback", "status", "reason", "slot", "role")
ACADEMIC_STEM = re.compile(r"lect([0-9]{2})[b-z]-[a-z0-9_-]+")
DIGEST = re.compile(r"[0-9a-f]{64}")
CC_LICENSE = re.compile(r"CC-(BY(?:-NC)?(?:-SA|-ND)?)-(1\.0|2\.0|2\.5|3\.0|4\.0)")
PLACEHOLDERS = {"", "unknown", "unclear", "unverified", "unconfirmed", "n/a"}
BOOK_URL = "https://openstax.org/details/books/biology-2e"
REPORT_MARKER = "<!-- djot-slide-builder image credits for {}/{} -->"
# These two masters share a title-page number and have distinct inventory IDs.
DECK_IDS = {
	"lect16b-cell_comm_4-response": "16B4",
	"lect16b-cell_comm_5-cell_death": "16B5",
}

# Keep course service URLs and local paths out of the public attribution fields.
PRIVATE_HOSTS = re.compile(
	r"(?:zoom\.(?:us|com)|discord\.(?:com|gg)|brightspace\.com|instructure\.com|"
	r"blackboard\.com|(?:classroom|docs|drive|meet)\.google\.com)\b", re.IGNORECASE)
PRIVATE_TEXT = re.compile(
	r"(?:\b(?:https?|file|mailto):|\bwww\.|\{\{course_url:|"
	r"(?:^|[\s(\"'])(?:/[a-z]|[a-z]:[\\/]|\.\./|~/)|\b(?:_temp|assets|biol\d+|lect\d+)/)",
	re.IGNORECASE)


@dataclasses.dataclass(frozen=True)
class Placement:
	"""One authored image use with both visible and source coordinates."""
	deck: str
	source_slide: int
	visible_slide: int | None
	image_on_slide: int
	source_djot: str
	image_line: int
	asset: str
	sha256: str
	gif_fallback: bool
	problem: str
	slot: str
	role: str


@dataclasses.dataclass(frozen=True)
class Evidence:
	"""One curated work or component of a composite."""
	sha256: str
	asset: str
	component: str
	origin: str
	creator: str
	title: str
	source: str
	license: str
	changes: str
	evidence: str
	action: str


@dataclasses.dataclass(frozen=True)
class Review:
	"""A digest decision and its component credits when every component is usable."""
	status: str
	reason: str
	credits: tuple[Evidence, ...] = ()


#============================================
def parse_args() -> argparse.Namespace:
	"""Use canonical course inputs unless a review run supplies disposable paths."""
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("-c", "--course", dest="course", type=pathlib.Path,
		default=pathlib.Path("biol301"),
		help="repository-relative course directory (default: biol301)")
	parser.add_argument("-e", "--evidence", dest="evidence", type=pathlib.Path,
		help="curated TSV (default: <course>/artwork_evidence.tsv)")
	parser.add_argument("-o", "--output", dest="output", type=pathlib.Path,
		help="report directory (default: output/<course>_credits)")
	return parser.parse_args()


#============================================
def academic_decks(course: pathlib.Path) -> list[pathlib.Path]:
	"""Find canonical academic masters and exclude announcement, archive and chapter files."""
	candidates = []
	for path in sorted(course.glob("LECT[0-9][0-9]/djot/*.djot")):
		match = ACADEMIC_STEM.fullmatch(path.stem)
		if match and path.parent.parent.name == f"LECT{match[1]}":
			candidates.append(path)
	decks = slide_lib.djot_sources.root_sources(candidates)
	if not decks:
		raise ValueError(f"No academic decks found under {course}")
	return decks


#============================================
def read_evidence(path: pathlib.Path) -> dict[str, list[Evidence]]:
	"""Reject malformed input before writing reports and collapse exact duplicate rows."""
	by_digest: dict[str, list[Evidence]] = collections.defaultdict(list)
	with path.open(encoding="utf-8-sig", newline="") as source_file:
		reader = csv.reader(source_file, delimiter="\t", strict=True)
		if tuple(next(reader, ())) != EVIDENCE_FIELDS:
			raise ValueError(f"{path}: expected evidence fields {' '.join(EVIDENCE_FIELDS)}")
		for values in reader:
			if len(values) != len(EVIDENCE_FIELDS) or any(re.search(r"[\x00-\x1f]", v) for v in values):
				raise ValueError(f"{path}:{reader.line_num}: expected single-line TSV fields")
			row = Evidence(*(value.strip() for value in values))
			if not DIGEST.fullmatch(row.sha256) or not safe_asset_name(row.asset):
				raise ValueError(f"{path}:{reader.line_num}: expected a SHA-256 and repository asset path")
			if row not in by_digest[row.sha256]:
				by_digest[row.sha256].append(row)
	return by_digest


#============================================
def safe_asset_name(value: str) -> bool:
	"""Recognize a stable repository-relative example path."""
	path = pathlib.PurePosixPath(value)
	return bool(path.parts and not path.is_absolute() and ".." not in path.parts
		and not re.search(r"[:\\]", value) and value == path.as_posix())


#============================================
def read_digest(path: pathlib.Path) -> tuple[str, str]:
	"""Fingerprint the same asset the builder uses and retain unavailable-asset diagnostics."""
	try:
		with path.open("rb") as source_file:
			return hashlib.file_digest(source_file, "sha256").hexdigest(), ""
	except FileNotFoundError:
		return "", "missing asset"
	except OSError:
		return "", "unreadable asset"


#============================================
def deck_placements(path: pathlib.Path,
		digests: dict[pathlib.Path, tuple[str, str]]) -> list[Placement]:
	"""Read physical image locations from the same native model the deck builder sees."""
	deck = slide_lib.djot_parser.parse_deck(path, expand_course_links=False)
	return image_placements(deck, digests)


#============================================
def image_placements(deck: slide_lib.native_model.Deck,
		digests: dict[pathlib.Path, tuple[str, str]]) -> list[Placement]:
	"""Enumerate placements in an already parsed academic deck."""
	placements = []
	visible_slide = 0
	for source_slide, slide in enumerate(deck.slides, 1):
		if not slide.hidden:
			visible_slide += 1
		regions = [("global", slide.blocks)] + [(cell.name, cell.blocks) for cell in slide.cells]
		images = [(block, slot) for slot, blocks in regions
			for block in slide_lib.layout_source_facts.descendant_blocks(blocks)
			if isinstance(block, slide_lib.native_model.Image)]
		images.sort(key=lambda item: item[0].location.line)
		for index, (image, slot) in enumerate(images, 1):
			asset, fallback, digest, problem = resolve_image(deck, image, digests)
			physical_source = image.location.path.relative_to(deck.repo_root).as_posix()
			placements.append(Placement(deck.path.stem, source_slide, None if slide.hidden else visible_slide,
				index, physical_source, image.location.line, asset, digest, fallback, problem,
				slot or "global", image.alt_text))
	return placements


#============================================
def resolve_image(deck: slide_lib.native_model.Deck, image: slide_lib.native_model.Image,
		digests: dict[pathlib.Path, tuple[str, str]]) -> tuple[str, bool, str, str]:
	"""Resolve native local images, including a missing GIF's WebP source."""
	try:
		path, fallback = slide_lib.djot_sources.image_asset(deck, image)
	except ValueError:
		return image.source, False, "", "invalid image path"
	if not path.is_relative_to(deck.repo_root):
		return image.source, False, "", "asset outside repository"
	if path not in digests:
		digests[path] = read_digest(path)
	digest, problem = digests[path]
	return path.relative_to(deck.repo_root).as_posix(), fallback, digest, problem


#============================================
def specified(value: str) -> bool:
	"""Recognize the empty and unknown labels used in the evidence table."""
	return html.unescape(value).partition(";")[0].strip().casefold() not in PLACEHOLDERS


#============================================
def usable_public_text(value: str) -> bool:
	"""Keep attribution labels in plain text, with URLs in the source field."""
	plain = html.unescape(value)
	return (specified(value) and not PRIVATE_TEXT.search(plain) and not PRIVATE_HOSTS.search(plain)
		and not re.search(r"[\x00-\x1f\x7f-\x9f]", plain))


#============================================
def public_source(value: str) -> bool:
	"""Check the syntax of an external source and exclude course and credential links."""
	if re.search(r"[\s<>\\\x00-\x1f\x7f-\x9f]", value):
		return False
	try:
		url = urllib.parse.urlsplit(value)
	except ValueError:
		return False
	host = url.netloc.lower()
	if (url.scheme != "https" or not re.fullmatch(r"(?:[a-z0-9-]+\.)+[a-z]{2,}", host)
			or PRIVATE_HOSTS.search(host) or host.endswith((".internal", ".local", ".localhost"))):
		return False
	location = urllib.parse.unquote(html.unescape(f"{url.path}?{url.query}#{url.fragment}"))
	return not re.search(r"[<>\\\x00-\x1f\x7f-\x9f]|://|/(?:d2l|invite|login)/|"
		r"[?&#](?:[^=&#]*token|key|pwd|password|session|sig|signature)=", location, re.IGNORECASE)


#============================================
def evidence_problem(row: Evidence) -> str:
	"""Check a curator's disposition and the fields needed for attribution."""
	if row.origin not in {"course", "cc", "cc0", "public-domain", "review"}:
		return "invalid origin"
	if row.action not in {"retain", "replace", "hold"}:
		return "invalid action"
	if row.action != "retain":
		return "evidence calls for " + row.action
	if row.origin == "review" or not row.evidence.strip() or not specified(row.source):
		return "reviewed source and evidence required"
	if not usable_public_text(row.creator) or not usable_public_text(row.title):
		return "missing or unsafe creator/title"
	if row.component and not usable_public_text(row.component):
		return "unsafe component label"
	if row.origin != "course" and not public_source(row.source):
		return "external source requires a public HTTPS landing page"
	if (row.origin, row.license) == ("course", "course") and not specified(row.changes):
		return ""
	if not usable_public_text(row.changes):
		return "missing or unsafe change notice"
	if (row.origin, row.license) in {("course", "course"), ("cc0", "CC0-1.0"), ("public-domain", "PD")}:
		return ""
	if row.origin in {"course", "cc"} and (CC_LICENSE.fullmatch(row.license) or row.license == "CC-BY-3.0-US"):
		if "-ND-" in row.license and row.changes.casefold() not in {"unchanged", "no changes"}:
			return "NoDerivatives change notice must confirm the work is unchanged"
		return ""
	return "license does not match origin or lacks a supported version"


#============================================
def evidence_review(rows: list[Evidence]) -> Review:
	"""Require one consistent decision across every component of a digest."""
	labels = {html.unescape(row.component).casefold() for row in rows}
	if len({row.asset for row in rows}) != 1 or len(labels) != len(rows):
		return Review("review", "conflicting evidence rows for digest")
	if len(rows) > 1 and "" in labels:
		return Review("review", "composite requires a label on every component")
	problems = []
	for row in rows:
		problem = evidence_problem(row)
		if problem:
			problems.append(f"{row.component} ({problem})" if row.component else problem)
	if problems:
		actions = {row.action for row in rows}
		status = "replace" if "replace" in actions else "hold" if "hold" in actions else "review"
		reasons = " | ".join(problems)
		return Review(status, reasons)
	return Review("retain", "", tuple(rows))


#============================================
def placement_review(placement: Placement, by_digest: dict[str, Review],
		example_digests: dict[str, set[str]]) -> Review:
	"""Trust exact asset bytes and distinguish changed exemplars from entirely new images."""
	if placement.problem:
		return Review("review", placement.problem)
	if placement.sha256 in by_digest:
		return by_digest[placement.sha256]
	if placement.asset in example_digests:
		return Review("review", "asset bytes changed since evidence was recorded")
	return Review("review", "no evidence for asset digest")


#============================================
def public_text(value: str) -> str:
	"""Quote curated text as Markdown prose with its original visible characters."""
	return re.sub(r"([\\`*_\[\]<>&#])", r"\\\1", html.unescape(value))


#============================================
def markdown_link(label: str, url: str) -> str:
	"""Write a CommonMark link that preserves literal URL parentheses and query separators."""
	return f"[{public_text(label)}](<{html.escape(url, quote=False)}>)"


#============================================
def license_credit(license_id: str) -> str:
	"""Render the exact license version beside its canonical Creative Commons URL."""
	match = CC_LICENSE.fullmatch(license_id)
	if match:
		terms, version = match.groups()
		return markdown_link(f"CC {terms} {version}",
			f"https://creativecommons.org/licenses/{terms.lower()}/{version}/")
	if license_id == "CC-BY-3.0-US":
		return markdown_link("CC BY 3.0 US", "https://creativecommons.org/licenses/by/3.0/us/")
	if license_id == "CC0-1.0":
		return markdown_link("CC0 1.0", "https://creativecommons.org/publicdomain/zero/1.0/")
	if license_id == "PD":
		return "Public domain"
	if license_id == "course":
		return "Original course artwork"
	raise ValueError("Unsupported image credit license")


#============================================
def component_credit(row: Evidence) -> str:
	"""Format a curated attribution with the source, license, and change notice."""
	title = public_text(row.title).rstrip(".")
	creator = public_text(row.creator).rstrip(".")
	text = f"{title} by {creator}."
	if specified(row.changes):
		changes = public_text(row.changes).rstrip(".")
		text += f" Change notice ({changes})."
	text += f" {license_credit(row.license)}."
	if row.origin != "course":
		text += f" {markdown_link('Original source', row.source)}."
	if row.component:
		text = f"{public_text(row.component)}. {text}"
	return text


#============================================
def openstax_biology_2e(row: Evidence) -> bool:
	"""Identify the edition from its original OpenStax landing page."""
	if row.origin == "course":
		return False
	url = urllib.parse.urlsplit(row.source)
	return url.hostname in {"openstax.org", "www.openstax.org"} and (
		url.path.rstrip("/") in {"/books/biology-2e", "/details/books/biology-2e"}
		or url.path.startswith("/books/biology-2e/"))


#============================================
def slide_credit(places: list[Placement]) -> str:
	"""Group repeated placements and show source numbering where hidden slides shift it."""
	locations = list(dict.fromkeys((place.visible_slide, place.source_slide) for place in places))
	live = ", ".join(str(visible) for visible, _source in locations)
	label = "Slide" if len(locations) == 1 else "Slides"
	if any(visible != source for visible, source in locations):
		source = ", ".join(str(number) for _visible, number in locations)
		return f"{label} {live} (source {source})"
	return f"{label} {live}"


#============================================
def deck_masthead(course_title: str, deck: slide_lib.native_model.Deck) -> list[str]:
	"""Identify the master and use its visible title-slide subtitle as the topic."""
	stem = deck.path.stem
	short_id = stem.split("-", 1)[0][4:].upper()
	lecture = DECK_IDS.get(stem, short_id)
	lines = [f"# {course_title} Open Lecture Content image credits for Lecture {lecture}",
		"", REPORT_MARKER.format(stem), ""]
	opening_slide = next((slide for slide in deck.slides if not slide.hidden), None)
	if opening_slide is not None and opening_slide.layout_class == "title-slide":
		subtitle = next((slide_lib.djot_parser.visible_text(block.inlines) for block in opening_slide.blocks
			if isinstance(block, slide_lib.native_model.Heading) and block.level == 2), "")
		if usable_public_text(subtitle):
			lines.extend([public_text(subtitle), ""])
	lines.extend([f"Deck `{stem}`", ""])
	return lines


#============================================
def markdown(course_title: str, deck: slide_lib.native_model.Deck, reviewed: list[tuple[Placement, Review]]) -> str:
	"""Render only visible, approved attributions. Keep course evidence in the local index."""
	groups: dict[str, list[Placement]] = {}
	credits: dict[str, tuple[Evidence, ...]] = {}
	unresolved = 0
	for placement, review in reviewed:
		if placement.visible_slide is None:
			continue
		if review.status == "retain":
			groups.setdefault(placement.sha256, []).append(placement)
			credits[placement.sha256] = review.credits
		else:
			unresolved += 1
	lines = deck_masthead(course_title, deck)
	if unresolved == 1:
		lines.extend(["One visible image placement requires review.", ""])
	elif unresolved:
		lines.extend([f"{unresolved} visible image placements require review.", ""])
	if not groups and not unresolved:
		lines.extend(["No visible image placements.", ""])
	if any("-NC" in row.license for rows in credits.values() for row in rows):
		lines.extend(["Images marked NC carry a NonCommercial license.", ""])
	openstax_rows = [row for rows in credits.values() for row in rows if openstax_material(row)]
	if openstax_rows:
		lines.append("Access for free at openstax.org.")
		if any(openstax_biology_2e(row) for row in openstax_rows):
			lines.append(markdown_link("OpenStax Biology 2e", BOOK_URL))
		lines.append("")
	for digest, places in groups.items():
		label = slide_credit(places)
		rows = credits[digest]
		if len(rows) == 1:
			lines.append(f"- {label}. {component_credit(rows[0])}")
		else:
			lines.append(f"- {label}. Composite figure.")
			lines.extend(f"  - {component_credit(row)}" for row in rows)
	return "\n".join(lines).rstrip() + "\n"


#============================================
def audit_placement(placement: Placement, review: Review) -> tuple:
	"""Keep hidden placements and enough physical coordinates to repair evidence."""
	hidden = placement.visible_slide is None
	return ("placement", placement.deck, placement.source_slide, placement.visible_slide,
		"yes" if hidden else "no", placement.image_on_slide, placement.source_djot,
		placement.image_line, placement.asset, placement.sha256,
		"yes" if placement.gif_fallback else "no", review.status, review.reason,
		placement.slot, placement.role)


#============================================
def stale_evidence(evidence: dict[str, list[Evidence]],
		digests: dict[pathlib.Path, tuple[str, str]], root: pathlib.Path, used: set[str]) -> list[tuple]:
	"""Report stale example paths independently from still-correct matches by digest."""
	rows = []
	for digest, components in evidence.items():
		for asset in dict.fromkeys(row.asset for row in components):
			path = (root / asset).resolve()
			if path.is_relative_to(root):
				current, problem = digests[path] if path in digests else read_digest(path)
			else:
				current, problem = "", "example asset outside repository"
			reasons = []
			if current != digest:
				reasons.append(problem or "example asset bytes changed")
			if digest not in used:
				reasons.append("evidence digest has no current placement")
			if reasons:
				rows.append(("evidence", "", "", "", "", "", "", "", asset, digest, "", "review",
					" | ".join(reasons), "", ""))
	return rows


#============================================
def generated_deck_report(path: pathlib.Path, course_title: str) -> bool:
	"""Identify this tool's marked reports and its earlier fixed masthead."""
	if path.is_symlink() or not path.is_file():
		return False
	with path.open(encoding="utf-8", errors="replace") as report:
		heading = report.readline(1024).rstrip("\n")
		report.readline(1024)
		third_line = report.readline(1024).rstrip("\n")
	prefix = f"# {course_title} Open Lecture Content image credits"
	if heading.startswith(f"{prefix} for Lecture "):
		return third_line == REPORT_MARKER.format(path.stem)
	return heading == prefix and third_line == f"Lecture {path.stem[4:6]}."


#============================================
def warn_stale_reports(output: pathlib.Path, course_title: str, current: set[str]) -> None:
	"""Flag previous deck credits that have no corresponding master in this run."""
	for path in sorted(output.glob("*.md")):
		if (path.stem not in current and ACADEMIC_STEM.fullmatch(path.stem)
				and generated_deck_report(path, course_title)):
			print(f"Stale generated report {path} has no current academic master. "
				"Use a fresh output directory for a current-only report set.", file=sys.stderr)


#============================================
def validate_output(output: pathlib.Path, course_title: str, stems: set[str]) -> None:
	"""Reject unsafe output paths and files before creating or changing any reports."""
	path = output.absolute()
	for component in reversed((path, *path.parents)):
		if component.is_symlink() or (component.exists() and not component.is_dir()):
			raise ValueError(f"Unsafe output directory: {component}")
	for stem in stems:
		path = output / f"{stem}.md"
		if (path.is_symlink() or (path.exists() and
				(not generated_deck_report(path, course_title) or path.stat().st_nlink != 1))):
			raise ValueError(f"Refusing to overwrite unrelated or unsafe report: {path}")
	path = output / "placement_audit.tsv"
	if path.is_symlink() or (path.exists() and (not path.is_file() or path.stat().st_nlink != 1)):
		raise ValueError(f"Unsafe audit target: {path}")
	if path.exists():
		with path.open(encoding="utf-8", errors="replace", newline="") as audit_file:
			header = tuple(next(csv.reader(audit_file, delimiter="\t"), ()))
		if header not in (AUDIT_FIELDS, AUDIT_FIELDS[:-2]):
			raise ValueError(f"Refusing to overwrite unrelated audit: {path}")


#============================================
def generate(root: pathlib.Path, course: pathlib.Path, evidence_path: pathlib.Path,
		output: pathlib.Path) -> None:
	"""Join the current source placements to evidence before creating any output files."""
	evidence = read_evidence(evidence_path)
	reviews = {digest: evidence_review(rows) for digest, rows in evidence.items()}
	example_digests: dict[str, set[str]] = collections.defaultdict(set)
	for digest, rows in evidence.items():
		for row in rows:
			example_digests[row.asset].add(digest)
	deck_reports: dict[str, str] = {}
	audit = []
	digests: dict[pathlib.Path, tuple[str, str]] = {}
	used = set()
	visible = 0
	unresolved = 0
	numbered = re.fullmatch(r"([a-z]+)([0-9]+)", course.name)
	course_title = course.name.replace("_", " ").title()
	if numbered:
		course_title = f"{numbered[1].upper()} {numbered[2]}"
	decks = academic_decks(course, allow_empty=True)
	warn_stale_reports(output, course_title, {path.stem for path in decks})
	if not decks:
		raise ValueError(f"No academic decks found under {course}")
	for path in decks:
		deck = slide_lib.djot_parser.parse_deck(path, expand_course_links=False)
		placements = image_placements(deck, digests)
		reviewed = [(place, placement_review(place, reviews, example_digests)) for place in placements]
		deck_reports[path.stem] = markdown(course_title, deck, reviewed)
		audit.extend(audit_placement(place, review) for place, review in reviewed)
		used.update(place.sha256 for place in placements if place.sha256)
		visible += sum(place.visible_slide is not None for place in placements)
		unresolved += sum(place.visible_slide is not None and review.status != "retain"
			for place, review in reviewed)
	placement_count = len(audit)
	stale = stale_evidence(evidence, digests, root, used)
	validate_output(output, course_title, set(deck_reports))
	output.mkdir(parents=True, exist_ok=True)
	for stem, report in deck_reports.items():
		(output / f"{stem}.md").write_text(report, encoding="utf-8")
	with (output / "placement_audit.tsv").open("w", encoding="utf-8", newline="") as audit_file:
		writer = csv.writer(audit_file, delimiter="\t", lineterminator="\n")
		writer.writerow(AUDIT_FIELDS)
		writer.writerows(audit)
		writer.writerows(stale)
	print(f"{len(deck_reports)} academic decks. {placement_count} image placements, "
		f"{visible} visible.")
	print(f"{unresolved} visible placements and {len(stale)} evidence examples require review.")
	print(f"Reports written to {output}")


#============================================
def main() -> None:
	"""Refresh image credits and the local placement audit for an academic course."""
	args = parse_args()
	root = slide_lib.djot_sources.repository_root()
	course = (root / args.course).resolve()
	if not course.is_relative_to(root) or not re.fullmatch(r"[a-z0-9_-]+", course.name):
		raise ValueError("Select a course directory inside the repository")
	evidence = args.evidence if args.evidence is not None else course / "artwork_evidence.tsv"
	output = args.output if args.output is not None else root / "output" / f"{course.name}_credits"
	generate(root, course, evidence, output)


if __name__ == "__main__":
	main()
