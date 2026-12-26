"""Rebuild Lecture 03C figures with the common Ferrum molecular renderer."""

from pathlib import Path
from lxml import etree
from xml.sax.saxutils import escape

from biol301.chemistry.ferrum import CDML, molecule, molecule_cdml, panel

ASSETS = Path(__file__).resolve().parents[1] / "djot/assets/lect03c-ch04-carbon"


def label(
	x: float, y: float, words: str, size: int = 29, color: str = "#20354a", bold: bool = False
) -> str:
	weight = "bold" if bold else "normal"
	return (
		f'<text x="{x}" y="{y}" text-anchor="middle" fill="{color}" font-family="Arial,sans-serif" '
		f'font-size="{size}" font-weight="{weight}">{escape(words)}</text>'
	)


def save(name: str, title: str, description: str, size: tuple[int, int], parts: list[str]) -> None:
	width, height = size
	artwork = "\n".join(parts)
	content = (
		f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
		f'viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title>'
		f"<desc>{escape(description)}</desc>"
		"<metadata>BIOL 301. Ferrum Chemical Forge. Input structures and sources in "
		"biol301/LECT03/chemistry/carbon.yaml.</metadata>"
		f"\n{artwork}\n</svg>\n"
	)
	(ASSETS / f"{name}.drawn.svg").write_bytes(content.encode("ascii", "xmlcharrefreplace"))


def grid(
	name: str,
	description: str,
	cards: list[tuple[str, str, str]],
	columns: int = 2,
	size: tuple[int, int] = (960, 360),
	bridge: str = "",
	expanded: bool = False,
	marks: dict[str, list[int]] | None = None,
) -> None:
	width, height = size
	rows = (len(cards) + columns - 1) // columns
	cell_w, cell_h = width / columns, height / rows
	margin = 50 if bridge else 16
	parts = []
	for i, (key, header, footer) in enumerate(cards):
		x, y = i % columns * cell_w, i // columns * cell_h
		top, bottom = 56 if header else 10, 55 if footer else 12
		if header:
			parts.append(label(x + cell_w / 2, y + 36, header, bold=True))
		mol = molecule(key, expanded=expanded, skeletal=not expanded)
		if marks:
			points = atom_points(key)
			ink = "".join(disc(points[index], 12, "#fadd91") for index in marks[key])
			mol = with_highlights(key, ink, expanded=expanded)
		parts.append(
			panel(
				mol,
				x + margin,
				y + top,
				cell_w - 2 * margin,
				cell_h - top - bottom,
			)
		)
		if footer:
			parts.append(label(x + cell_w / 2, y + cell_h - 16, footer, 24, "#295671"))
	if bridge:
		parts.append(label(width / 2, height / 2, bridge, 27, "#295671", True))
	save(
		name, " \u00b7 ".join(header or footer for _, header, footer in cards), description, size, parts
	)


def bond_counting() -> None:
	cards = [
		("methane", "Methane", "CH\u2084"),
		("ethane", "Ethane", "C\u2082H\u2086"),
		("ethene", "Ethene", "C\u2082H\u2084"),
		("methanol", "Methanol", "CH\u2084O"),
		("formaldehyde", "Formaldehyde", "CH\u2082O"),
	]
	for i, (key, name, formula) in enumerate(cards, 1):
		grid(
			f"carbon-model-{i:02d}",
			f"{name} with all hydrogen bonds drawn.",
			[(key, "", f"{name}   {formula}")],
			1,
			(430, 250),
			expanded=True,
		)
	grid(
		"carbon-dioxide",
		"Carbon dioxide has two carbon-oxygen double bonds.",
		[("carbon-dioxide", "", "Carbon dioxide   CO\u2082")],
		1,
		(430, 200),
		expanded=True,
	)
	grid(
		"urea",
		"Urea has two amino groups and one carbonyl.",
		[("urea", "", "Urea   CH\u2084N\u2082O")],
		1,
		(430, 240),
		expanded=True,
	)


