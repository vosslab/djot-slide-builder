"""Build the chapter summary's Ferrum molecules and oxygen-tracing exercise."""

import pathlib

from lxml import etree

from biol301.chemistry import ferrum
from biol301.LECT04.chemistry import lipids, sugars


ASSETS = pathlib.Path(__file__).resolve().parents[1] / 'djot/assets/lect05d-chap5_summary'
STANDARD = {'line_width': '2.8px', 'font_size': '24', 'bond_width': '7'}
TEAL, GOLD = '#7adac4', '#ffd580'


def text(x: float, y: float, words: str, size: int, color: str = '#213547') -> str:
	return (f'<text x="{x}" y="{y}" text-anchor="middle" '
		f'font-family="Atkinson Hyperlegible Next, Arial, sans-serif" '
		f'font-size="{size}" fill="{color}">{words}</text>')


def save(name: str, title: str, width: int, height: int, parts: list[str]) -> None:
	content = '\n'.join(parts)
	(ASSETS / f'{name}.drawn.svg').write_text(
		f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
		f'viewBox="0 0 {width} {height}" role="img"><title>{title}</title>\n{content}\n</svg>\n',
		encoding='ascii', errors='xmlcharrefreplace',
	)


def tripalmitin(oxygens: tuple[int, ...] = ()) -> str:
	"""Use larger native glyphs and strokes for the broad, three-chain panel."""
	return ferrum.molecule('tripalmitin', skeletal=True, standard={'line_width': '4px', 'font_size': '24'},
		atoms=tuple((i, '#bde8dc') for i in oxygens))


def ester_transfer() -> None:
	"""Render the lecture demonstrations and the reactant-only practice cue."""
	for name in ('trace-ester-oxygen-ferrum', 'trace-ester-oxygen', 'fat-esterification'):
		practice = name == 'trace-ester-oxygen'
		glycerol = ferrum.molecule('glycerol', skeletal=True, standard=STANDARD,
			atoms=() if practice else ((5, TEAL),))
		ester = ferrum.molecule('glyceryl-1-monopropionate', skeletal=True, standard=STANDARD,
			atoms=() if practice else ((4, TEAL),))
		leaving, product = ((), ())
		title = 'Track a glycerol oxygen into an ester'
		description = ('Glycerol and propanoic acid form a monoacylglycerol and water. '
			'Teal marks the same oxygen in one glycerol hydroxyl and the ester linkage.')
		if practice:
			title = 'Oxygen-tracing exercise'
			description = ('Glycerol and propanoic acid appear before the reaction arrow. '
				'A star marks the oxygen of the terminal hydroxyl on the right of glycerol. '
				'Monoacylglycerol and water appear after the arrow.')
			molecule = etree.fromstring(ferrum.molecule_cdml('glycerol').encode())
			oxygen = list(molecule.iter(ferrum.CDML + 'atom'))[5]
			point = oxygen.find(ferrum.CDML + 'point')
			drawing = etree.fromstring(glycerol.encode())
			etree.SubElement(drawing, '{http://www.w3.org/2000/svg}path', id='oxygen-star',
				d='M0 -12 3.4 -4.7 11.4 -3.7 5.5 1.8 7.1 9.7 0 5.8 -7.1 9.7 -5.5 1.8 -11.4 -3.7 -3.4 -4.7Z',
				fill='#006651', transform=f'translate({point.get("x")} {float(point.get("y")) - 23})')
			glycerol = etree.tostring(drawing, encoding='unicode')
		elif name == 'fat-esterification':
			title = 'One net esterification with a fatty acid'
			leaving, product = (((4, GOLD),), ((1, GOLD),))
			description += ' Gold follows the carboxyl hydroxyl oxygen into water.'
		acid = ferrum.molecule('propanoic-acid', skeletal=True, standard=STANDARD, atoms=leaving)
		water = ferrum.molecule('water', expanded=True, standard=STANDARD, atoms=product)
		save(name, title, 1075, 236, [f'<desc>{description}</desc>',
			ferrum.panel(glycerol, 5, 10, 220, 175),
			text(115, 218, 'Glycerol', 30),
			text(240, 106, '+', 38),
			text(357, 218, 'Propanoic acid', 30),
			'<path d="M459 91h58m-12-9 12 9-12 9" fill="none" stroke="#006651" '
			'stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>',
			ferrum.panel(ester, 548, 10, 365, 175),
			text(730, 218, 'Monoacylglycerol', 30),
			text(932, 106, '+', 38),
			text(1011, 218, 'Water', 30),
			ferrum.panel(acid, 267, 10, 180, 175),
			ferrum.panel(water, 957, 10, 108, 175),
		])


def haworth_card() -> None:
	"""Place the existing Ferrum Haworth drawing in the lettered 04D question card."""
	haworth = sugars.project(sugars.BETA)
	save('glucose-haworth-card-c', 'Structure C', 430, 316, [
		'<desc>A six-membered oxygen-containing ring bears CH2OH and several OH groups; '
		'the diagram is marked C.</desc>',
		ferrum.panel(haworth, 112, 12, 300, 291),
		'<circle cx="48" cy="48" r="31" fill="#17324d"/>',
		text(48, 62, 'C', 42, 'white'),
	])


