"""Rebuild Lecture 02B molecular figures with the Ferrum renderer."""

import base64
import io
import pathlib
import xml.sax.saxutils

import lxml.etree as etree
from PIL import Image

from biol301.chemistry import ferrum


ASSETS = pathlib.Path(__file__).resolve().parents[1] / "djot/assets/lect02b-ch02-elements"
SVG_NS = "http://www.w3.org/2000/svg"


def label(x: float, y: float, value: str, size: int = 24, bold: bool = False, anchor: str = "middle") -> str:
	weight = "bold" if bold else "normal"
	return (
		f'<text x="{x}" y="{y}" fill="#20354a" font-family="Arial,sans-serif" '
		f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">'
		f'{xml.sax.saxutils.escape(value)}</text>'
	)


def write_figure(filename: str, width: int, height: int, title: str, description: str, *parts: str) -> None:
	content = "\n".join(parts)
	svg = (
		f'<svg xmlns="{SVG_NS}" width="{width}" height="{height}" viewBox="0 0 {width} {height}">'
		f"<title>{title}</title><desc>{description}</desc>\n{content}\n</svg>\n"
	)
	(ASSETS / filename).write_text(svg, encoding="ascii", errors="xmlcharrefreplace")


def molecule(key: str, x: float, y: float, width: float, height: float, *, expanded: bool = True) -> str:
	return ferrum.panel(ferrum.molecule(key, expanded=expanded), x, y, width, height)


def replace_insets(filename: str, **insets: str) -> None:
	path = ASSETS / f"{filename}.drawn.svg"
	root = etree.parse(path)
	for identifier, payload in insets.items():
		placeholder, = root.xpath("//*[@id=$identifier]", identifier=identifier)
		group = etree.fromstring(f'<g xmlns="{SVG_NS}" id="{identifier}">{payload}</g>')
		placeholder.getparent().replace(placeholder, group)
	root.write(path, encoding="ASCII", xml_declaration=True)


def bond_order() -> None:
	parts = []
	for y, key, name, count in (
		(0, "ethane", "Single bond", "1 shared electron pair"),
		(120, "ethene", "Double bond", "2 shared electron pairs"),
		(240, "ethyne", "Triple bond", "3 shared electron pairs"),
	):
		parts.extend((
			label(12, y + 48, name, 31, True, "start"),
			label(12, y + 78, count, 23, anchor="start"),
			molecule(key, 300, y + 9, 255, 99),
		))
	write_figure(
		"carbon-bond-order.drawn.svg", 590, 360, "Carbon-carbon bond orders",
		"Ethane, ethene, and ethyne illustrate one, two, and three shared electron pairs.",
		*parts,
	)


def classification() -> None:
	rows = [
		(molecule("chlorine", 32, 7, 238, 48), "Nonpolar covalent", "Equal sharing"),
		(
			molecule("hydrogen-chloride", 32, 27, 238, 31)
			+ label(103, 25, "\u03b4\u2212", 21) + label(194, 25, "\u03b4+", 21),
			"Polar covalent", "Shared electrons pulled toward Cl",
		),
		(
			molecule("sodium-ion", 75, 14, 61, 34) + label(150, 35, "\u00b7\u00b7\u00b7", 28)
			+ molecule("chloride-ion", 165, 14, 61, 34),
			"Ionic attraction", "Electron transfer forms charged ions",
		),
		(
			molecule("carbon-dioxide", 32, 27, 238, 31)
			+ label(64, 24, "\u03b4\u2212", 19) + label(150, 24, "\u03b4+", 19)
			+ label(240, 24, "\u03b4\u2212", 19)
			+ label(112, 25, "\u2190", 27) + label(191, 25, "\u2192", 27),
			"Two polar bonds in linear CO\u2082", "Opposite bond dipoles cancel",
		),
	]
	parts = []
	for i, (drawing, title, detail) in enumerate(rows):
		row = (
			'<rect x="3" y="2" width="750" height="66" rx="8" fill="#faf9f6" stroke="#bbb"/>'
			+ drawing
			+ label(304, 28, title, 23, True, "start") + label(304, 54, detail, 21, anchor="start")
		)
		parts.append(f'<g transform="translate(0 {i * 77})">{row}</g>')
	write_figure(
		"bond-classification-answer.drawn.svg", 756, 305, "Bond classification examples",
		"Chlorine shares equally. Hydrogen chloride is polar. Sodium and chloride ions attract. "
		"Carbon dioxide has two opposing bond dipoles.",
		*parts,
	)


