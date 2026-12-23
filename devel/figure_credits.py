#!/usr/bin/env python3
"""Generate Open Lecture Content image credits and a local audit from reviewed evidence."""

# Standard Library
import csv
import html
import re
import argparse
import hashlib
import pathlib
import collections
import dataclasses
import urllib.parse

# Local Modules
import slide_lib.djot_parser
import slide_lib.djot_sources
import slide_lib.layout_source_facts
import slide_lib.native_model


EVIDENCE_FIELDS = ("sha256", "asset", "component", "origin", "creator", "title", "source",
	"license", "changes", "evidence", "action")
AUDIT_FIELDS = ("record", "deck", "source_slide", "visible_slide", "hidden", "image_on_slide",
	"source_djot", "image_line", "asset", "sha256", "gif_fallback", "status", "reason")
ACADEMIC_STEM = re.compile(r"lect([0-9]{2})[b-z]-[a-z0-9_-]+")
DIGEST = re.compile(r"[0-9a-f]{64}")
CC_LICENSE = re.compile(r"CC-(BY(?:-NC)?(?:-SA|-ND)?)-(1\.0|2\.0|2\.5|3\.0|4\.0)")
UNRESOLVED = {"", "unknown", "unclear", "unverified", "not recorded", "not applicable", "n/a"}
BOOK_URL = "https://openstax.org/books/biology-2e/pages/1-introduction"

# These common classroom and sharing hosts are not original public artwork sources.
PRIVATE_HOSTS = ("zoom.us", "discord.com", "discord.gg", "brightspace.com", "instructure.com",
	"blackboard.com", "docs.google.com", "drive.google.com", "classroom.google.com",
	"teams.microsoft.com")
PRIVATE_TEXT = re.compile(
	r"(?:\b(?:https?|file|mailto):|://|\{\{course_url:|(?:^|[\s'\"(])(?:/[a-z]|[a-z]:[\\/]|\.\./|~/)"
	r"|\b(?:LECT\d\d|_temp|assets|LOCAL_ONLY)/)", re.IGNORECASE)
PRIVATE_URL = re.compile(
	r"(?:/(?:d2l|invite|join|login|signin|sso)(?:/|$)"
	r"|(?:^|[?&#])(?:[^=&#]*(?:token|credential|signature)|access_key|api_key|auth|key|password"
	r"|pwd|secret|session)=)",
	re.IGNORECASE)
