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
import string
import urllib.parse

# PIP3 modules
import markdown_it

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
WRITING_STEM = re.compile(r"writing_(w[0-9]{2})_[a-z0-9_-]+")
DIGEST = re.compile(r"[0-9a-f]{64}")
CC_LICENSE = re.compile(r"CC-(BY(?:-NC)?(?:-SA|-ND)?)-(1\.0|2\.0|2\.5|3\.0|4\.0)")
PLACEHOLDERS = {"", "unknown", "unclear", "unverified", "unconfirmed", "n/a"}
BOOK_URL = "https://openstax.org/books/biology-2e/pages/1-introduction"
OPENSTAX_HOSTS = {"openstax.org", "www.openstax.org"}
REPORT_MARKER = "<!-- djot-slide-builder image credits for {}/{} -->"
HTML_MARKER = '<meta name="generator" content="djot-slide-builder image credits">'
HTML_TEMPLATE = pathlib.Path(__file__).with_suffix(".html.in")
# Masters whose public IDs differ from the standard lecture or writing number.
DECK_IDS = {
	"lect16b-cell_comm_4-response": "16B4",
	"lect16b-cell_comm_5-cell_death": "16B5",
	"writing_w00_intro_create_method": "W00-CREATE",
	"writing_w00_intro_parts_of_a_research_paper": "W00-PAPER",
	"writing_w01_w03_concept_maps": "W01-W03",
}
WRITING_LABELS = {
	"writing_w00_intro_create_method": "W00 \u2014 CREATE Method",
	"writing_w00_intro_parts_of_a_research_paper": "W00 \u2014 Parts of a Research Paper",
	"writing_w01_w03_concept_maps": "W01/W03 \u2014 Concept Maps",
	"writing_w02_find_a_paper": "W02 \u2014 Find a Paper",
	"writing_w04_draw_experiments": "W04 \u2014 Draw Experiments",
	"writing_w05_interpret_data": "W05 \u2014 Interpret Data",
	"writing_w06_next_experiment": "W06 \u2014 Next Experiment",
	"writing_w07_lab_write_your_own_paper": "W07 \u2014 Lab Paper",
	"writing_w09_data_visualization": "W09 \u2014 Data Visualization",
	"writing_w10_paper_retractions": "W10 \u2014 Paper Retractions",
}

# Keep course service URLs and local paths out of the public attribution fields.
PRIVATE_HOSTS = re.compile(
	r"\b(?:zoom\.(?:us|com)|discord\.(?:com|gg)|brightspace\.com|instructure\.com|"
	r"blackboard\.com|(?:classroom|docs|drive|meet)\.google\.com)\b", re.IGNORECASE)