def quiz_molecules() -> None:
	"""Fit long chains and fused-ring structures with space around the ink."""
	for key, title, description in (
		('hydrocortisone-acetate', 'Four fused rings with an ester-bearing side chain',
			'The structure has four fused carbon rings, an acetate ester, ketone groups and hydroxyl groups.'),
		('tripalmitin', 'Three chains joined to a central backbone',
			'Three long hydrocarbon chains each connect to the three-carbon center through an ester linkage.'),
		('linoleic-acid', 'Long hydrocarbon chain with two bends',
			'A long hydrocarbon chain has two cis double bonds and a terminal COOH group.'),
	):
		if key == 'tripalmitin':
			full, detail = lipids.ester_drawing(overview_line_width='6px')
			overview = etree.fromstring(full.encode())
			left, top, width, height = detail.get('viewBox').split()
			etree.SubElement(overview, lipids.SVG+'rect', x=left, y=top, width=width, height=height,
				fill='none', stroke='#176568', attrib={'stroke-width': '5'})
			# Match the inset viewport to the source box so all three tails meet its edge at the same cut.
			inset_width = 290 * float(width) / float(height)
			save('tripalmitin-ferrum', title, 1014, 300, [f'<desc>{description}</desc>',
				ferrum.panel(etree.tostring(overview, encoding='unicode'), 5, 55, 504, 240),
				'<path d="M318 213L555 115" fill="none" stroke="#176568" stroke-width="1.8"/>',
				lipids.detail_panel(detail, 555, 4, inset_width, 290),
				f'<rect x="555" y="4" width="{inset_width}" height="290" fill="none" '
				'stroke="#176568" stroke-width="2"/>'])
			continue
		svg = ferrum.molecule(key, skeletal=True, standard=STANDARD)
		diagram = etree.fromstring(svg.encode())
		diagram.set('role', 'img')
		for tag, content in (('desc', description), ('title', title)):
			node = etree.Element(f'{{http://www.w3.org/2000/svg}}{tag}')
			node.text = content
			diagram.insert(0, node)
		left, top, width, height = map(float, diagram.get('viewBox').split())
		diagram.set('viewBox', f'{left-5} {top-5} {width+10} {height+10}')
		diagram.set('width', str(width+10))
		diagram.set('height', str(height+10))
		output = ASSETS / f'{key}-ferrum.drawn.svg'
		etree.ElementTree(diagram).write(str(output), encoding='US-ASCII')


def archived_lipid_structures() -> None:
	"""Keep the four unlabelled quiz choices and the separate teaching panel."""
	for key, cid, title, description, w, h in (
		('hydrocortisone-acetate', 5744, 'Structure B with four fused rings',
			'The structure bears two hydroxyl groups, two ketones, and an acetate ester. '
			'Wedges show the stereochemistry.', 560, 212),
		('tripalmitin', 11147, 'Structure E with three long chains',
			'Three long saturated chains attach to glycerol through three ester linkages.', 760, 374),
		('linoleic-acid', 5280450, 'Structure F with two cis double bonds',
			'The eighteen-carbon chain has two cis carbon-carbon double bonds '
			'and a terminal carboxyl group.', 505, 317),
		('propanoic-acid', 1032, 'Structure G with three carbons',
			'Two carbon-carbon single bonds lead to a terminal carboxyl group.', 280, 184),
	):
		svg = tripalmitin() if key == 'tripalmitin' else ferrum.molecule(key, skeletal=True, standard=STANDARD)
		save(key.replace('-', '_'), title, w, h, [
			f'<desc>{description}</desc>',
			f'<metadata>BIOL 301 course artwork. {key}, PubChem CID {cid}. '
			'Ferrum 26.12.0. Earlier version rendered with RDKit.</metadata>',
			ferrum.panel(svg, 6, 6, w - 12, h - 12),
		])
	acid = ferrum.molecule('propanoic-acid', expanded=True, standard=STANDARD)
	save('short-saturated-fatty-acid', 'Short, saturated fatty acid', 560, 310, [
		'<desc>Propanoic acid has three carbons and a terminal carboxyl group. '
		'The only double bond joins carbon to oxygen.</desc>',
		'<metadata>BIOL 301 course artwork. Propanoic acid, PubChem CID 1032. '
		'Ferrum 26.12.0.</metadata>',
		text(280, 32, 'Short, saturated fatty acid', 30),
		ferrum.panel(acid, 15, 48, 530, 197),
		text(280, 287, 'Both carbon-carbon bonds are single.', 26),
	])


def main() -> None:
	"""Render the independent quiz choices and the shared quiz card."""
	quiz_molecules()
	archived_lipid_structures()
	save('propanoic-acid-ferrum', 'Structure G', 360, 210, [
		'<desc>A three-carbon zigzag chain ends in a COOH group.</desc>',
		ferrum.panel(ferrum.molecule('propanoic-acid', skeletal=True), 65, 31, 230, 148),
	])
	ester_transfer()
	haworth_card()


if __name__ == '__main__':
	main()
