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
CARBON = COURSE / "LECT03/djot/assets/lect03c-ch04-carbon"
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
	return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial,sans-serif" '
		f'font-size="{size}" fill="{color}">{xml.sax.saxutils.escape(words)}</text>')


def save(directory: pathlib.Path, name: str, title: str, w: int, h: int, parts: list[str]) -> None:
	body = "\n".join(parts)
	(directory / f"{name}.drawn.svg").write_text(
		f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
		f'role="img"><title>{xml.sax.saxutils.escape(title)}</title>\n{body}\n</svg>\n',
		encoding="ascii", errors="xmlcharrefreplace")


def grid(directory: pathlib.Path, name: str, title: str, items: list[tuple[str, str]],
	columns: int, width: int, height: int) -> None:
	"""Keep a common scale for the projections in a comparison."""
	sizes = [tuple(map(float, etree.fromstring(svg.encode()).get("viewBox").split()[2:])) for svg, _ in items]
	scale = min(min((width - 42) / w, (height - 62) / h) for w, h in sizes)
	parts = []
	for i, ((svg, caption), (w, h)) in enumerate(zip(items, sizes, strict=True)):
		cx, top = (i % columns + 0.5) * width, (i // columns) * height
		parts.append(ferrum.panel(svg, cx - w*scale/2, top + (height - 42 - h*scale)/2, w*scale, h*scale))
		parts.append(label(cx, top + height - 13, caption))
	save(directory, name, title, width * columns, height * ((len(items) + columns - 1) // columns), parts)


def fischer_series() -> None:
	for name, family, series, title in (
		("d-aldohexoses", ("allose", "altrose", "glucose", "mannose", "gulose", "idose", "galactose", "talose"),
			("d",), "Eight D-aldohexoses"),
		("ketohexoses", ("psicose", "fructose", "sorbose", "tagatose"), ("d", "l"), "D and L ketohexoses"),
	):
		keys = [f"{prefix}_{sugar}_open" for prefix in series for sugar in family]
		grid(CARBON, name, title, [(project(k, "fischer"), CATALOG[k]["name"].removeprefix("Open-chain "))
			for k in keys], 4, 232, 380)
	grid(CARBS, "glucose-isomer-evidence", "Three sugars with the same formula",
		[(project("d_" + s + "_open", "fischer"), "D-" + s) for s in ("glucose", "galactose", "fructose")],
		3, 252, 380)
	grid(CARBS, "classify-two-sugars", "Count the carbons and find each carbonyl",
		[(ferrum.molecule(k, expanded=True), letter) for k, letter in
			(("aldopentose_open", "A"), ("ketohexose_open", "B"))], 1, 560, 215)
	grid(CARBS, "sugar-classes", "Carbonyl position and carbon count",
		[(project(key, "fischer"), name) for key, name in (
			("d_glyceraldehyde", "Aldose, 3 C"), ("dihydroxyacetone", "Ketose, 3 C"),
			("d_ribose_open", "Ribose, 5 C"), ("d_glucose_open", "Glucose, 6 C"))], 4, 235, 415)


def glucose() -> None:
	fischer = project("d_glucose_open", "fischer")
	chair = project(BETA, "chair")
	water = COURSE / "LECT02/djot/assets/lect02c-ch03-water"
	(water / "glucose-fischer-original.drawn.svg").write_text(fischer)
	for name, svg in (("chair", chair), ("fischer", fischer), ("haworth", project(BETA))):
		(SUMMARY / f"glucose-{name}.drawn.svg").write_text(svg)
	(SUMMARY / "glucose-haworth.cdml").write_text(haworth_cdml(BETA))
	for letter, name, svg in (("A", "glucose", chair), ("D", "glucose-open-chain", fischer)):
		save(CARBS.parent / "lect04d-lipid", f"quiz-{letter}-{name}", f"Structure {letter}", 430, 316, [
			ferrum.panel(svg, 92, 12, 325, 291),
			'<circle cx="48" cy="48" r="31" fill="#17324d"/>', label(48, 62, letter, 42, "white")])
	pair = [(ferrum.render(haworth_cdml(k), atoms=((7, GOLD),)), name)
		for k, name in ((ALPHA, "\u03b1-D-glucose"), (BETA, "\u03b2-D-glucose"))]
	for directory, name in ((CARBON, "glucose-anomers-vector"), (CARBS, "glucose-anomers-repaired")):
		grid(directory, name, "The C1 hydroxyl changes sides", pair, 2, 386, 336)
	forms = [(fischer, "Open D-glucose"), *pair,
		(project("beta_d_ribofuranose"), "\u03b2-D-ribose"), (project("alpha_d_fructofuranose"), "\u03b1-D-fructose")]
	parts = [ferrum.panel(fischer, 18, 20, 245, 495), label(140, 557, forms[0][1])]
	for i, (svg, name) in enumerate(forms[1:]):
		x, y = 300 + 340 * (i % 2), 285 * (i // 2)
		parts.extend([ferrum.panel(svg, x, y+8, 312, 222), label(x+156, y+266, name)])
	save(CARBS, "sugar-rings", "Open and cyclic forms of sugars", 966, 574, parts)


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
			# CDML points use cm. Place number labels in the SVG's point coordinate system.
			for i, (dx, dy) in enumerate(((15, 4), (12, 8), (-12, 8), (-12, 4), (-11, 3)), 1):
				if question and i > 1:
					break
				x, y = (float(points[i].get(d).removesuffix("cm")) * 72 / 2.54 for d in ("x", "y"))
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
	grid(NUCLEIC, "free-pentoses", "Compare carbon 2-prime", [deoxy, ribose], 2, 408, 374)
	grid(NUCLEIC, "free-pentoses-reversed", "Compare carbon 2-prime", [ribose, deoxy], 2, 408, 374)


def linked_sugars() -> None:
	"""Track the bridging oxygen with the native atom ID from each connected sugar graph."""
	pairs = []
	for key, name, oxygen, linkage in (
		("beta_maltose", "Maltose", 5, "\u03b1(1\u21924)"), ("beta_lactose", "Lactose", 5, "\u03b2(1\u21924)"),
		("sucrose", "Sucrose", 7, "\u03b1(1\u21942)\u03b2"),
	):
		svg = ferrum.render(haworth_cdml(key), atoms=((oxygen, TEAL),))
		pairs.append((svg, name + "   " + linkage))
		grid(CARBS, name.lower(), name, [pairs[-1]], 1, 760, 380)
	grid(CARBS, "linkages", "Compare the oxygen bridges", pairs[:2], 2, 620, 345)
	lattice = COURSE / "LECT22/djot/assets/lect22b-intro-crystallography"
	(lattice / "lattice22-sucrose-haworth.drawn.svg").write_text(project("sucrose"))
	for name, key in (("glycogen", "glycogen_six"), ("amylose", "alpha_maltotriose"),
		("cellulose", "beta_cellotetraose")):
		marks = ((19, TEAL),) if name == "glycogen" else ()
		(CARBS / f"{name}-fragment.drawn.svg").write_text(ferrum.render(haworth_cdml(key), atoms=marks))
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
		parts = [ferrum.panel(left, 5, 12, 229, 210), label(120, 265, "\u03b1-D-glucose"),
			label(259, 138, "+", 42), ferrum.panel(right, 290, 12, 235, 210), label(408, 265, caption),
			label(585, 143, "\u2190" if hydrolysis else "\u2192", 68, "#00695e"),
			ferrum.panel(product, 659, 12, 465, 210), label(890, 265, name), label(1150, 138, "+", 42),
			ferrum.panel(water, 1180, 76, 132, 88), label(1245, 265, "Water"),
			label(385, 318, "Green   \u00b7   bridging oxygen", 25, "#00695e"),
			label(925, 318, "Gold   \u00b7   oxygen in water", 25, "#854e00")]
		directory = CARBS if is_sucrose else CARBS.parent / "lect04b-polymers"
		save(directory, f"{name.lower()}-{action}-atom-map", f"{name} {action}", 1325, 340, parts)


def main() -> None:
	fischer_series()
	glucose()
	pentoses()
	linked_sugars()


if __name__ == "__main__":
	main()