OPENSTAX_PROVENANCE = re.compile(
	r"(?:\b(?:from|credited to) (?:the )?OpenStax\b"
	r"|\bOpenStax(?:,?\s+Biology\s+2e)?[ ,]+(?:fig(?:ure)?\.?\s+\d|artwork))", re.IGNORECASE)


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
	parser.add_argument("-c", "--course", dest="course", type=pathlib.Path, default=pathlib.Path("biol301"),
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
def deck_placements(path: pathlib.Path, digests: dict[pathlib.Path, tuple[str, str]]) -> list[Placement]:
	"""Read physical image locations from the same native model the deck builder sees."""
	deck = slide_lib.djot_parser.parse_deck(path, expand_course_links=False)
	placements = []
	visible_slide = 0
	for source_slide, slide in enumerate(deck.slides, 1):
		if not slide.hidden:
			visible_slide += 1
		blocks = slide.blocks + tuple(block for cell in slide.cells for block in cell.blocks)
		images = [block for block in slide_lib.layout_source_facts.descendant_blocks(blocks)
			if isinstance(block, slide_lib.native_model.Image)]
		images.sort(key=lambda image: image.location.line)
		for index, image in enumerate(images, 1):
			asset, fallback, digest, problem = resolve_image(deck, image, digests)
			physical_source = image.location.path.relative_to(deck.repo_root).as_posix()
			placements.append(Placement(path.stem, source_slide, None if slide.hidden else visible_slide,
				index, physical_source, image.location.line, asset, digest, fallback, problem))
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
def usable_public_text(value: str) -> bool:
	"""Keep outbound credit labels to prose fields prepared for public attribution."""
	plain = html.unescape(value).strip()
	return bool(plain.casefold() not in UNRESOLVED and not PRIVATE_TEXT.search(plain)
		and not PRIVATE_URL.search(plain) and not re.search(r"[\x00-\x1f]", plain))


#============================================
def public_source(value: str) -> bool:
	"""Accept HTTPS landing URLs without user info, credentials or classroom provider links."""
	decoded = urllib.parse.unquote(html.unescape(value))
	if re.search(r"[\s<>`\\\x00-\x1f]", value) or re.search(r"[<>`\\\x00-\x1f]", decoded):
		return False
	try:
		url = urllib.parse.urlsplit(decoded)
	except ValueError:
		return False
	host = (url.hostname or "").rstrip(".")
	return bool(url.scheme == "https" and re.fullmatch(r"[a-z0-9.-]+\.[a-z]{2,}", host)
		and url.netloc.lower().rstrip(".") == host and not host.endswith((".local", ".invalid", ".test"))
		and not any(host == domain or host.endswith(f".{domain}") for domain in PRIVATE_HOSTS)
		and not PRIVATE_URL.search(decoded))


#============================================
def evidence_problem(row: Evidence) -> str:
	"""Check the data required to print an approved component credit."""
	if row.origin not in {"course", "cc", "cc0", "public-domain", "review"}:
		return "invalid origin"
	if row.action not in {"retain", "replace", "hold"}:
		return "invalid action"
	if row.action != "retain":
		return "evidence calls for " + row.action
	if row.origin == "review" or row.evidence.casefold() in UNRESOLVED:
		return "no affirmative evidence"
	if not usable_public_text(row.creator) or not usable_public_text(row.title):
		return "missing or unsafe creator/title"
	if row.component and not usable_public_text(row.component):
		return "unsafe component label"
	if row.origin == "course":
		if row.license != "course" or row.source.casefold() in UNRESOLVED:
			return "course authorship source or license missing"
		if row.changes and not usable_public_text(row.changes):
			return "unknown or unsafe change notice"
		return ""
	if not public_source(row.source):
		return "external source requires a public HTTPS landing page"
	if not usable_public_text(row.changes):
		return "external asset needs a known, public change notice"
	match = CC_LICENSE.fullmatch(row.license)
	if row.origin == "cc" and match:
		if match[1].endswith("-ND") and row.changes.casefold() not in {"unchanged", "no changes"}:
			return "NoDerivatives asset needs confirmation it is unchanged"
		return ""
	if (row.origin, row.license) in {("cc0", "CC0-1.0"), ("public-domain", "PD")}:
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
	problems = [evidence_problem(row) for row in rows]
	if any(problems):
		actions = {row.action for row in rows}
		status = "replace" if "replace" in actions else "hold" if "hold" in actions else "review"
		reasons = " | ".join(dict.fromkeys(problem for problem in problems if problem))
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
	return re.sub(r"([\\`*_\[\]<>&])", r"\\\1", html.unescape(value))


#============================================
def license_credit(license_id: str) -> str:
	"""Render the exact license version beside its canonical Creative Commons URL."""
	match = CC_LICENSE.fullmatch(license_id)
	if match:
		terms, version = match.groups()
		return f"CC {terms} {version} <https://creativecommons.org/licenses/{terms.lower()}/{version}/>"
	if license_id == "CC0-1.0":
		return "CC0 1.0 <https://creativecommons.org/publicdomain/zero/1.0/>"
	if license_id == "PD":
		return "Public domain"
	return "Original course artwork"


#============================================
def component_credit(row: Evidence) -> str:
	"""Format a curated attribution with the source, license, and change notice."""
	text = f"{public_text(row.title)} by {public_text(row.creator)}. {license_credit(row.license)}."
	if row.origin != "course":
		text += f" Source <{row.source}>."
	if row.changes:
		changes = public_text(row.changes).rstrip(".")
		text += f" Change notice ({changes})."
	if row.component:
		text = f"{public_text(row.component)}. {text}"
	return text


#============================================
def from_openstax(row: Evidence) -> bool:
	"""Recognize credited Biology 2e artwork, independent of the deck's concept citations."""
	if row.origin == "course":
		return False
	url = urllib.parse.urlsplit(row.source)
	context = f"{row.title} {row.evidence} {row.changes}"
	return bool((url.hostname in {"openstax.org", "www.openstax.org"}
		and url.path.startswith("/books/biology-2e/")) or "openstax" in row.creator.casefold()
		or OPENSTAX_PROVENANCE.search(context))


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
def markdown(course_title: str, stem: str, reviewed: list[tuple[Placement, Review]]) -> str:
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
	lines = [f"# {course_title} Open Lecture Content image credits", "", f"Lecture {public_text(stem)}.", ""]
	if unresolved:
		lines.extend([f"{unresolved} visible image placements require review.", ""])
	if not groups and not unresolved:
		lines.extend(["No visible image placements.", ""])
	if any("-NC" in row.license for rows in credits.values() for row in rows):
		lines.extend(["Images marked NC carry a NonCommercial license.", ""])
	if any(from_openstax(row) for rows in credits.values() for row in rows):
		lines.extend([f"Access for free at {BOOK_URL}", ""])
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
		"yes" if placement.gif_fallback else "no", review.status, review.reason)


#============================================
def stale_evidence(evidence: dict[str, list[Evidence]], digests: dict[pathlib.Path, tuple[str, str]],
		root: pathlib.Path, used: set[str]) -> list[tuple]:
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
					" | ".join(reasons)))
	return rows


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
	for deck in academic_decks(course):
		placements = deck_placements(deck, digests)
		reviewed = [(place, placement_review(place, reviews, example_digests)) for place in placements]
		deck_reports[deck.stem] = markdown(course_title, deck.stem, reviewed)
		audit.extend(audit_placement(place, review) for place, review in reviewed)
		used.update(place.sha256 for place in placements if place.sha256)
		visible += sum(place.visible_slide is not None for place in placements)
		unresolved += sum(place.visible_slide is not None and review.status != "retain"
			for place, review in reviewed)
	placement_count = len(audit)
	stale = stale_evidence(evidence, digests, root, used)
	output.mkdir(parents=True, exist_ok=True)
	for stem, report in deck_reports.items():
		(output / f"{stem}.md").write_text(report, encoding="utf-8")
	with (output / "placement_audit.tsv").open("w", encoding="utf-8", newline="") as audit_file:
		writer = csv.writer(audit_file, delimiter="\t", lineterminator="\n")
		writer.writerow(AUDIT_FIELDS)
		writer.writerows(audit)
		writer.writerows(stale)
	print(f"{len(deck_reports)} academic decks. {placement_count} image placements, {visible} visible.")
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