def comparisons() -> None:
	grid(
		"structural-isomers-c5-vector",
		"An unbranched chain and a branched chain have the same formula.",
		[
			("pentane", "Pentane", "C\u2085H\u2081\u2082"),
			("isopentane", "2-Methylbutane", "C\u2085H\u2081\u2082"),
		],
		size=(960, 310),
	)
	grid(
		"cis-trans-butene-vector",
		"Methyl groups are on the same side in A and opposite sides in B.",
		[
			("cis-butene", "A   cis-2-butene", "Same side"),
			("trans-butene", "B   trans-2-butene", "Opposite sides"),
		],
		size=(960, 315),
	)
	grid(
		"enantiomer-pairs",
		"Each row compares opposite configurations at one stereocenter.",
		[
			("s-ibuprofen", "(S)-Ibuprofen", ""),
			("r-ibuprofen", "(R)-Ibuprofen", ""),
			("r-albuterol", "(R)-Albuterol", ""),
			("s-albuterol", "(S)-Albuterol", ""),
		],
		size=(1000, 650),
		marks={"s-ibuprofen": [1], "r-ibuprofen": [1], "s-albuterol": [7], "r-albuterol": [7]},
	)
	grid(
		"steroid-hormones-vector",
		"Estradiol has a phenolic hydroxyl. Testosterone has a ketone on the corresponding ring.",
		[("estradiol", "Estradiol", ""), ("testosterone", "Testosterone", "")],
		columns=1,
		size=(650, 670),
	)
	grid(
		"openstax-ring-skeletons",
		"Ring size, bond order, and ring nitrogen distinguish the four examples.",
		[
			("cyclopentane", "Cyclopentane", "Five ring carbons"),
			("cyclohexane", "Cyclohexane", "Six ring carbons"),
			("benzene", "Benzene", "Aromatic carbon ring"),
			("pyridine", "Pyridine", "One ring nitrogen"),
		],
		columns=4,
		size=(1220, 335),
	)


def functional_groups() -> None:
	grid(
		"group-carbonyl",
		"D-glyceraldehyde has a terminal aldehyde. Dihydroxyacetone has an internal ketone.",
		[
			("d_glyceraldehyde", "D-Glyceraldehyde", "Aldehyde at the end"),
			("dihydroxyacetone", "Dihydroxyacetone", "Ketone in the middle"),
		],
		expanded=True,
	)
	grid(
		"group-carboxyl",
		"Acetic acid loses a proton to form acetate.",
		[("acetic-acid", "Acetic acid", "Carboxylic acid"), ("acetate", "Acetate", "Carboxylate")],
		bridge="\u2212 H\u207a \u2192",
		size=(960, 320),
	)
	grid(
		"group-amino",
		"Glycinate accepts a proton at nitrogen. The carboxylate remains negatively charged.",
		[
			("glycinate", "Glycinate", "Unprotonated amino group"),
			("glycine-zwitterion", "Glycine", "Protonated amino group"),
		],
		bridge="+ H\u207a \u2192",
	)
	grid(
		"group-sulfhydryl",
		"Two cysteines form one cystine through a disulfide bond. Neutral forms are shown.",
		[("cysteine", "2 \u00d7 L-Cysteine", "Two thiols"), ("cystine", "L-Cystine", "One disulfide")],
		bridge="\u2192",
		size=(1000, 360),
	)
	grid(
		"group-phosphate",
		"ATP donates a phosphate to a terminal oxygen of glycerol and becomes ADP.",
		[
			("glycerol", "Glycerol", "ATP supplies phosphate"),
			("glycerol-phosphate", "sn-Glycerol 3-phosphate", "ADP is released"),
		],
		bridge="\u2192",
	)
	grid(
		"group-methyl",
		"A methyl replaces a hydrogen on cytosine C5. Both nucleosides retain the same deoxyribose.",
		[
			("deoxycytidine", "Deoxycytidine", "C5 carries H"),
			("methyl-deoxycytidine", "5-Methyldeoxycytidine", "C5 carries CH\u2083"),
		],
		bridge="\u2192",
		size=(1000, 445),
		marks={"deoxycytidine": [7], "methyl-deoxycytidine": [7, 8]},
	)


def notebook() -> None:
	parts = []
	for i, (angle, words) in enumerate([(-14, "First try"), (7, "Second try"), (-3, "So close.")]):
		cx = i * 240 + 120
		ring = panel(molecule("cyclohexane", skeletal=True), cx - 86, 14, 172, 150)
		parts.append(f'<g transform="rotate({angle} {cx} 89)">{ring}</g>')
		parts.append(label(cx, 212, words, 26, "#295671"))
	save(
		"hexagon-notebook",
		"Three views of a six-carbon ring",
		"Three rotations of cyclohexane preserve all six corners.",
		(720, 232),
		parts,
	)
	first = panel(molecule("cyclohexane", skeletal=True), 20, 16, 240, 210)
	second = panel(molecule("cyclohexene", skeletal=True), 460, 16, 240, 210)
	save(
		"one-line-ring-comparison",
		"Two rings differ by one bond order",
		"Cyclohexane has six single bonds. Cyclohexene has one double bond.",
		(720, 244),
		[first, second, label(360, 130, "MAGIC?", 36, "#295671", True)],
	)


