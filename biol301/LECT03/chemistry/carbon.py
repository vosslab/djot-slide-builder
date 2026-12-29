"""Rebuild Lecture 03C figures with the common Ferrum molecular renderer."""

import math
from functools import cache
from pathlib import Path
from lxml import etree
from xml.sax.saxutils import escape

from biol301.chemistry import ferrum
from biol301.chemistry.ferrum import CDML, molecule, molecule_cdml, panel
from biol301.LECT04.chemistry.sugars import ALPHA, BETA, CATALOG, GOLD, haworth_cdml, project

ASSETS = Path(__file__).resolve().parents[1] / "djot/assets/lect03c-ch04-carbon"
INK = "#20354a"
BLUE = "#295671"
FONT = "Atkinson Hyperlegible Next,Arial,sans-serif"
MOLECULE_INK = {"line_width": "2.2", "font_size": "17", "bond_width": "7", "wedge_width": "10"}


def label(
	x: float, y: float, words: str, size: int = 29, color: str = INK, bold: bool = False,
	anchor: str = "middle",
) -> str:
	weight = "bold" if bold else "normal"
	return (
		f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" font-family="{FONT}" '
		f'font-size="{size}" font-weight="{weight}">{escape(words)}</text>'
	)


def save(name: str, title: str, description: str, size: tuple[int, int], parts: list[str], *,
	source: str = "Ferrum Chemical Forge. Verified structures in biol301/LECT03/chemistry/carbon.yaml.",
) -> None:
	width, height = size
	artwork = "\n".join(parts)
	content = (
		f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
		f'viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title>'
		f"<desc>{escape(description)}</desc>"
		f"<metadata>BIOL 301. {escape(source)}</metadata>"
		f"\n{artwork}\n</svg>\n"
	)
	(ASSETS / f"{name}.drawn.svg").write_bytes(content.encode("ascii", "xmlcharrefreplace"))


def bounds(svg: str) -> tuple[float, float, float, float]:
	left, top, width, height = map(float, etree.fromstring(svg.encode()).get("viewBox").split())
	return left, top, width, height


def place(svg: str, datum: tuple[float, float], at: tuple[float, float], scale: float) -> str:
	"""Place intact Ferrum ink by a shared atom, bond midpoint, or projection datum."""
	root = etree.fromstring(svg.encode())
	x, y = (target - point * scale for target, point in zip(at, datum, strict=True))
	children = "".join(etree.tostring(child, encoding="unicode") for child in root)
	return f'<g transform="translate({x} {y}) scale({scale})">{children}</g>'


def styled(cdml: str, *, atoms: tuple[tuple[int, str], ...] = (),
	bonds: tuple[tuple[int, int, str], ...] = (),
) -> str:
	root = etree.fromstring(cdml.encode())
	root.insert(0, etree.Element(CDML + "standard", **MOLECULE_INK))
	return ferrum.render(etree.tostring(root, encoding="unicode"), skeletal=True, atoms=atoms, bonds=bonds)


def coordinates(cdml: str) -> list[tuple[float, float]]:
	root = etree.fromstring(cdml.encode())
	return [(float(p.get("x")), float(p.get("y"))) for p in root.findall(f".//{CDML}atom/{CDML}point")]


@cache
def matched(key: str, reference: str, indices: tuple[int, ...]) -> str:
	"""Reuse Ferrum-generated positions for corresponding atoms through its native API."""
	api = ferrum.ferrum
	session = api.DocumentSession.load(molecule_cdml(key))
	observation = session.observe(0)
	graph, = observation.projection.molecules
	ref = etree.fromstring(molecule_cdml(reference).encode())
	parents = ref.findall(f".//{CDML}atom")
	for atom, index in zip(graph.atoms, indices, strict=True):
		if atom.element != parents[index].get("name"):
			raise ValueError(f"{key}: incompatible elements in {reference} map")
	points = coordinates(molecule_cdml(reference))
	if len(set(indices)) != len(indices):
		raise ValueError(f"{key}: repeated atom in {reference} map")
	update = api.prepare_mapped_coordinates_v1(observation, graph.document_object_id, tuple(points[i] for i in indices))
	applied = session.apply_molecule_coordinates_v1(observation.snapshot.revision, update).observation
	identity = api.DocumentMoleculeExportFormat.inchi_standard
	before = api.export_document_molecule(observation, observation.snapshot.revision, observation.snapshot.digest,
		graph.document_object_id, identity)
	after = api.export_document_molecule(applied, applied.snapshot.revision, applied.snapshot.digest,
		graph.document_object_id, identity)
	if before.text != after.text:
		raise ValueError(f"{key}: Ferrum mapping changed chemical identity")
	return applied.snapshot.cdml


