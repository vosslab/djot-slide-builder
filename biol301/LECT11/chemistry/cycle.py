"""Rebuild the butane isomers and carbon oxidation comparison."""

from pathlib import Path
from xml.sax.saxutils import escape

from biol301.chemistry.ferrum import molecule, panel

COURSE = Path(__file__).resolve().parents[2]
ENZYMES = COURSE / 'LECT11/djot/assets/lect11b-enzymes'
GLYCOLYSIS = COURSE / 'LECT11/djot/assets/lect11c-glycolysis'
REVIEW = COURSE / 'LECT16/djot/assets/lect16c-chapter_8-11-review'
BLUE = '#076DAD'
ORANGE = '#B74300'
INK = '#333333'
OXIDATION_SERIES = (
	('methane', 'Methane', '4(-1)', '-4'),
	('methanol', 'Methanol', '3(-1) + 1', '-2'),
	('formaldehyde', 'Formaldehyde', '2(-1) + 2', '0'),
	('formic-acid', 'Formic acid', '-1 + 1 + 2', '+2'),
	('carbon-dioxide', 'Carbon dioxide', '2(+2)', '+4'),
)
OXIDATION_TITLE = 'Carbon oxidation numbers in five one-carbon molecules'


def figure(width: int, height: int, title: str, description: str, content: list[str]) -> str:
	return (
		f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
		f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc" '
		f'font-family="Atkinson Hyperlegible Next, sans-serif" fill="{INK}">\n'
		f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>\n'
		+ '\n'.join(content) + '\n</svg>\n'
	)


def label(
	x: int, y: int, text: str, size: int, *, color: str = INK, weight: int = 700, anchor: str = 'middle',
) -> str:
	return (
		f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}" '
		f'font-size="{size}" font-weight="{weight}">{escape(text)}</text>'
	)


def butane_isomers() -> None:
	for key, name, description in (
		('isobutane', 'Isobutane', 'A central CH is bonded to three CH\u2083 groups.'),
		('n-butane', 'n-Butane', 'Four carbons form one unbranched chain.'),
	):
		content = [panel(molecule(key, expanded=True), 32, 8, 386, 184), label(225, 230, name, 27)]
		artwork = figure(450, 244, name, description, content)
		(ENZYMES / f'{key}.drawn.svg').write_text(artwork, encoding='ascii', errors='xmlcharrefreplace')


def carbon_oxidation() -> None:
	content = [
		label(20, 36, 'Count the bonds at carbon', 29, anchor='start'),
		label(20, 82, 'C-H = -1', 25, color=BLUE, anchor='start'),
		label(247, 82, 'C-O = +1', 25, color=ORANGE, anchor='start'),
		label(483, 82, 'C=O = +2', 25, color=ORANGE, anchor='start'),
		label(716, 82, 'O-H is outside the count', 25, anchor='start'),
		'<path d="M20 105H1060" stroke="#cccccc" stroke-width="2"/>',
	]
	for index, (key, name, terms, oxidation_number) in enumerate(OXIDATION_SERIES):
		x = 108 + 216 * index
		content.extend([
			label(x, 147, name, 26),
			panel(molecule(key, expanded=True), x - 91, 165, 182, 155),
			label(x, 347, terms, 24, weight=600),
			label(x, 402, oxidation_number, 41),
		])
	content.extend([
		'<path d="M108 422H972 M108 410V422 M324 410V422 M540 410V422 M756 410V422 M972 410V422" '
		'stroke="#666666" fill="none" stroke-width="2"/>',
		label(540, 466, 'Carbon oxidation number', 26),
		label(22, 466, '<- More reduced', 22, color=BLUE, anchor='start'),
		label(1058, 466, 'More oxidized ->', 22, color=ORANGE, anchor='end'),
	])
	description = (
		'Each C-H bond contributes minus one, each C-O single bond contributes plus one, '
		'and each C=O double bond contributes plus two. O-H bonds do not touch carbon. '
		'Methane has four C-H bonds (-4). Methanol has three C-H bonds and one C-O bond (-2). '
		'Formaldehyde has two C-H bonds and one C=O bond (0). Formic acid has one C-H bond, '
		'one C-O bond, and one C=O bond (+2). Carbon dioxide has two C=O bonds (+4).'
	)
	artwork = figure(1080, 490, OXIDATION_TITLE, description, content)
	(GLYCOLYSIS / 'carbon-oxidation.drawn.svg').write_text(artwork, encoding='ascii', errors='xmlcharrefreplace')


def review_carbon_oxidation() -> None:
	"""Compose the wider comparison used in the chapter review."""
	ink, quiet, blue, orange = '#192c40', '#425c70', '#1d6091', '#874313'
	standard = {'line_width': '2.35', 'font_size': '16', 'line_color': ink}
	content = [
		label(24, 38, 'Count the bonds at carbon', 29, color=ink, anchor='start'),
		label(30, 86, 'C\u2013H: \u22121', 28, color=blue, anchor='start'),
		label(270, 86, 'C\u2013O: +1', 28, color=orange, anchor='start'),
		label(500, 86, 'C=O: +2', 28, color=orange, anchor='start'),
		label(724, 86, 'Exclude O\u2013H bonds', 27, color=quiet, anchor='start'),
		'<path d="M24 108 H1125" fill="none" stroke="#b9cad3" stroke-width="2.5"/>',
	]
	for index, (key, name, terms, oxidation_number) in enumerate(OXIDATION_SERIES):
		x = 115 + 230 * index
		content.extend([
			label(x, 151, name, 28, color=ink),
			panel(molecule(key, expanded=True, standard=standard), x - 108, 164, 216, 181),
			label(x, 388, terms.replace('-', '\u2212'), 31, color=ink, weight=600),
			label(x, 448, oxidation_number.replace('-', '\u2212'), 46, color=ink),
		])
	content.extend([
		'<path d="M115 471 H1035 M115 457 V471 M345 457 V471 M575 457 V471 M805 457 V471 M1035 457 V471" '
		'fill="none" stroke="#7892a0" stroke-width="2.5"/>',
		label(575, 518, 'Carbon oxidation number', 29, color=ink),
		label(26, 518, '\u2190 More reduced', 23, color=blue, anchor='start'),
		label(1122, 518, 'More oxidized \u2192', 23, color=orange, anchor='end'),
	])
	description = (
		'Each C\u2013H bond contributes minus one, each C\u2013O single bond plus one, and each C=O '
		'double bond plus two. O\u2013H bonds do not touch carbon. Methane is minus four, methanol '
		'minus two, formaldehyde zero, formic acid plus two, and carbon dioxide plus four.'
	)
	provenance = 'Ferrum Rust CLI validate/render with PubChem entries 297, 887, 712, 284 and 280.'
	font = 'Atkinson Hyperlegible Next, Atkinson Hyperlegible, Arial, sans-serif'
	artwork = (
		'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1150 542" role="img" '
		f'aria-labelledby="title description" font-family="{font}" stroke-linejoin="round" stroke-linecap="round">\n'
		f'<title id="title">{OXIDATION_TITLE}</title>\n'
		f'<desc id="description">{description}</desc>\n<metadata>{provenance}</metadata>\n'
		+ ''.join(content) + '\n</svg>\n'
	)
	(REVIEW / 'carbon-oxidation.drawn.svg').write_text(artwork, encoding='utf-8')


def main() -> None:
	butane_isomers()
	carbon_oxidation()
	review_carbon_oxidation()


if __name__ == '__main__':
	main()
