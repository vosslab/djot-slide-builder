"""Generate Lecture 05C nucleobase figures with Ferrum 26.12.0.

Run from the repository root with python3 -m biol301.LECT05.chemistry.nucleic.
"""

import collections.abc
import pathlib
import xml.sax.saxutils

from lxml import etree

from biol301.chemistry import ferrum
from biol301.LECT03.chemistry.carbon import atp_parts


BIOL301 = pathlib.Path(__file__).resolve().parents[2]
LECT05 = BIOL301 / "LECT05/djot/assets/lect05c-nucleic"
LECT24 = BIOL301 / "LECT24/djot/assets/lect24b-prok_gene_expression"
SVG = "{http://www.w3.org/2000/svg}"

type Card = tuple[str, str, str, tuple[int, ...]]
PURINES = (
	("adenine", "Adenine (A)", "Purine: two rings", ()),
	("guanine", "Guanine (G)", "Purine: two rings", ()),
)
PYRIMIDINES = (
	("cytosine", "Cytosine (C)", "Pyrimidine: one ring", ()),
	("thymine", "Thymine (T)", "Pyrimidine: one ring", ()),
	("uracil", "Uracil (U)", "Pyrimidine: one ring", ()),
)
MODIFICATIONS = (
	(
		("n6-methyladenine", "N\u2076-Methyladenine", "N6: CH\u2083", (0,)),
		("5-methylcytosine", "5-Methylcytosine", "C5: CH\u2083", (0,)),
	),
	(
		("n2-methylguanine", "N\u00b2-Methylguanine", "N2: CH\u2083", (0,)),
		("5-hydroxymethylcytosine", "5-Hydroxymethylcytosine", "C5: CH\u2082OH", (0, 1)),
	),
)


def label(x: float, y: float, words: str, size: int, weight: int) -> str:
	"""Write a centered label using the course's diagram font."""
	content = xml.sax.saxutils.escape(words)
	result = (
		f'<text x="{x}" y="{y}" text-anchor="middle" fill="#20354A" '
		f'font-family="Atkinson Hyperlegible Next, Arial, sans-serif" '
		f'font-size="{size}" font-weight="{weight}">{content}</text>'
	)
	return result


def save(name: str, title: str, description: str, width: int, height: int, body: list[str],
	*, directory: pathlib.Path = LECT05) -> None:
	"""Save an accessible figure with a transparent canvas."""
	content = "\n".join(body)
	path = directory / f"{name}.drawn.svg"
	path.write_text(
		f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
		f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">\n'
		f'<title id="title">{title}</title>\n<desc id="description">{description}</desc>\n'
		f'{content}\n</svg>\n', encoding='ascii', errors='xmlcharrefreplace',
	)


def diagram(key: str, atom_indexes: tuple[int, ...]) -> etree._Element:
	marks = tuple((index, "#ECB6D1") for index in atom_indexes)
	return etree.fromstring(ferrum.molecule(key, skeletal=not atom_indexes, atoms=marks))


def matched_panels(roots: list[etree._Element]) -> collections.abc.Iterator[str]:
	"""Pad each molecule at native scale so bond lengths match across panels."""
	boxes = [tuple(map(float, root.attrib["viewBox"].split())) for root in roots]
	max_width = max(box[2] for box in boxes) + 16
	max_height = max(box[3] for box in boxes) + 16
	for root, (x, y, w, h) in zip(roots, boxes, strict=True):
		left = x + (w - max_width) / 2
		top = y + (h - max_height) / 2
		root.attrib["viewBox"] = f"{left} {top} {max_width} {max_height}"
		yield etree.tostring(root, encoding="unicode")


def grid(name: str, title: str, description: str, rows: tuple[tuple[Card, ...], ...], *, cell: int = 268) -> None:
	"""Arrange one family per row and keep bond lengths constant."""
	roots = [diagram(key, sites) for row in rows for key, _, _, sites in row]
	panels = matched_panels(roots)
	columns = max(map(len, rows))
	row_height = 268
	width = columns * cell
	body = []
	for index, row in enumerate(rows):
		for column, (_, name_label, family, _) in enumerate(row):
			center = width / 2 + cell * (column - (len(row) - 1) / 2)
			top = row_height * index
			body.append(ferrum.panel(next(panels), center - 124, top + 4, 248, 190))
			body.append(label(center, top + 220, name_label, 25, 700))
			if family:
				body.append(label(center, top + 249, family, 19, 400))
	height = row_height * len(rows)
	save(name, title, description, width, height, body)