PRIVATE_TEXT = re.compile(
	r"(?:\b(?:https?|file|mailto):|\bwww\.|\{\{course_url:|"
	r"(?:^|[\s(\"'])(?:/[a-z]|[a-z]:[\\/]|\.\./|~/)|"
	r"\b(?:_temp|assets|biol\d+|lect\d+|writing_assign)/)",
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
def credit_decks(course: pathlib.Path) -> list[pathlib.Path]:
	"""Include numbered writing masters in the figure credit reports."""
	writing = [path for path in sorted(course.glob("WRITING_ASSIGN/djot/*.djot"))
		if WRITING_STEM.fullmatch(path.stem)]
	return academic_decks(course) + slide_lib.djot_sources.root_sources(writing)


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
	"""Enumerate image locations in a parsed deck."""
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
	if (row.origin, row.license) == ("course", "course"):
		return ""
	if not usable_public_text(row.changes):
		return "missing or unsafe change notice"
	if (row.origin, row.license) in {("cc0", "CC0-1.0"), ("public-domain", "PD")}:
		return ""
	if row.origin in {"course", "cc"} and (CC_LICENSE.fullmatch(row.license) or row.license == "CC-BY-3.0-US"):
		if "-ND-" in row.license and row.changes.casefold() not in {"unchanged", "no changes"}:
			return "NoDerivatives change notice must confirm the work is unchanged"
		return ""
	return "license does not match origin or lacks a supported version"


#============================================
def evidence_review(rows: list[Evidence]) -> Review:
	"""Require one consistent decision across every component of a digest."""
	labels = {html.unescape(row.component).strip().casefold() for row in rows}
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
def placement_review(placement: Placement, by_digest: dict[str, Review], examples: set[str]) -> Review:
	"""Trust exact asset bytes and distinguish changed exemplars from entirely new images."""
	if placement.problem:
		return Review("review", placement.problem)
	if placement.sha256 in by_digest:
		return by_digest[placement.sha256]
	if placement.asset in examples:
		return Review("review", "asset bytes changed since evidence was recorded")
	return Review("review", "no evidence for asset digest")


#============================================
def public_text(value: str) -> str:
	"""Quote curated text as Markdown prose with its original visible characters."""
	return re.sub(r"([\\`*_\[\]<>&#!])", r"\\\1", html.unescape(value))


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
	"""Format a curated attribution with any applicable public change notice."""
	title = public_text(row.title).rstrip(".")
	creator = public_text(row.creator).rstrip(".")
	text = f"{title} by {creator}."
	if (row.origin, row.license) != ("course", "course") and specified(row.changes):
		changes = public_text(row.changes).rstrip(".")
		text += f" Change notice ({changes})."
	text += f" {license_credit(row.license)}."
	if row.origin != "course":
		text += f" {markdown_link('Original source', row.source)}."
	if row.component:
		text = f"{public_text(row.component)}. {text}"
	return text


#============================================
def openstax_material(row: Evidence) -> bool:
	"""Use the credited source or an explicit OpenStax attribution."""
	return row.origin != "course" and (urllib.parse.urlsplit(row.source).hostname in OPENSTAX_HOSTS
		or any(re.match(r"OpenStax\b", text, re.IGNORECASE) for text in (row.title, row.creator)))


#============================================
def openstax_biology_2e(row: Evidence) -> bool:
	"""Identify the edition from its original source or an explicit credit title."""
	if row.origin == "course":
		return False
	url = urllib.parse.urlsplit(row.source)
	return (url.hostname in OPENSTAX_HOSTS and "biology-2e" in url.path.split("/")) or (
		"openstax biology 2e" in row.title.casefold())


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
def course_title(course_name: str) -> str:
	"""Format the course directory name for display."""
	match = re.fullmatch(r"([a-z]+)([0-9]+)", course_name)
	title = f"{match[1].upper()} {match[2]}" if match else course_name.replace("_", " ").title()
	return title


#============================================
def deck_id(stem: str) -> str:
	"""Return the canonical lecture or writing ID for a master."""
	writing = WRITING_STEM.fullmatch(stem)
	short_id = writing[1] if writing else stem.split("-", 1)[0][4:]
	canonical_id = DECK_IDS.get(stem, short_id.upper())
	return canonical_id


#============================================
def writing_label(stem: str) -> str:
	"""Use the curated writing labels where available."""
	label = f"Writing {WRITING_LABELS.get(stem, deck_id(stem))}"
	return label


#============================================
def deck_masthead(course_name: str, stem: str) -> list[str]:
	"""Identify the master without copying any authored slide content."""
	label = writing_label(stem) if WRITING_STEM.fullmatch(stem) else f"Lecture {deck_id(stem)}"
	lines = [REPORT_MARKER.format(course_name, stem), "",
		f"# {course_title(course_name)} Open Lecture Content image credits for {label}",
		"", f"Deck `{stem}`", ""]
	return lines


#============================================
def markdown_body(reviewed: list[tuple[Placement, Review]]) -> str:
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
	lines = []
	if unresolved == 1:
		lines.extend(["One visible image placement requires review.", ""])
	elif unresolved:
		lines.extend([f"{unresolved} visible image placements require review.", ""])
	if not groups:
		lines.extend(["No approved image credits." if unresolved else "No visible image placements.", ""])
	all_credits = [row for rows in credits.values() for row in rows]
	if any("-NC" in row.license for row in all_credits):
		lines.extend(["Images marked NC carry a NonCommercial license.", ""])
	biology_2e = any(openstax_biology_2e(row) for row in all_credits)
	if biology_2e or any(openstax_material(row) for row in all_credits):
		lines.extend(["Access for free at openstax.org.", ""])
		if biology_2e:
			lines.extend([f"Access for free at <{BOOK_URL}>", ""])
	for digest, places in groups.items():
		label = slide_credit(places)
		rows = credits[digest]
		if len(rows) == 1:
			lines.append(f"- {label}. {component_credit(rows[0])}")
		else:
			lines.append(f"- {label}. Composite figure.")
			lines.extend(f"  - {component_credit(row)}" for row in rows)
	body = "\n".join(lines).rstrip() + "\n"
	return body


#============================================
def read_credit_titles(path: pathlib.Path) -> dict[str, str]:
	"""Load explicitly reviewed public lecture titles when a course provides them."""
	if not path.exists():
		return {}
	titles = {}
	with path.open(encoding="utf-8", newline="") as title_file:
		reader = csv.reader(title_file, delimiter="\t", strict=True)
		if next(reader, None) != ["stem", "title"]:
			raise ValueError(f"{path}: expected stem and title fields")
		for values in reader:
			if len(values) != 2:
				raise ValueError(f"{path}:{reader.line_num}: expected two fields")
			stem, title = values
			if not ACADEMIC_STEM.fullmatch(stem) or not usable_public_text(title):
				raise ValueError(f"{path}:{reader.line_num}: expected a lecture stem and public title")
			if stem in titles:
				raise ValueError(f"{path}:{reader.line_num}: duplicate lecture stem")
			titles[stem] = title.strip()
	return titles


#============================================
def public_html(course: pathlib.Path, deck_bodies: dict[str, str]) -> str:
	"""Render public deck sections from the same vetted text as the Markdown reports."""
	titles = read_credit_titles(course / "credit_titles.tsv")
	renderer = markdown_it.MarkdownIt("commonmark", {"html": False})
	nav: dict[str, list[str]] = {"Lectures": [], "Writing": []}
	section_ids = set()
	sections = []
	for stem, body in deck_bodies.items():
		canonical_id = deck_id(stem)
		section_id = canonical_id.lower()
		if section_id in section_ids:
			raise ValueError(f"Duplicate image credit deck ID: {section_id}")
		section_ids.add(section_id)
		if WRITING_STEM.fullmatch(stem):
			group, label = "Writing", writing_label(stem)
		else:
			group = "Lectures"
			label = f"{canonical_id} \u2014 {titles[stem]}" if stem in titles else canonical_id
		label = html.escape(label)
		nav[group].append(f'<li><a href="#{section_id}">{label}</a></li>')
		sections.append(f'<section class="deck" id="{section_id}"><h2>{label}</h2>\n'
			f'<div class="credits">{renderer.render(body)}</div>\n'
			'<p class="back"><a href="#contents">Back to contents &uarr;</a></p></section>')
	contents = "\n".join(f"<h3>{group}</h3>\n<ul>\n" + "\n".join(entries) + "\n</ul>"
		for group, entries in nav.items() if entries)
	template = string.Template(HTML_TEMPLATE.read_text(encoding="utf-8"))
	page = template.substitute(generator=HTML_MARKER, course=html.escape(course_title(course.name)),
		contents=contents, sections="\n".join(sections))
	return page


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
def generated_deck_report(path: pathlib.Path, course_name: str) -> bool:
	"""Identify credits generated for this course and filename."""
	if path.is_symlink() or not path.is_file():
		return False
	with path.open(encoding="utf-8", errors="replace") as report:
		return report.readline().rstrip("\n") == REPORT_MARKER.format(course_name, path.stem)


#============================================
def validate_output_directory(root: pathlib.Path, output: pathlib.Path) -> None:
	"""Reject redirected or non-directory report destinations."""
	if output.is_symlink() or (output.is_relative_to(root) and output.resolve() != output):
		raise ValueError(f"Redirected output directory: {output}")
	if output.exists() and not output.is_dir():
		raise ValueError(f"Expected an output directory: {output}")


#============================================
def validate_output(root: pathlib.Path, output: pathlib.Path, html_path: pathlib.Path,
		course_name: str, stems: set[str]) -> None:
	"""Check report ownership and destination paths before writing any files."""
	validate_output_directory(root, output)
	validate_output_directory(root, html_path.parent)
	if html_path.is_symlink() or (html_path.exists() and (
			not html_path.is_file() or html_path.stat().st_nlink != 1)):
		raise ValueError(f"Unsafe HTML credit target: {html_path}")
	if html_path.exists():
		with html_path.open(encoding="utf-8", errors="replace") as report:
			if HTML_MARKER not in report.read(512).splitlines():
				raise ValueError(f"Refusing to overwrite unrelated HTML credits: {html_path}")
	for stem in stems:
		path = output / f"{stem}.md"
		if path.is_symlink() or (path.exists() and (
				not generated_deck_report(path, course_name) or path.stat().st_nlink != 1)):
			raise ValueError(f"Refusing to overwrite unrelated or unsafe report: {path}")
	path = output / "placement_audit.tsv"
	if path.is_symlink() or (path.exists() and (not path.is_file() or path.stat().st_nlink != 1)):
		raise ValueError(f"Unsafe audit target: {path}")
	if path.exists():
		with path.open(encoding="utf-8", errors="replace", newline="") as audit_file:
			header = tuple(next(csv.reader(audit_file, delimiter="\t"), ()))
		if header != AUDIT_FIELDS:
			raise ValueError(f"Refusing to overwrite unrelated audit: {path}")
	for path in sorted(output.glob("*.md")):
		if path.stem not in stems and generated_deck_report(path, course_name):
			raise ValueError(
				f"Stale generated report for a removed deck: {path}; use a fresh output directory "
				"or move the stale report aside")


#============================================
def generate(root: pathlib.Path, course: pathlib.Path, evidence_path: pathlib.Path,
		output: pathlib.Path, html_path: pathlib.Path) -> None:
	"""Join the current source placements to evidence before creating any output files."""
	evidence = read_evidence(evidence_path)
	reviews = {digest: evidence_review(rows) for digest, rows in evidence.items()}
	examples = {row.asset for rows in evidence.values() for row in rows}
	deck_bodies: dict[str, str] = {}
	audit = []
	digests: dict[pathlib.Path, tuple[str, str]] = {}
	used = set()
	visible = 0
	unresolved = 0
	for path in credit_decks(course):
		if path.stem in deck_bodies:
			raise ValueError(f"Duplicate image credit deck stem: {path.stem}")
		placements = deck_placements(path, digests)
		reviewed = [(place, placement_review(place, reviews, examples)) for place in placements]
		deck_bodies[path.stem] = markdown_body(reviewed)
		audit.extend(audit_placement(place, review) for place, review in reviewed)
		used.update(place.sha256 for place in placements if place.sha256)
		visible += sum(place.visible_slide is not None for place in placements)
		unresolved += sum(place.visible_slide is not None and review.status != "retain"
			for place, review in reviewed)
	placement_count = len(audit)
	stale = stale_evidence(evidence, digests, root, used)
	output = pathlib.Path(os.path.abspath(output))
	html_path = pathlib.Path(os.path.abspath(html_path))
	validate_output(root, output, html_path, course.name, set(deck_bodies))
	page = public_html(course, deck_bodies)
	output.mkdir(parents=True, exist_ok=True)
	for stem, body in deck_bodies.items():
		report = "\n".join([*deck_masthead(course.name, stem), body])
		(output / f"{stem}.md").write_text(report, encoding="utf-8")
	with (output / "placement_audit.tsv").open("w", encoding="utf-8", newline="") as audit_file:
		writer = csv.writer(audit_file, delimiter="\t", lineterminator="\n")
		writer.writerow(AUDIT_FIELDS)
		writer.writerows(audit)
		writer.writerows(stale)
	html_path.write_text(page, encoding="utf-8")
	print(f"{len(deck_bodies)} decks. {placement_count} image placements, "
		f"{visible} visible.")
	print(f"{unresolved} visible placements and {len(stale)} evidence examples require review.")
	print(f"Reports written to {output}")
	print(f"Public HTML written to {html_path}")


#============================================
def main() -> None:
	"""Refresh image credits and the local placement audit for a course."""
	args = parse_args()
	root = slide_lib.djot_sources.repository_root()
	course = (root / args.course).resolve()
	if not course.is_relative_to(root) or not re.fullmatch(r"[a-z0-9_-]+", course.name):
		raise ValueError("Select a course directory inside the repository")
	evidence = args.evidence if args.evidence is not None else course / "artwork_evidence.tsv"
	output = args.output if args.output is not None else root / "output" / f"{course.name}_credits"
	html_directory = output if args.output is not None else output.parent
	generate(root, course, evidence, output, html_directory / f"{course.name}_image_credits.html")


if __name__ == "__main__":
	main()
