"""Rebuild the carbohydrate projections and comparisons used throughout BIOL 301."""

import functools
import pathlib
import subprocess
import xml.sax.saxutils

import lxml.etree as etree
import yaml

from biol301.chemistry import ferrum


SOURCE = pathlib.Path(__file__)
COURSE = SOURCE.resolve().parents[2]
CATALOG = yaml.safe_load(SOURCE.with_suffix(".yaml").read_text())
CARBS = COURSE / "LECT04/djot/assets/lect04c-carbs"
SUMMARY = COURSE / "LECT05/djot/assets/lect05d-chap5_summary"
NUCLEIC = COURSE / "LECT05/djot/assets/lect05c-nucleic"
ALPHA = "alpha_d_glucopyranose"
BETA = "beta_d_glucopyranose"
TEAL = "#86e0ca"
GOLD = "#ffd580"


@functools.cache
def haworth_cdml(key: str) -> str:
	"""Use the Fischer code for a monosaccharide and a complete graph for linked sugars."""
	record = CATALOG[key]
	if "sugar_code" in record:
		args = ["--sugar-code", record["sugar_code"], "--ring", record["ring"], "--anomer", record["anomer"]]
	else:
		args = [record["smiles"]]
	return subprocess.check_output([ferrum.CLI, "haworth", *args, "--cdml"], text=True)


@functools.cache
def project(key: str, mode: str = "haworth") -> str:
	"""Return a complete native projection, including its fitted viewBox."""
	if mode == "haworth":
		return ferrum.render(haworth_cdml(key))
	svg = subprocess.check_output([ferrum.CLI, mode, CATALOG[key]["smiles"]])
	root = etree.fromstring(svg)
	_, _, width, height = root.get("viewBox").split()
	root.attrib.update({"width": width, "height": height})
	return etree.tostring(root, encoding="unicode")


def label(x: float, y: float, words: str, size: int = 26, color: str = "#17374b") -> str:
	return (f'<text x="{x}" y="{y}" text-anchor="middle" '
		'font-family="Atkinson Hyperlegible Next, Atkinson Hyperlegible, sans-serif" '
		f'font-size="{size}" fill="{color}">{xml.sax.saxutils.escape(words)}</text>')


def save(directory: pathlib.Path, name: str, title: str, w: int, h: int,
	parts: list[str], description: str | None = None) -> None:
	body = "\n".join(parts)
	desc = f"<desc>{xml.sax.saxutils.escape(description)}</desc>\n" if description else ""
	(directory / f"{name}.drawn.svg").write_text(
		f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
		f'role="img"><title>{xml.sax.saxutils.escape(title)}</title>\n{desc}{body}\n</svg>\n',
		encoding="ascii", errors="xmlcharrefreplace")


