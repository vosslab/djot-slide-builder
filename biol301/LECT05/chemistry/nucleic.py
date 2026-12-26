"""Generate Lecture 05C nucleobase figures with Ferrum 26.12.0.

Run from the repository root with python3 -m biol301.LECT05.chemistry.nucleic.
"""

import collections.abc
import math
import pathlib
import xml.sax.saxutils

from lxml import etree

from biol301.chemistry import ferrum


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


def atom_points(key: str) -> list[tuple[float, float]]:
	"""Read the native atom locations in source atom order."""
	cdml = etree.fromstring(ferrum.molecule_cdml(key))
	points = cdml.findall(f".//{ferrum.CDML}atom/{ferrum.CDML}point")
	result = [(float(point.attrib["x"]), float(point.attrib["y"])) for point in points]
	return result


def halo(x: float, y: float, radius: float, color: str) -> str:
	"""Mark a region while keeping the native molecule intact."""
	return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{color}"/>'


def diagram(key: str, atom_indexes: tuple[int, ...]) -> etree._Element:
	"""Mark substituent atoms without adjusting the Ferrum bond geometry."""
	root = etree.fromstring(ferrum.molecule(key, skeletal=not atom_indexes))
	if atom_indexes:
		points = atom_points(key)
		underlay = etree.Element(f"{SVG}g")
		for index in atom_indexes:
			x, y = points[index]
			underlay.append(etree.fromstring(halo(x, y, 9, "#ECB6D1")))
		root.insert(0, underlay)
	return root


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


def molecule_with_halos(key: str, marks: list[str]) -> str:
	"""Compose the selected molecular regions behind the native bond strokes."""
	root = etree.fromstring(ferrum.molecule(key))
	underlay = etree.fromstring(f'<g xmlns="{SVG[1:-1]}">{"".join(marks)}</g>')
	root.insert(0, underlay)
	svg = etree.tostring(root, encoding="unicode")
	return svg


def nucleotide_components() -> None:
	"""Keep the three color-coded nucleotide components in the comparison prompt."""
	points = atom_points("dcmp")
	marks = []
	for indexes, color in (
		((15, 16, 17, 18), "#FFECCC"),
		((0, 1, 2, 3, 4), "#CCFFF5"),
		((5, 6, 7, 8, 9, 10), "#CEEBFD"),
	):
		x = sum(points[i][0] for i in indexes) / len(indexes)
		y = sum(points[i][1] for i in indexes) / len(indexes)
		radius = max(math.hypot(points[i][0] - x, points[i][1] - y) for i in indexes) + 5
		marks.append(halo(x, y, radius, color))
	svg = molecule_with_halos("dcmp", marks)
	save("nucleotide-components-ferrum", "A nucleotide with one phosphate",
		"2-Deoxycytidine 5-prime monophosphate. Gold marks phosphate, green marks "
		"deoxyribose and blue marks cytosine.", 780, 399,
		[ferrum.panel(svg, 27, 20, 726, 359)])


def atp_reference() -> None:
	"""Mark the three ATP phosphates in order from the ribose attachment."""
	points = atom_points("atp")
	colors = ("#A7D9DE", "#F8C77D", "#CDACE1")
	marks = [halo(*points[index], 10, color) for index, color in zip((16, 20, 24), colors, strict=True)]
	svg = molecule_with_halos("atp", marks)
	body = [ferrum.panel(svg, 12, 52, 776, 309), label(325, 35, "Ribose", 26, 700)]
	for center, color, name in zip((133, 400, 667), colors,
		("\u03b1  Alpha", "\u03b2  Beta", "\u03b3  Gamma"), strict=True):
		body.extend((halo(center - 76, 391, 11, color), label(center + 7, 399, name, 27, 700)))
	save("atp-ferrum", "Adenosine triphosphate",
		"The alpha, beta and gamma phosphates are marked in order from the ribose attachment.",
		800, 424, body)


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
	atp_reference()
	x_gal()


if __name__ == "__main__":
	main()