def amine_inset(key: str, atom_index: int, x: float, y: float, width: float, height: float, color: str) -> str:
	"""Circle the teaching target at Ferrum's native atom position."""
	svg = ferrum.molecule(key, skeletal=True)
	cdml = etree.fromstring(ferrum.molecule_cdml(key, skeletal=True).encode())
	atom, = cdml.xpath("//*[local-name()='atom' and @id=$name]", name=f"ferrum-atom-v1-{atom_index}")
	if atom.get("name") != "N":
		raise ValueError(f"{key}: expected an amine nitrogen at position {atom_index}")
	point, = atom.xpath("./*[local-name()='point']")
	root = etree.fromstring(svg.encode())
	children = "".join(etree.tostring(child, encoding="unicode") for child in root)
	container = (
		f'<svg xmlns="{SVG_NS}" viewBox="{root.attrib["viewBox"]}">{children}'
		f'<circle cx="{point.attrib["x"]}" cy="{point.attrib["y"]}" r="9" fill="none" '
		f'stroke="{color}" stroke-width="2.8"/></svg>'
	)
	return ferrum.panel(container, x, y, width, height)


def opioid_figures() -> None:
	write_figure(
		"morphine-fentanyl.drawn.svg", 920, 370, "Morphine and fentanyl",
		"The tertiary amine nitrogen is circled in each molecule.",
		amine_inset("morphine", 1, 35, 15, 350, 300, "#236089"),
		amine_inset("fentanyl", 8, 420, 15, 465, 300, "#236089"),
		label(210, 355, "Morphine", 31, True),
		label(650, 355, "Fentanyl", 31, True),
	)
	replace_insets(
		"endorphin-morphine-receptor",
		ferrum_morphine=(
			amine_inset("morphine", 1, 558, 100, 270, 145, "#c8383c")
			+ '<path d="M703 211 L733 225" fill="none" stroke="#c8383c" stroke-width="1.5"/>'
			+ label(739, 232, "Amine", 15, True, "start")
		),
	)


def original_model_insets() -> None:
	replace_insets("hydrogen-molecule", ferrum_hydrogen=molecule("hydrogen", 447, 396, 106, 43))
	replace_insets(
		"refresh-polar-covalent",
		ferrum_hydrogen=molecule("hydrogen", 164, 412, 275, 58),
		ferrum_hcl=molecule("hydrogen-chloride", 750, 412, 275, 58),
	)
	replace_insets(
		"molecular-representations",
		ferrum_hydrogen=molecule("hydrogen", 585, 135, 110, 70),
		ferrum_oxygen=molecule("oxygen", 585, 248, 110, 70),
		ferrum_water=molecule("water", 590, 358, 100, 47) + label(640, 429, "Actual angle 104.5\u00b0", 16),
		ferrum_methane=molecule("methane", 591, 452, 98, 91),
	)


def cropped_image(filename: str, box: tuple[int, int, int, int], x: int, y: int) -> str:
	"""Keep the supplied OpenStax shell image as raster pixels in the composite."""
	with Image.open(ASSETS / filename) as original:
		image = original.crop(box)
		buffer = io.BytesIO()
		image.save(buffer, format="PNG")
	encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
	return (
		f'<image x="{x}" y="{y}" width="{image.width}" height="{image.height}" '
		f'href="data:image/png;base64,{encoded}"/>'
	)


def openstax_insets() -> None:
	source = "OpenStax, Biology 2e"
	license_name = "CC BY-NC-SA 4.0"
	write_figure(
		"openstax-figure-2-9-with-ferrum.svg", 800, 381, "Electron sharing in water",
		f"Adapted from {source}, Figure 2.9, {license_name}. Shell model with a Ferrum formula.",
		cropped_image("openstax-figure-2-9.jpg", (0, 0, 800, 309), 0, 0),
		cropped_image("openstax-figure-2-9.jpg", (0, 309, 500, 381), 0, 309),
		molecule("water", 628, 314, 145, 60),
	)
	write_figure(
		"openstax-figure-2-10-with-ferrum.svg", 1538, 389, "Electron sharing in oxygen",
		f"Adapted from {source}, Figure 2.10, {license_name}. Shell model with a Ferrum formula.",
		cropped_image("openstax-figure-2-10.png", (0, 0, 1538, 327), 0, 0),
		cropped_image("openstax-figure-2-10.png", (0, 327, 865, 389), 0, 327),
		molecule("oxygen", 1159, 331, 144, 56),
	)


def main() -> None:
	bond_order()
	classification()
	opioid_figures()
	original_model_insets()
	openstax_insets()


if __name__ == "__main__":
	main()