def with_highlights(key: str, underlay: str, *, expanded: bool = False) -> str:

	svg = etree.fromstring(molecule(key, expanded=expanded, skeletal=not expanded).encode())
	marks = etree.fromstring(f'<g xmlns="http://www.w3.org/2000/svg">{underlay}</g>'.encode())
	svg.insert(0, marks)
	return etree.tostring(svg, encoding="unicode")


def atom_points(key: str) -> list[tuple[float, float]]:

	root = etree.fromstring(molecule_cdml(key).encode())
	return [(float(p.get("x")), float(p.get("y"))) for p in root.findall(f".//{CDML}atom/{CDML}point")]


def disc(xy: tuple[float, float], radius: float, color: str) -> str:
	return f'<circle cx="{xy[0]}" cy="{xy[1]}" r="{radius}" fill="{color}"/>'


def teaching_details() -> None:

	points = atom_points("glycine-condensation")

	def group_background(indices: list[int], color: str) -> str:
		route = " ".join(f"{points[i][0]},{points[i][1]}" for i in indices)
		return (
			f'<polyline points="{route}" fill="none" stroke="{color}" stroke-width="23" '
			'stroke-linecap="round" stroke-linejoin="round"/>'
		)

	highlight = group_background([0, 1, 2], "#f8ab9a") + group_background([5, 4, 6, 7], "#ffdb75")
	svg = with_highlights("glycine-condensation", highlight, expanded=True)
	save(
		"amino-acid-groups",
		"Two groups in glycine",
		"Salmon marks the amino group. Gold marks the carboxyl group.",
		(650, 365),
		[panel(svg, 50, 48, 550, 265), label(325, 349, "Glycine", 25)],
	)

	# Translate each complete render so the contact follows the native ethanol donor axis.
	def anchored(key: str, origin: tuple[float, float], at: tuple[float, float]) -> str:
		root = etree.fromstring(molecule(key, skeletal=True).encode())
		ink = "".join(etree.tostring(child, encoding="unicode") for child in root)
		return (
			f'<g transform="translate({at[0]} {at[1]}) scale(2.15) '
			f'translate({-origin[0]} {-origin[1]})">{ink}</g>'
		)

	ethanol = atom_points("ethanol")
	water = atom_points("water")
	dx, dy = ethanol[3][0] - ethanol[2][0], ethanol[3][1] - ethanol[2][1]
	ox, oy = 430 + dx * 2.8, 195 + dy * 2.8
	parts = [
		anchored("ethanol", ethanol[3], (430, 195)),
		f'<line x1="{430 + dx * 0.48}" y1="{195 + dy * 0.48}" x2="{ox - dx * 0.48}" y2="{oy - dy * 0.48}" '
		'stroke="#307794" stroke-width="4" stroke-dasharray="5 8"/>',
		anchored("water", water[1], (ox, oy)),
		label(310, 276, "Ethanol"),
		label(ox, 84, "Water"),
		label(535, 278, "Hydrogen bond", 23, "#295671"),
	]
	save(
		"group-hydroxyl",
		"Ethanol donates a hydrogen bond to water",
		"A dotted line connects ethanol's hydroxyl hydrogen to the oxygen of water.",
		(740, 310),
		parts,
	)

	points = atom_points("atp")
	cdml = etree.fromstring(molecule_cdml("atp").encode())
	phos = [i for i, a in enumerate(cdml.findall(f".//{CDML}atom")) if a.get("name") == "P"]
	colors = ["#a7d9de", "#f8c77d", "#cdace1"]
	highlight = "".join(disc(points[i], 11, c) for i, c in zip(phos, colors))
	svg = with_highlights("atp", highlight)
	parts = [panel(svg, 12, 50, 876, 350), label(110, 434, "Adenine", 27), label(365, 45, "Ribose", 27)]
	for x, c, word in zip(
		[174, 443, 712], colors, ["\u03b1  First", "\u03b2  Middle", "\u03b3  Terminal"]
	):
		parts.extend([disc((x - 92, 482), 13, c), label(x, 491, word, 27)])
	save(
		"atp-structure",
		"Adenosine triphosphate, ATP\u2074\u207b",
		"Adenine joins ribose. From ribose outward, alpha, beta and gamma are the three phosphates.",
		(900, 515),
		parts,
	)


def main() -> None:
	bond_counting()
	comparisons()
	functional_groups()
	notebook()
	teaching_details()


if __name__ == "__main__":
	main()
