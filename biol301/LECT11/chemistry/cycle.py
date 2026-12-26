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
	molecules = (
		('methane', 'Methane', '4(-1)', '-4'),
		('methanol', 'Methanol', '3(-1) + 1', '-2'),
		('formaldehyde', 'Formaldehyde', '2(-1) + 2', '0'),
		('formic-acid', 'Formic acid', '-1 + 1 + 2', '+2'),
		('carbon-dioxide', 'Carbon dioxide', '2(+2)', '+4'),
	)
	for index, (key, name, terms, oxidation_number) in enumerate(molecules):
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
	artwork = figure(1080, 490, 'Carbon oxidation numbers in five one-carbon molecules', description, content)
	for assets in (GLYCOLYSIS, REVIEW):
		(assets / 'carbon-oxidation.drawn.svg').write_text(artwork, encoding='ascii', errors='xmlcharrefreplace')


def main() -> None:
	butane_isomers()
	carbon_oxidation()


if __name__ == '__main__':
	main()