def nucleotide_components() -> None:
	"""Keep the three color-coded nucleotide components in the comparison prompt."""
	groups = (
		((15, 16, 17, 18), "#FFECCC"),
		((0, 1, 2, 3, 4, 13, 14, 19), "#CCFFF5"),
		((5, 6, 7, 8, 9, 10, 11, 12), "#CEEBFD"),
	)
	marks = tuple((index, color) for indexes, color in groups for index in indexes)
	svg = ferrum.molecule("dcmp", atoms=marks)
	save("nucleotide-components-ferrum", "A nucleotide with one phosphate",
		"2-Deoxycytidine 5-prime monophosphate. Gold marks phosphate, green marks "
		"deoxyribose and blue marks cytosine.", 780, 399,
		[ferrum.panel(svg, 27, 20, 726, 359)])


def rna_traces() -> None:
	"""Show the complete strand and then its first phosphodiester bond."""
	gold, teal = "#ffd580", "#86e0ca"
	strand = ferrum.molecule("rna-agc", skeletal=True, direction=(42, 5),
		standard={"line_width": "1.85", "font_size": "18", "bond_width": "7"},
		atoms=tuple((i, gold) for i in (10, 33, 55)))
	save("rna-three-unit-trace", "Three linked RNA nucleotides",
		"Adenine, guanine and cytosine from left to right. Gold marks each phosphorus.", 790, 580,
		[ferrum.panel(strand, 9, 7, 772, 565), label(126, 560, "Adenine", 31, 600),
			label(515, 59, "Guanine", 31, 600), label(667, 560, "Cytosine", 31, 600)])
	bridge = ferrum.molecule("rna-ag", atoms=((35, gold), (40, gold), (16, teal), (13, teal), (12, teal)))
	root = etree.fromstring(bridge.encode())
	# Positions are offsets from the five sugar carbons in the native layout.
	atoms = etree.fromstring(ferrum.molecule_cdml("rna-ag").encode()).findall(".//{*}atom/{*}point")
	for n, (index, dx, dy) in enumerate(((20, -16, 12), (18, 6, 19), (17, -4, -11),
		(32, -17, 10), (33, 0, -10)), 1):
		x, y = (float(atoms[index].get(axis)) for axis in ("x", "y"))
		root.append(etree.fromstring(label(x+dx, y+dy, f"{n}\u2032", 12, 700).encode()))
	save("rna-phosphodiester-trace", "Trace the A-G linkage",
		"Gold marks the terminal phosphate and free hydroxyl. Green marks the O-P-O bridge.", 840, 520,
		[ferrum.panel(etree.tostring(root, encoding="unicode"), 5, 5, 830, 510)])


def atp_reference() -> None:
	"""Mark the three ATP phosphates in order from the ribose attachment."""
	save("atp-ferrum", "Adenosine triphosphate",
		"The alpha, beta and gamma phosphates are marked in order from the ribose attachment.",
		910, 386, atp_parts(identify_base=False))


def x_gal() -> None:
	"""Draw the beta-D-galactoside with the source stereochemistry."""
	svg = ferrum.molecule("x-gal")
	save("regul24-xgal-ferrum", "X-gal", "Beta-D-galactose is connected through oxygen "
		"to a bromo- and chloro-substituted indole.", 760, 512,
		[ferrum.panel(svg, 22, 15, 716, 482)], directory=LECT24)


def main() -> None:
	"""Generate the base, nucleotide and X-gal figures."""
	grid("five-bases-ferrum", "Five nitrogenous bases",
		"The purines adenine and guanine have two fused rings. The pyrimidines "
		"cytosine, thymine and uracil have one ring.", (PURINES, PYRIMIDINES))
	grid("purines-ferrum", "Two purines",
		"Adenine and guanine each have two fused rings.", (PURINES,))
	grid("pyrimidines-ferrum", "Three pyrimidines",
		"Cytosine, thymine and uracil each have one ring.", (PYRIMIDINES,))
	grid("modified-bases-ferrum", "Four modified bases",
		"Magenta marks the N6 and N2 methyl groups of adenine and guanine, "
		"and the C5 methyl and hydroxymethyl groups of cytosine.", MODIFICATIONS, cell=330)
	nucleotide_components()
	rna_traces()
	atp_reference()
	x_gal()
	transcription = BIOL301 / "LECT19/djot/assets/lect19c-rna_transcription"
	for key in ("alpha-amanitin", "rifampicin"):
		(transcription / f"{key}.drawn.svg").write_text(ferrum.molecule(key, skeletal=True))



if __name__ == "__main__":
	main()