def grid(
	name: str,
	description: str,
	cards: list[tuple[str, str, str]],
	columns: int = 2,
	size: tuple[int, int] = (960, 360),
	bridge: str = "",
	expanded: bool = False,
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
		# Match the native widths of the three-picture and two-picture columns.
		width = 120 if i <= 3 else 184
		caption = f"{name}   {formula}"
		structure = molecule(key, expanded=True)
		left, top, ink_width, ink_height = bounds(structure)
		diagram = place(structure, (left + ink_width / 2, top + ink_height / 2), (width / 2, 42), 1)
		save(f"carbon-model-{i:02d}", caption, f"{name} with all covalent bonds to hydrogen atoms shown.",
			(width, 111), [diagram, label(width / 2, 100, caption, 16, BLUE)])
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
	chains = [("pentane", "Pentane"), ("isopentane", "2-Methylbutane")]
	parts = []
	for center, (key, name) in zip((235, 705), chains, strict=True):
		structure = styled(molecule_cdml(key))
		left, top, width, height = bounds(structure)
		parts.extend([label(center, 34, name, 34, bold=True),
			place(structure, (left + width/2, top + height/2), (center, 146), 2.55),
			label(center, 262, "C\u2085H\u2081\u2082", 29, BLUE)])
	for name in ("structural-isomers-c5-vector", "structural-isomers-c5"):
		save(name, "Pentane and 2-methylbutane", "An unbranched chain and a branched chain have the same formula.",
			(940, 280), parts)

	parts = []
	for center, key, title, caption in (
		(235, "cis-butene", "A   cis-2-butene", "Same side"),
		(705, "trans-butene", "B   trans-2-butene", "Opposite sides"),
	):
		doc = molecule_cdml(key, direction=(1, 2))
		points = coordinates(doc)
		midpoint = tuple((a + b)/2 for a, b in zip(points[1], points[2], strict=True))
		parts.extend([label(center, 35, title, 34, bold=True),
			place(styled(doc), midpoint, (center, 146), 2.7), label(center, 275, caption, 30, BLUE)])
	for name in ("cis-trans-butene-vector", "cis-trans-butene"):
		save(name, "Cis and trans forms of 2-butene",
			"Methyl groups are on the same side in A and opposite sides in B.", (940, 293), parts)

	parts = []
	for row, (left, right, drug, left_config, center) in enumerate((
		("s-ibuprofen", "r-ibuprofen", "Ibuprofen", "S", 1),
		("r-albuterol", "s-albuterol", "Albuterol", "R", 7),
	)):
		count = len(coordinates(molecule_cdml(left)))
		right_config = "R" if left_config == "S" else "S"
		for x, doc, config in (
			(10, molecule_cdml(left), left_config),
			(520, matched(right, left, tuple(range(count))), right_config),
		):
			parts.append(label(x+240, row*228+33, f"({config})-{drug}", 33, bold=True))
			parts.append(panel(styled(doc, atoms=((center, GOLD),)), x, row*228+46, 480, 162))
	save("enantiomer-pairs", "Ibuprofen and albuterol enantiomers",
		"Each row compares opposite configurations at the marked stereocenter.", (1010, 443), parts)

	steroid_comparison()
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


def steroid_comparison() -> None:
	# Corresponding carbons trace the same fused rings from the five-membered ring.
	indices = (*range(14), 19, 18, 17, 15, 14, 16)
	testosterone = molecule_cdml("testosterone")
	estradiol = matched("estradiol", "testosterone", indices)
	datum = coordinates(testosterone)[15]
	for name, canvas, centers, scale in (
		("steroid-hormones-vector", (590, 448), ((112, 109), (112, 329)), 1.54),
		("steroid-hormones", (1080, 275), ((112, 122), (644, 122)), 1.40),
	):
		parts = []
		for (x, y), doc, compound, oxygen in zip(centers, (estradiol, testosterone),
			("Estradiol", "Testosterone"), (19, 16), strict=True):
			parts.extend([label(x + 210, y - 70, compound, 32, bold=True),
				place(styled(doc, atoms=((oxygen, GOLD),)), datum, (x, y), scale)])
		save(name, "Estradiol and testosterone",
			"The four fused rings are aligned. Estradiol has a phenolic hydroxyl where testosterone has a ketone.",
			canvas, parts)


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
	cysteine = styled(molecule_cdml("cysteine"), atoms=((6, GOLD),))
	cystine = styled(molecule_cdml("cystine"), bonds=((6, 7, GOLD),))
	parts = [label(204, 41, "2 \xd7 L-cysteine", 36, bold=True), label(824, 41, "L-cystine", 36, bold=True)]
	for svg, center in ((cysteine, 204), (cystine, 824)):
		left, top, width, height = bounds(svg)
		parts.append(place(svg, (left + width/2, top + height/2), (center, 180), 2.1))
	parts.extend([label(434, 181, "\u2192", 66, BLUE), label(434, 129, "Oxidation", 24, BLUE),
		label(204, 337, "Two thiols", 31, BLUE), label(824, 337, "One disulfide", 31, BLUE),
		label(603, 384, "Also releases 2 H\u207a and 2 e\u207b", 24, BLUE)])
	save("group-sulfhydryl", "Oxidation of L-cysteine to L-cystine",
		"Two neutral cysteines form one neutral cystine, two protons and two electrons. Gold marks the thiol and disulfide.",
		(1206, 400), parts)

	glycerol_p = molecule_cdml("glycerol-phosphate")
	glycerol = matched("glycerol", "glycerol-phosphate", (0, 1, 2, 3, 8, 9))
	datum = coordinates(glycerol_p)[1]
	parts = [label(225, 39, "Glycerol", 32, bold=True), label(763, 39, "sn-Glycerol 3-phosphate", 32, bold=True),
		place(styled(glycerol, atoms=((3, GOLD),)), datum, (225, 173), 2.18),
		place(styled(glycerol_p, bonds=((3, 4, GOLD),)), datum, (830, 173), 2.18),
		label(476, 181, "\u2192", 62, BLUE), label(225, 327, "ATP supplies phosphate", 29, BLUE),
		label(763, 327, "ADP is released", 29, BLUE)]
	save("group-phosphate", "Transfer of phosphate to glycerol",
		"ATP donates a phosphate to a terminal oxygen of glycerol and becomes ADP.", (1064, 345), parts)

	methyl = molecule_cdml("methyl-deoxycytidine")
	unmethylated = matched("deoxycytidine", "methyl-deoxycytidine", (*range(8), *range(9, 17)))
	datum = coordinates(methyl)[5]
	parts = [label(290, 32, "2\u2032-Deoxycytidine", 33, bold=True),
		label(925, 32, "5-Methyl-2\u2032-deoxycytidine", 33, bold=True), label(610, 178, "\u2192", 70, BLUE),
		place(styled(unmethylated, atoms=((7, GOLD),)), datum, (303, 185), 1.82),
		place(styled(methyl, bonds=((7, 8, GOLD),)), datum, (932, 185), 1.82),
		label(290, 345, "C5 carries H", 33, BLUE), label(925, 345, "C5 carries CH\u2083", 33, BLUE)]
	save("group-methyl", "Methylation at cytosine carbon 5",
		"A methyl replaces a hydrogen at cytosine C5. The shared base and deoxyribose have identical orientations.",
		(1240, 362), parts)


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


def atom_points(key: str) -> list[tuple[float, float]]:

	root = etree.fromstring(molecule_cdml(key).encode())
	return [(float(p.get("x")), float(p.get("y"))) for p in root.findall(f".//{CDML}atom/{CDML}point")]


def atp_parts(*, identify_base: bool) -> list[str]:
	"""Keep ribose level and put each phosphate name beside its highlighted P."""
	svg = molecule("atp", skeletal=True, direction=(6, 14),
		standard={"line_width": "1.6", "font_size": "16", "bond_width": "7"},
		atoms=((16, "#a7d9de"), (20, "#f8c77d"), (24, "#cdace1")))
	parts = [panel(svg, 12, 10, 696, 365), label(342, 169, "Ribose", 29)]
	if identify_base:
		parts.append(label(133, 315, "Adenine", 29))
	for y, symbol, name, position, color in (
		(70, "\u03b3", "Gamma", "Terminal", "#653c82"),
		(174, "\u03b2", "Beta", "Middle", "#874500"),
		(268, "\u03b1", "Alpha", "First", "#005968"),
	):
		word = position if identify_base else name
		parts.append(label(808, y+9, f"{symbol}   {word}", 29, color, bold=True))
	return parts


def teaching_details() -> None:

	amino = ((0, 1), (1, 2))
	carboxyl = ((4, 5), (4, 6), (6, 7))
	marks = tuple((i, j, "#f8ab9a") for i, j in amino) + tuple((i, j, "#ffdb75") for i, j in carboxyl)
	svg = molecule("glycine-condensation", expanded=True, bonds=marks)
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

	save(
		"atp-structure",
		"Adenosine triphosphate, ATP\u2074\u207b",
		"Adenine joins ribose. From ribose outward, alpha, beta and gamma are the three phosphates.",
		(910, 386),
		atp_parts(identify_base=True),
	)


def sugar_reference() -> None:
	provenance = ("Ferrum Chemical Forge. ChEBI identities, isomeric SMILES and sugar codes in "
		"biol301/LECT04/chemistry/sugars.yaml.")
	for name, title, members in (
		("d-aldohexoses", "Eight D-aldohexoses", tuple("d_" + s for s in
			("allose", "altrose", "glucose", "mannose", "gulose", "idose", "galactose", "talose"))),
		("ketohexoses", "D and L ketohexoses", tuple(f"{series}_{s}" for series in ("d", "l")
			for s in ("psicose", "fructose", "sorbose", "tagatose"))),
	):
		parts = []
		for i, member in enumerate(members):
			key = member + "_open"
			svg = project(key, "fischer")
			root = etree.fromstring(svg.encode())
			carbonyl, = root.xpath('//*[@data-ferrum-source-order="1"]')
			carbon_x = float(carbonyl.get("transform").removeprefix("translate(").split()[0])
			_, top, _, _ = bounds(svg)
			center = 74 + i * 148 + (14 if name == "ketohexoses" and i >= 4 else 0)
			parts.extend([place(svg, (carbon_x, top), (center, 57), 1.79),
				label(center, 34, CATALOG[key]["name"].removeprefix("Open-chain "), 26, bold=True)])
		if name == "ketohexoses":
			parts.append('<line x1="599" y1="14" x2="599" y2="344" stroke="#8094a2" stroke-width="1.5"/>')
		save(name, title, "Fischer projections use the same scale and vertically align each carbon backbone.",
			(1198, 352), parts, source=provenance)

	parts = []
	for x, key, symbol in ((230, ALPHA, "\u03b1"), (690, BETA, "\u03b2")):
		structure = ferrum.render(haworth_cdml(key), atoms=((7, GOLD),))
		_, _, w, h = bounds(structure)
		parts.extend([panel(structure, x - w*2.7/2, 10, w*2.7, h*2.7),
			label(x, 366, f"{symbol}-D-glucopyranose", 35, bold=True)])
	for name in ("glucose-anomers-vector", "glucose-anomers"):
		save(name, "Alpha and beta D-glucopyranose",
			"The two six-membered rings differ in the orientation of the marked OH at C1.",
			(920, 385), parts, source=provenance)


def archived_structures() -> None:
	for name, key, caption, formula in (
		("2-methylbutane", "isopentane", "2-Methylbutane", "C\u2085H\u2081\u2082"),
		("pentane", "pentane", "Pentane", "C\u2085H\u2081\u2082"),
		("cis-2-butene", "cis-butene", "cis-2-Butene", "C\u2084H\u2088"),
		("trans-2-butene", "trans-butene", "trans-2-Butene", "C\u2084H\u2088"),
		("estradiol", "estradiol", "Estradiol", "C\u2081\u2088H\u2082\u2084O\u2082"),
		("testosterone", "testosterone", "Testosterone", "C\u2081\u2089H\u2082\u2088O\u2082"),
		("atp", "atp-neutral", "Adenosine triphosphate", "C\u2081\u2080H\u2081\u2086N\u2085O\u2081\u2083P\u2083"),
	):
		direction = (1, 2) if name.endswith("butene") else None
		structure = styled(molecule_cdml(key, direction=direction))
		save(name, caption, f"Skeletal structure of {caption}, molecular formula {formula}.", (540, 343), [
			panel(structure, 22, 12, 496, 250), label(270, 297, caption, 32, bold=True),
			label(270, 329, formula, 26, BLUE)])


def archived_pies() -> None:
	for name, title, major, percent, dominant, legend in (
		("organic-chemistry-pie", "Things Learned in Organic Chemistry", ("Perfect", "hexagons"), 68, "#a83330",
			(("Memorize names", "#496eb4"), ("Mechanisms", "#50a58a"), ("Lab safety", "#efb847"))),
		("reaction-magic-pie", "How Organic Chemistry Reactions Work", ("MAGIC",), 78, "#55408c",
			(("Solvent", "#4c87aa"), ("Heat", "#58a578"), ("Catalyst", "#edaa42"), ("Electron arrows", "#df6b5e"))),
	):
		cx, cy, radius = 190, 189, 172
		parts = []
		start_x, start_y, start = cx, cy-radius, -math.pi/2
		portion = (100 - percent) / len(legend)
		for color, wedge in ((dominant, percent), *((color, portion) for _, color in legend)):
			end = start + math.tau * wedge / 100
			x, y = cx + radius*math.cos(end), cy + radius*math.sin(end)
			parts.append(f'<path d="M{cx} {cy} L{start_x:.2f} {start_y:.2f} A{radius} {radius} 0 '
				f'{int(wedge > 50)} 1 {x:.2f} {y:.2f}Z" fill="{color}" stroke="#fff" stroke-width="3"/>')
			start_x, start_y, start = x, y, end
		for i, line in enumerate((*major, f"{percent}%")):
			parts.append(label(248, 190 + i*40, line, 31 if i < len(major) else 42, "#fff", True))
		for i, (words, color) in enumerate(legend):
			y = 189 + (i - (len(legend)-1)/2)*59
			parts.extend([f'<rect x="401" y="{y-19}" width="23" height="23" rx="4" fill="{color}"/>',
				label(440, y, words, 26, anchor="start")])
		save(name, title, f"Original humorous pie chart. {' '.join(major)} is the {percent} percent slice.",
			(657, 378), parts, source="Original BIOL 301 course drawing.")


def archived_hydrolysis() -> None:
	parts = []
	for x, compound, phosphates in ((24, "ATP", "\u03b1\u03b2\u03b3"), (654, "ADP", "\u03b1\u03b2")):
		end = x + 151 + (len(phosphates)-1)*84
		parts.append(label((x + end)/2, 36, compound, 36, bold=True))
		parts.append(f'<line x1="{x + 108}" y1="109" x2="{end}" y2="109" stroke="{INK}" stroke-width="4"/>')
		parts.append(f'<rect x="{x}" y="79" width="120" height="60" rx="12" fill="#dce9f4" '
			f'stroke="{INK}" stroke-width="3"/>')
		parts.append(label(x+60, 115, "adenosine", 23, bold=True))
		for i, symbol in enumerate(phosphates):
			cx = x + 162 + i*84
			parts.append(f'<circle cx="{cx}" cy="109" r="30" fill="#f6c85f" '
				f'stroke="{INK}" stroke-width="3"/>')
			parts.append(label(cx, 118, "P" + symbol, 25, bold=True))
	parts.extend([label(523, 85, "+ H\u2082O", 25, BLUE), label(523, 129, "\u2192", 64, BLUE),
		label(973, 117, "+", 35, bold=True),
		f'<circle cx="1063" cy="109" r="30" fill="#f6c85f" stroke="{INK}" stroke-width="3"/>',
		label(1063, 118, "P\u1d62", 25, bold=True), label(1063, 167, "Free phosphate", 24, BLUE)])
	save("atp-hydrolysis", "ATP hydrolysis to ADP and inorganic phosphate",
		"Water is consumed. Adenosine keeps the alpha and beta phosphates. The gamma phosphate becomes free phosphate.",
		(1160, 179), parts, source="Original BIOL 301 course schematic.")


def main() -> None:
	bond_counting()
	comparisons()
	functional_groups()
	notebook()
	teaching_details()
	sugar_reference()
	archived_structures()
	archived_pies()
	archived_hydrolysis()


if __name__ == "__main__":
	main()