def grid(directory: pathlib.Path, name: str, title: str, items: list[tuple[str, str]],
	columns: int, width: int, height: int, description: str | None = None) -> None:
	"""Keep a common scale for the projections in a comparison."""
	sizes = [tuple(map(float, etree.fromstring(svg.encode()).get("viewBox").split()[2:])) for svg, _ in items]
	scale = min(min((width - 42) / w, (height - 62) / h) for w, h in sizes)
	parts = []
	for i, ((svg, caption), (w, h)) in enumerate(zip(items, sizes, strict=True)):
		cx, top = (i % columns + 0.5) * width, (i // columns) * height
		parts.append(ferrum.panel(svg, cx - w*scale/2, top + (height - 42 - h*scale)/2, w*scale, h*scale))
		parts.append(label(cx, top + height - 13, caption))
	save(directory, name, title, width * columns, height * ((len(items) + columns - 1) // columns), parts, description)


def isomer_evidence(key: str, *, epimer: bool) -> str:
	"""Annotate native atom positions without modifying the Fischer projection."""
	root = etree.fromstring(project(key, "fischer").encode())
	drawing = root[0]
	highlights = [(0, GOLD), (1, GOLD)]
	if epimer:
		highlights.extend([(6, TEAL), (7, TEAL)])
	for index, color in highlights:
		atom = drawing.xpath(f'./*[@data-ferrum-space="atom-local" and @data-ferrum-source-order="{index}"]')[0]
		drawing.insert(0, etree.Element("{http://www.w3.org/2000/svg}circle", r="9",
			transform=atom.get("transform"), fill=color, opacity="0.65"))
	return ferrum.cropped(root)


def fischer_series() -> None:
	molecules = [(isomer_evidence("d_" + name + "_open", epimer=name != "fructose"), "D-" + name)
		for name in ("glucose", "galactose", "fructose")]
	parts = []
	for (svg, caption), cx in zip(molecules, (152, 420, 688), strict=True):
		_, _, w, h = map(float, etree.fromstring(svg.encode()).get("viewBox").split())
		w, h = w * 2.22, h * 2.22
		parts.extend([ferrum.panel(svg, cx-w/2, 377-h, w, h), label(cx, 421, caption, 33)])
	parts.extend([label(226, 466, "Teal  \u00b7  C4 hydroxyl flips", 26, "#00695e"),
		label(632, 466, "Gold  \u00b7  C1 vs. C2 carbonyl", 26, "#854e00")])
	save(CARBS, "glucose-isomer-evidence", "Three sugars with the same formula", 840, 484, parts,
		'Three Fischer projections share the same formula. D-glucose and D-galactose have an '
		'aldehyde carbonyl at C1. Their highlighted C4 OH points right in glucose and left in '
		'galactose. D-fructose has a ketone carbonyl at C2.')

	parts = []
	for y, key, letter, ends in (
		(15, "aldopentose_open", "A", (1, 8)), (215, "ketohexose_open", "B", (10, 6)),
	):
		svg = ferrum.molecule(key, expanded=True, direction=ends,
			standard={"font_size": "18", "line_width": "2.4", "bond_width": "6"})
		parts.extend([label(44, y+101, letter, 44), ferrum.panel(svg, 80, y, 505, 175)])
	save(CARBS, "classify-two-sugars", "Count the carbons and find each carbonyl", 600, 410, parts,
		'Structure A reads H\u2013C(=O)\u2013CH(OH)\u2013CH(OH)\u2013CH(OH)\u2013CH\u2082OH from '
		'left to right. Structure B reads '
		'HOCH\u2082\u2013CH(OH)\u2013CH(OH)\u2013CH(OH)\u2013C(=O)\u2013CH\u2082OH from left to '
		'right.')

	items = [(project(key, "fischer"), name) for key, name in (
		("d_glyceraldehyde", "Aldose \u00b7 3 C"), ("dihydroxyacetone", "Ketose \u00b7 3 C"),
		("d_ribose_open", "Ribose \u00b7 5 C"), ("d_glucose_open", "Glucose \u00b7 6 C"))]
	parts = []
	for i, (svg, caption) in enumerate(items):
		_, _, w, h = map(float, etree.fromstring(svg.encode()).get("viewBox").split())
		cx = 109 + i * 208
		w, h = w * 2.10, h * 2.10
		parts.extend([ferrum.panel(svg, cx-w/2, 337-h, w, h), label(cx, 382, caption, 28)])
	save(CARBS, "sugar-classes", "Carbonyl position and carbon count", 842, 400, parts,
		'Fischer projections compare three-carbon aldose and ketose structures with five-carbon '
		'ribose and six-carbon glucose.')


def glucose_fischer_card(*, quiz_spacing: tuple[float, float] | None = None) -> str:
	"""Render the editable Fischer projection for the water lecture or a quiz card."""
	source = SOURCE.resolve().parents[2] / "LECT05/djot/assets/lect05d-chap5_summary/glucose-fischer.cdml"
	doc = etree.parse(str(source)).getroot()
	doc.find(ferrum.CDML + "standard").set("font_size", "52")
	# Expand the authored CH2OH so the incoming bond meets carbon instead of the center of the group label.
	mol = doc.find(ferrum.CDML + "molecule")
	terminal = mol.find(ferrum.CDML + "compact-group[@catalog-key='hydroxymethyl']")
	terminal_id = terminal.get("id")
	terminal.tag = ferrum.CDML + "atom"
	terminal.attrib.clear()
	terminal.attrib.update({"id": terminal_id, "name": "C", "show": "yes", "hydrogens": "on", "explicit_hydrogens": "2"})
	oxygen = etree.SubElement(mol, ferrum.CDML + "atom", id="terminal-oh", name="O", show="yes",
		hydrogens="on", explicit_hydrogens="1")
	c5_oh = mol.find("./{*}atom[@id='792-d-o5']/{*}point")
	etree.SubElement(oxygen, ferrum.CDML + "point", x=c5_oh.get("x"), y=terminal.find("{*}point").get("y"))
	etree.SubElement(mol, ferrum.CDML + "bond", id="terminal-c-o", start=terminal_id, end="terminal-oh", type="n1")
	if quiz_spacing:
		branch_scale, row_scale = quiz_spacing
		doc.find(ferrum.CDML + "standard").attrib.update({
			"font_size": "76", "line_width": "4.9", "line_color": "#101010"})
		c1 = mol.find("./{*}atom[@id='792-d-c1']/{*}point")
		cx, cy = float(c1.get("x")), float(c1.get("y"))
		for atom in mol.findall(ferrum.CDML + "atom"):
			point = atom.find(ferrum.CDML + "point")
			x, y = float(point.get("x")), float(point.get("y"))
			sx, sy = branch_scale, row_scale
			if y < cy:
				sx, sy = 1.62, 1.35
			elif atom in (terminal, oxygen):
				sx = 1.12
				etree.SubElement(atom, ferrum.CDML + "font", size="62")
			elif atom.get("name") == "H":
				sx += 0.20
			elif atom.get("name") == "C" and y > cy:
				# A Fischer cross represents a backbone carbon at each intersection.
				atom.set("show", "no")
			point.set("x", str(cx + (x - cx) * sx))
			point.set("y", str(cy + (y - cy) * sy))
		mol.find("./{*}bond[@type='n2']").attrib.update({
			"center": "yes", "bond_width": "16", "double_ratio": "1"})
	return ferrum.render(etree.tostring(doc, encoding="unicode"))


def glucose() -> None:
	fischer = project("d_glucose_open", "fischer")
	chair = project(BETA, "chair")
	quiz = [("A", "glucose", chair), ("C", "glucose", project(BETA)), ("D", "glucose-open-chain", fischer)]
	lipids = CARBS.parent / "lect04d-lipid"
	descriptions = {
		"A": ('A six-membered ring in a chair projection contains one oxygen and bears a '
			'CH\u2082OH branch and four OH groups.'),
		"C": (
			'A six-membered oxygen-containing ring bears CH2OH above the ring and several OH groups '
			'above and below it.'),
		"D": (
			'A six-carbon Fischer projection has CHO at the top, CH2OH at the bottom, and OH groups '
			'right, left, right, and right.'),
	}
	for letter, name, svg in quiz:
		quiz_svg = glucose_fischer_card(quiz_spacing=(1.36, 1)) if letter == "D" else svg
		box = (9, 6, 412, 304) if letter in ("A", "D") else (92, 12, 325, 291)
		save(lipids, f"quiz-{letter}-{name}", f"Structure {letter}", 430, 316, [
			ferrum.panel(quiz_svg, *box),
			'<circle cx="48" cy="48" r="31" fill="#17324d"/>', label(48, 62, letter, 42, "white")],
			descriptions[letter])
		save(lipids, f"classify-{letter}-{name}", f"Structure {letter}", 510, 330,
			[ferrum.panel(svg, 14, 12, 482, 306)], descriptions[letter])
	pair = [(ferrum.render(haworth_cdml(k), atoms=((7, GOLD),)), name)
		for k, name in ((ALPHA, "\u03b1-D-glucose"), (BETA, "\u03b2-D-glucose"))]
	grid(CARBS, "glucose-anomers-repaired", "The C1 hydroxyl changes sides", pair, 2, 386, 336,
		"Alpha and beta D-glucose share a six-membered ring. Their highlighted C1 hydroxyls point opposite ways.")
	grid(CARBS, "glucose-anomers", "Matched Haworth views of D-glucose; the C1 hydroxyl changes sides",
		[(pair[0][0], "\u03b1-D-glucose \u00b7 C1 OH down"),
		(pair[1][0], "\u03b2-D-glucose \u00b7 C1 OH up")], 2, 386, 336,
		"Two Haworth projections have the same D-glucose ring. The C1 OH points down on the left and up on the right.")
	forms = [*pair, (project("beta_d_ribofuranose"), "\u03b2-D-ribose"),
		(project("alpha_d_fructofuranose"), "\u03b1-D-fructose")]
	parts = [ferrum.panel(fischer, 15, 18, 210, 493), label(120, 547, "Open D-glucose", 29)]
	for i, (svg, name) in enumerate(forms):
		x, y = 268 + 303 * (i % 2), 279 * (i // 2)
		parts.extend([ferrum.panel(svg, x, y+6, 284, 229), label(x+142, y+265, name, 29)])
	save(CARBS, "sugar-rings", "Open and cyclic forms of sugars", 872, 558, parts,
		'An open D-glucose projection appears beside ring structures of alpha- and '
		'beta-D-glucose, beta-D-ribose, and alpha-D-fructose.')


def name_projection(root: etree._Element, title: str, description: str) -> None:
	root.attrib.update({"role": "img", "aria-labelledby": "title desc"})
	for index, (tag, label) in enumerate((("title", title), ("desc", description))):
		node = etree.Element("{http://www.w3.org/2000/svg}"+tag, id=tag)
		node.text = label
		root.insert(index, node)


def water_fischer() -> None:
	"""Regenerate the separately placed L02 open-chain glucose figure."""
	water = COURSE / "LECT02/djot/assets/lect02c-ch03-water"
	root = etree.fromstring(glucose_fischer_card().encode())
	x, y, width, height = map(float, root.get("viewBox").split())
	root.attrib.update({"viewBox": f"{x-5:g} {y-5:g} {width+10:g} {height+10:g}",
		"width": f"{width+10:g}", "height": f"{height+10:g}"})
	name_projection(root, "Fischer projection of D-glucose",
		"Open-chain D-glucose with the aldehyde at top and CH\u2082OH at bottom. "
		"From carbons 2 to 5 the hydroxyl groups point right, left, right and right. Rendered with Ferrum.")
	(water / "glucose-fischer-original.drawn.svg").write_bytes(etree.tostring(root, encoding="ascii"))


def summary_glucose_projections() -> None:
	"""Regenerate the three glucose views and editable Haworth source for L05."""
	for mode, key, title, description in (
		("chair", BETA, "Six-membered ring in chair conformation",
			"The chair-shaped ring contains one oxygen and bears a CH\u2082OH branch and four OH groups."),
		("fischer", "d_glucose_open", "Open-chain Fischer projection",
			"A six-carbon vertical chain has CHO at the top and CH\u2082OH at the bottom. "
			"The four OH groups point right, left, right and right."),
		("haworth", BETA, "Six-membered ring in Haworth projection",
			"A ring with one oxygen has a CH\u2082OH branch pointing up. "
			"The four OH groups point up, down, up and down from carbon 1 through carbon 4."),
	):
		svg = glucose_fischer_card(quiz_spacing=(1.46, 0.85)) if mode == "fischer" else project(key, mode)
		root = etree.fromstring(svg.encode())
		if mode == "fischer":
			# Leave a clear frame around the native glyphs at the 186-pixel quiz height.
			x, y, w, h = map(float, root.get("viewBox").split())
			root.attrib.update({"viewBox": f"{x-3} {y-3} {w+6} {h+6}", "width": str(w+6), "height": str(h+6)})
		name_projection(root, title, description)
		(SUMMARY / f"glucose-{mode}.drawn.svg").write_bytes(etree.tostring(root, encoding="ascii"))
	(SUMMARY / "glucose-haworth.cdml").write_text(haworth_cdml(BETA))


def lattice_sucrose() -> None:
	"""Regenerate the independently placed L22 sucrose projection."""
	lattice = COURSE / "LECT22/djot/assets/lect22b-intro-crystallography"
	(lattice / "lattice22-sucrose-haworth.drawn.svg").write_text(project("sucrose"))


def pentoses() -> None:
	"""Number from the native ring vertices. The question gives only the first position."""
	for key, name in (("beta_d_ribofuranose", "Ribose"), ("beta_d_2_deoxyribofuranose", "2-Deoxyribose")):
		doc = haworth_cdml(key)
		root = etree.fromstring(doc.encode())
		points = root.findall(".//{*}atom/{*}point")
		for question in (True, False):
			if question and name != "Ribose":
				continue
			svg = etree.fromstring(ferrum.render(doc, atoms=((1 if question else 2, TEAL),)).encode())
			# Older CDML used cm for projected points. Current exports use SVG document units.
			for i, (dx, dy) in enumerate(((15, 4), (12, 8), (-12, 8), (-12, 4), (-11, 3)), 1):
				if question and i > 1:
					break
				coordinates = (points[i].get(axis) for axis in ("x", "y"))
				x, y = (float(value[:-2]) * 72 / 2.54 if value.endswith("cm") else float(value)
					for value in coordinates)
				svg.append(etree.fromstring(label(x+dx, y+dy, f"{i}\u2032", 10, "#005b54").encode()))
			left, top, w, h = map(float, svg.get("viewBox").split())
			svg.set("viewBox", f"{left-21} {top-3} {w+42} {h+6}")
			content = etree.tostring(svg, encoding="unicode")
			if question:
				save(NUCLEIC, "ribofuranose-numbering", "Where are the other carbons?", 510, 385,
					[ferrum.panel(content, 0, 0, 510, 385)])
			elif name == "Ribose":
				ribose = (content, name)
			else:
				deoxy = (content, name)
	grid(NUCLEIC, "free-pentoses", "Compare carbon 2-prime", [deoxy, ribose], 2, 408, 374,
		"2-Deoxyribose and ribose rings are shown side by side. The highlighted 2-prime position carries "
		"H in deoxyribose and OH in ribose.")
	grid(NUCLEIC, "free-pentoses-reversed", "Compare carbon 2-prime", [ribose, deoxy], 2, 408, 374,
		"Ribose and 2-deoxyribose rings are shown side by side. The highlighted 2-prime position carries "
		"OH in ribose and H in deoxyribose.")


def linked_sugars() -> None:
	"""Track the bridging oxygen with the native atom ID from each connected sugar graph."""
	pairs = []
	for key, name, oxygen, linkage, description in (
		("beta_maltose", "Maltose", 5, "\u03b1(1\u21924)",
			"Two glucose rings joined through the highlighted alpha 1-to-4 glycosidic bridge."),
		("beta_lactose", "Lactose", 5, "\u03b2(1\u21924)",
			"Galactose and glucose rings joined through the highlighted beta 1-to-4 glycosidic bridge."),
		("sucrose", "Sucrose", 7, "\u03b1(1\u21942)\u03b2",
			"Glucose and fructose rings joined through a highlighted oxygen between both anomeric carbons."),
	):
		svg = ferrum.render(haworth_cdml(key), atoms=((oxygen, TEAL),))
		pairs.append((svg, name + "   " + linkage))
		grid(CARBS, name.lower(), name, [pairs[-1]], 1, 760, 380, description)
	grid(CARBS, "linkages", "Compare the oxygen bridges", pairs[:2], 2, 428, 334,
		'Maltose and lactose structures each show two sugar rings joined by a highlighted oxygen; '
		'their linkages are labeled alpha 1-to-4 and beta 1-to-4.')
	for name, key in (("glycogen", "glycogen_six"), ("amylose", "alpha_maltotriose"),
		("cellulose", "beta_cellotetraose")):
		marks = ((19, TEAL),) if name == "glycogen" else ()
		svg = ferrum.render(haworth_cdml(key), atoms=marks)
		if name == "glycogen":
			parts = [ferrum.panel(svg, 10, 5, 820, 320),
				'<path d="M532 137l46-26h19" fill="none" stroke="#00695e" stroke-width="2.5"/>',
				label(712, 119, "\u03b1(1\u21926) branch", 30, "#00695e")]
			save(CARBS, "glycogen-fragment", "Six glucose residues with an alpha(1-6) branch", 840, 329, parts,
				'Six glucose rings form two rows of three. A highlighted oxygen links carbon 1 of the '
				'upper-right ring to carbon 6 of the first ring in the lower row. This is the alpha '
				'1-to-6 branch.')
		else:
			description = (
				"Three glucose rings are connected in a chain through oxygen bridges, "
				"with their ring oxygens highlighted in red." if name == "amylose" else
				"Four glucose rings form an unbranched chain from lower left to upper right, "
				"with oxygen bridges at the \u03b2(1\u21924) linkages.")
			root = etree.fromstring(svg.encode())
			name_projection(root, f"{name.title()} fragment", description)
			(CARBS / f"{name}-fragment.drawn.svg").write_bytes(etree.tostring(root, encoding="ascii"))
	water = ferrum.molecule("water", atoms=((1, GOLD),))
	left = ferrum.render(haworth_cdml(ALPHA), atoms=((7, GOLD),))
	acceptor = ferrum.render(haworth_cdml(BETA), atoms=((10, TEAL),))
	for product, right, caption, hydrolysis in (
		(pairs[0][0], acceptor, "\u03b2-D-glucose", False),
		(pairs[0][0], acceptor, "\u03b2-D-glucose", True),
		(pairs[2][0], ferrum.render(haworth_cdml("beta_d_fructofuranose"), atoms=((8, TEAL),)),
			"\u03b2-D-fructose", False),
	):
		is_sucrose = caption.endswith("fructose")
		action = "hydrolysis" if hydrolysis else "formation"
		name = "Sucrose" if is_sucrose else "Maltose"
		mono_y, disaccharide_y = (302, 4) if hydrolysis else (4, 302)
		parts = [ferrum.panel(left, 84, mono_y, 282, 211),
			label(225, mono_y+243, "\u03b1-D-glucose", 32),
			label(445, mono_y+125, "+", 48),
			ferrum.panel(right, 524, mono_y, 282, 211),
			label(665, mono_y+243, caption, 32),
			'<path d="M445 254v40m-12-14 12 14 12-14" fill="none" stroke="#00695e" '
			'stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
			ferrum.panel(product, 30, disaccharide_y, 500, 211),
			label(280, disaccharide_y+243, name, 32),
			label(576, disaccharide_y+125, "+", 48),
			ferrum.panel(water, 648, disaccharide_y+55, 162, 110),
			label(729, disaccharide_y+243, "Water", 32),
			label(222, 604, "Green  \u00b7  bridging oxygen", 28, "#00695e"),
			label(673, 604, "Gold  \u00b7  oxygen in water", 28, "#854e00")]
		directory = CARBS if is_sucrose else CARBS.parent / "lect04b-polymers"
		if hydrolysis:
			description = (
				'Maltose and water yield two glucose rings. The teal bridge oxygen becomes the OH on '
				'carbon 4 of the right glucose. The gold water oxygen becomes the OH on carbon 1 of the '
				'left glucose.')
		elif is_sucrose:
			description = (
				'Glucose and fructose form sucrose and water. Teal traces the oxygen from the fructose '
				'carbon 2 OH into the bridge, and gold traces the oxygen from the glucose carbon 1 OH '
				'into water.')
		else:
			description = (
				'Two glucose rings form maltose and water. Teal traces the oxygen from the right '
				'glucose\u2019s carbon 4 OH into the bridge, and gold traces the oxygen from the left '
				'glucose\u2019s carbon 1 OH into water.')
		save(directory, f"{name.lower()}-{action}-atom-map", f"{name} {action}", 890, 621, parts, description)



def main() -> None:
	fischer_series()
	glucose()
	linked_sugars()


if __name__ == "__main__":
	main()
