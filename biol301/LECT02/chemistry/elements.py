"""Rebuild Lecture 02B molecular figures with the Ferrum renderer."""

import pathlib
import xml.sax.saxutils

import lxml.etree as etree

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


def valence_shell(x: int, y: int, element: str) -> str:
	"""Draw one outer shell in a schematic model of electron counting."""
	radius = {"O": 75, "H": 43}[element]
	result = (
		f'<circle cx="{x}" cy="{y}" r="{radius}" fill="none" stroke="#628098" stroke-width="3"/>'
		f'<circle cx="{x}" cy="{y}" r="21" fill="#edf3f7" stroke="#628098" stroke-width="2"/>'
		+ label(x, y + 8, element, 24, True)
	)
	return result


def electron_dots(*points: tuple[int, int]) -> str:
	result = "".join(
		f'<circle cx="{x}" cy="{y}" r="7" fill="#215c80" stroke="white" stroke-width="1.5"/>'
		for x, y in points
	)
	return result


def shared_pair(x: int, y: int, angle: int = 0) -> str:
	result = (
		f'<g transform="translate({x} {y}) rotate({angle})">'
		'<rect x="-19" y="-10" width="38" height="20" rx="10" fill="#fae6b9" stroke="#9a5513"/>'
		+ electron_dots((-8, 0), (8, 0))
		+ '</g>'
	)
	return result


def shell_comparison(key: str, title: str, source_figure: str, description: str,
	pairs: str, separate: str, shared: str) -> None:
	write_figure(
		f"{key}-electron-sharing.drawn.svg", 706, 337, title,
		f"{description} Only valence electrons are shown. The shell diagram is redrawn from "
		f"OpenStax, Biology 2e, Figure {source_figure} (CC BY-NC-SA 4.0). "
		"The structural formula is rendered with Ferrum.",
		label(173, 29, "Separate atoms", 28, True),
		label(530, 29, "Shared electrons", 28, True),
		f'<g id="separate-atoms">{separate}</g>',
		'<path d="M338 152h30m-10-10 10 10-10 10" fill="none" stroke="#20354a" '
		'stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>',
		f'<g id="shared-electrons">{shared}</g>',
		label(173, 273, "Valence electrons only", 23),
		label(530, 273, pairs, 23),
		molecule(key, 464, 281, 132, 53),
	)


def electron_sharing_figures() -> None:
	separate_water = (
		valence_shell(173, 119, "O") + valence_shell(78, 205, "H") + valence_shell(268, 205, "H")
		+ electron_dots((132, 59), (149, 49), (197, 49), (214, 59), (119, 171), (227, 171),
			(68, 163), (278, 163))
	)
	shared_water = (
		valence_shell(530, 119, "O") + valence_shell(452, 180, "H") + valence_shell(608, 180, "H")
		+ electron_dots((489, 59), (506, 49), (554, 49), (571, 59))
		+ shared_pair(477, 159, 52) + shared_pair(583, 159, -52)
	)
	shell_comparison(
		"water", "Electron sharing in water", "2.9",
		"Each hydrogen shares one pair with oxygen, and oxygen keeps two lone pairs.",
		"One shared pair per O-H bond", separate_water, shared_water,
	)

	separate_oxygen = (
		valence_shell(88, 144, "O") + valence_shell(250, 144, "O")
		+ electron_dots((79, 70), (97, 70), (14, 135), (14, 153), (158, 118), (158, 170),
			(241, 70), (259, 70), (324, 135), (324, 153), (180, 118), (180, 170))
	)
	shared_oxygen = (
		valence_shell(467, 144, "O") + valence_shell(593, 144, "O")
		+ electron_dots((458, 70), (476, 70), (393, 135), (393, 153),
			(584, 70), (602, 70), (667, 135), (667, 153))
		+ shared_pair(530, 132) + shared_pair(530, 156)
	)
	shell_comparison(
		"oxygen", "Electron sharing in molecular oxygen", "2.10",
		"Two oxygen atoms share two pairs, and each oxygen keeps two lone pairs. "
		"The shell model shows the formal double bond.",
		"Two shared pairs in O=O", separate_oxygen, shared_oxygen,
	)


def main() -> None:
	bond_order()
	classification()
	opioid_figures()
	original_model_insets()
	electron_sharing_figures()


if __name__ == "__main__":
	main()
