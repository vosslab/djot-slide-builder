"""Build and publish the BIOL 301 worked examples with Concept Map Maker."""

import re
import csv
import sys
import html
import shutil
import string
import pathlib
import tempfile
import subprocess
import dataclasses

import slide_lib.djot_sources


_LECTURE_ANCHORS = {
	"w1_2020_1": "tomato",
	"w1_2024_2": "organoids",
	"w1_2023_2": "alzheimers",
}
_CSV_LINK = re.compile(r"^.*\[CSV\]\(maps/([a-zA-Z0-9_-]+)\.csv\)(.*)$", re.MULTILINE)
_ARTICLE_LINK = re.compile(r"&middot; \[([^\]]+)\]\((https://[^\s<>)]+)\)")
_DEFINITION = re.compile(r"^- \*\*(.+?)\*\* &mdash; (.+)$", re.MULTILINE)


@dataclasses.dataclass(frozen=True)
class _Example:
	"""The gallery fields maintained in one glossary section."""

	stem: str
	heading: str
	definitions: list[tuple[str, str]]
	article: tuple[str, str] | None


#============================================
def _read_glossary(path: pathlib.Path) -> list[_Example]:
	"""Collect the headings, CSV names, article citations and definitions."""
	sections = re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.MULTILINE)[1:]
	examples = []
	for section in sections:
		heading, _, body = section.partition("\n")
		csv_link = _CSV_LINK.search(body)
		definitions = _DEFINITION.findall(body)
		if csv_link is None or len(definitions) != 10:
			raise ValueError(f"{path.name}: {heading} needs a map CSV link and ten definitions")
		stem, citation = csv_link.groups()
		article = _ARTICLE_LINK.fullmatch(citation.strip())
		if citation.strip() and article is None:
			raise ValueError(f"{path.name}: {heading} needs an HTTPS article citation after the CSV link")
		examples.append(_Example(stem, heading, definitions, article.groups() if article else None))
	return examples


#============================================
def _text(value: str) -> str:
	"""Display Markdown character references while keeping their contents as text."""
	return html.escape(html.unescape(value))


#============================================
def _render_card(example: _Example, formats: tuple[str, ...], concepts: str, arrows: str) -> str:
	"""Render links for this batch and a disclosure with its vocabulary."""
	stem = example.stem
	anchor = _LECTURE_ANCHORS.get(stem, stem)
	year, _, title = example.heading.partition(" ")
	links = [f'<a href="{fmt}/{stem}.{fmt}">View {fmt.upper()}</a>' for fmt in formats]
	links.append(f'<a href="maps/{stem}.csv" download>Download CSV</a>')
	article = ""
	if example.article:
		credit, url = example.article
		article = f'<p class="article">Article &middot; <a href="{html.escape(url)}">{_text(credit)}</a></p>'
	definitions = "\n".join(
		f"<dt>{_text(term)}</dt><dd>{_text(definition)}</dd>"
		for term, definition in example.definitions
	)
	card = (
		f'<article class="card" id="{anchor}">\n'
		f'<p class="meta">{_text(year)} &middot; {_text(concepts)} concepts &middot; {_text(arrows)} arrows</p>\n'
		f"<h3>{_text(title)}</h3>\n{article}\n"
		f'<div class="actions">{" ".join(links)}</div>\n'
		f"<details><summary>Ten vocabulary definitions</summary><dl>\n{definitions}\n</dl></details>\n"
		"</article>"
	)
	return card


#============================================
def write_gallery(source: pathlib.Path, output: pathlib.Path, output_format: str,
		work_dir: pathlib.Path) -> None:
	"""Publish the index and CSV copies for a successful renderer batch."""
	formats = ("pdf", "svg") if output_format == "both" else (output_format,)
	examples = _read_glossary(source / "GLOSSARIES.md")
	report_path = output / "depth_report.csv"
	filename_column = formats[0].upper()
	with report_path.open(newline="", encoding="utf-8") as stream:
		report = csv.DictReader(stream)
		if not {filename_column, "Concepts", "Arrows"}.issubset(report.fieldnames or ()):
			raise ValueError(f"{report_path.name} does not match the {output_format} export")
		counts = {pathlib.Path(row[filename_column]).stem: (row["Concepts"], row["Arrows"]) for row in report}
	if len(examples) != len(counts) or {example.stem for example in examples} != counts.keys():
		raise ValueError("GLOSSARIES.md and depth_report.csv must list the same maps exactly once")

	priority = list(_LECTURE_ANCHORS)
	examples.sort(key=lambda example: priority.index(example.stem) if example.stem in priority else len(priority))
	navigation = []
	cards = []
	for example in examples:
		stem = example.stem
		for fmt in formats:
			artifact = output / fmt / f"{stem}.{fmt}"
			if not artifact.is_file():
				raise ValueError(f"Missing rendered map {artifact}")
		if stem in _LECTURE_ANCHORS:
			title = _text(example.heading.partition(" ")[2])
			navigation.append(f'<a href="#{_LECTURE_ANCHORS[stem]}">{title}</a>')
		cards.append(_render_card(example, formats, *counts[stem]))

	template = pathlib.Path(__file__).with_name("concept_map_gallery.html.in").read_text(encoding="utf-8")
	page = string.Template(template).substitute(
		count=len(cards), navigation="\n".join(navigation), cards="\n".join(cards),
	)
	work_dir.mkdir(exist_ok=True)
	with tempfile.TemporaryDirectory(dir=work_dir, prefix="concept-map-gallery-") as folder:
		staging = pathlib.Path(folder)
		for example in examples:
			name = f"{example.stem}.csv"
			shutil.copyfile(source / "maps" / name, staging / name)
		index = staging / "index.html"
		index.write_text(page, encoding="utf-8")
		downloads = output / "maps"
		downloads.mkdir(exist_ok=True)
		for staged_csv in staging.glob("*.csv"):
			staged_csv.replace(downloads / staged_csv.name)
		index.replace(output / index.name)


#============================================
def build_maps(cmm: pathlib.Path, output_format: str = "pdf") -> int:
	"""Run CMM's batch command and publish its gallery on success."""
	root = slide_lib.djot_sources.repository_root()
	source = root / "biol301/WRITING_ASSIGN/djot/concept_maps"
	output = root / "output/concept_maps"
	renderer = cmm / "devel/render_concept_maps.py"
	if not renderer.is_file():
		raise ValueError(f"Missing {renderer}. Use --cmm to select a checkout with batch export.")
	command = [sys.executable, str(renderer), str(source / "maps"), "--worked-examples",
		"--output", str(output), "--format", output_format]
	result = subprocess.run(command, cwd=cmm, check=False)
	if result.returncode == 0:
		write_gallery(source, output, output_format, root / "_temp")
		print(f"Built gallery at {output / 'index.html'}")
	return result.returncode
