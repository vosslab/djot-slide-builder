"""Rebuild Ferrum structures in BIOL 301 photosynthesis and signaling figures."""

import pathlib

import lxml.etree as etree
import PIL.Image

from biol301.chemistry import ferrum


COURSE = pathlib.Path(__file__).resolve().parents[2]
PIGMENTS = COURSE / 'LECT13/djot/assets/lect13c-photo2-light'
ELECTRON_FLOW = COURSE / 'LECT14/djot/assets/lect14b-photo4-electron_flow'
CALVIN = COURSE / 'LECT14/djot/assets/lect14d-photo6-dark_reactions'
SIGNALING = COURSE / 'LECT15/djot/assets/lect15d-cell_comm_3-transduction'
SVG = '{http://www.w3.org/2000/svg}'


def atom_positions(key: str, *, expanded: bool = False) -> list[tuple[float, float]]:
	"""Read layout positions in Ferrum's verified SMILES atom order."""
	root = etree.fromstring(ferrum.molecule_cdml(key, expanded=expanded).encode())
	points = root.findall(f'.//{ferrum.CDML}point')
	return [(float(point.attrib['x']), float(point.attrib['y'])) for point in points]


def highlighted(
	key: str, indices: tuple[int, ...], fill: str, *, expanded: bool = False, numbers: bool = False,
) -> str:
	"""Place teaching callouts behind the original atom glyphs."""
	positions = atom_positions(key, expanded=expanded)
	root = etree.fromstring(ferrum.molecule(key, expanded=expanded).encode())
	markers = etree.Element(f'{SVG}g')
	root.insert(0, markers)
	for number, index in enumerate(indices, 1):
		x, y = positions[index]
		etree.SubElement(markers, f'{SVG}circle', cx=str(x), cy=str(y), r='8', fill=fill)
		if numbers:
			dx = 14 if number == 1 else -3
			label = etree.SubElement(
				markers, f'{SVG}text', x=str(x + dx), y=str(y + 17),
				**{'text-anchor': 'middle', 'font-size': '10', 'font-weight': '700', 'fill': '#003366'},
			)
			label.text = f'C{number}'
	return etree.tostring(root, encoding='unicode')


def replace_group(tree: etree._ElementTree, group_id: str, markup: str) -> None:
	group = tree.xpath('//*[@id=$group_id]', group_id=group_id)[0]
	group[:] = list(etree.fromstring(f'<g xmlns="{SVG[1:-1]}">{markup}</g>'.encode()))


def figure(width: int, height: int, title: str, content: str) -> str:
	markup = (
		f'<svg xmlns="{SVG[1:-1]}" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
		'role="img" aria-labelledby="title" font-family="Atkinson Hyperlegible Next, sans-serif">'
		f'<title id="title">{title}</title>{content}</svg>\n'
	)
	return markup


def pigment_spectra() -> None:
	"""Prepare the OpenStax evidence and Ferrum structure as separate slide objects."""
	source = PIGMENTS / 'openstax-8-14-absorption-spectra.jpg'
	credit = (
		'OpenStax Biology 2e, Fig. 8.14, Rao, Ryan, Tag, Fletcher and Hawkins, Texas A&M. '
		'Cropped from the original figure. CC BY-NC-SA 4.0. Access for free at openstax.org.'
	)
	with PIL.Image.open(source) as original:
		for name, box in (
			('openstax-8-14-chlorophyll-ab.jpg', (8, 104, 568, 553)),
			('openstax-8-14-spectra-panel.jpg', (584, 12, 1170, 859)),
		):
			original.crop(box).save(PIGMENTS / name, quality=95, subsampling=0, comment=credit.encode())

	structure = ferrum.molecule('beta-carotene', skeletal=True)
	content = (
		'<metadata>Drawn with Ferrum from PubChem CID 5280489.</metadata>'
		'<circle cx="24" cy="24" r="21" fill="black"/>'
		'<text x="24" y="35" text-anchor="middle" font-size="31" font-weight="700" fill="white">C</text>'
		'<text x="58" y="35" font-size="34" font-weight="700">&#946;-Carotene</text>'
		+ ferrum.panel(structure, 0, 52, 700, 120)
	)
	title = 'Panel C. All-trans-beta-carotene, PubChem CID 5280489'
	(PIGMENTS / 'beta-carotene.drawn.svg').write_text(
		figure(700, 172, title, content), encoding='ascii', errors='xmlcharrefreplace',
	)


def nucleotides() -> None:
	camp = ferrum.panel(ferrum.molecule('cyclic-amp'), 25, 14, 1050, 484)
	camp += '<text x="550" y="548" text-anchor="middle" font-size="38">3&#8242;,5&#8242;-cyclic phosphate</text>'
	camp_title = 'Adenosine 3-prime,5-prime-cyclic monophosphate, PubChem CID 6076'
	(SIGNALING / 'camp-structure.drawn.svg').write_text(
		figure(1100, 570, camp_title, camp), encoding='ascii', errors='xmlcharrefreplace',
	)

	fragment = highlighted('adenosine-2-5-bisphosphate', (22,), '#FFECC4')
	fragment = ferrum.panel(fragment, 16, 12, 868, 481)
	fragment += '<text x="450" y="539" text-anchor="middle" font-size="35">2&#8242;-phosphate highlighted</text>'
	nadp_title = 'Adenosine 2-prime,5-prime-bisphosphate fragment, PubChem CID 440141'
	(ELECTRON_FLOW / 'nadp-adenosine-fragment.drawn.svg').write_text(
		figure(900, 560, nadp_title, fragment), encoding='ascii', errors='xmlcharrefreplace',
	)


def reduction() -> None:
	path = CALVIN / 'calvin-reduction-carbon-bonds.drawn.svg'
	tree = etree.parse(str(path))
	for key, group_id, y in (
		('3-phosphoglycerate', 'pga-structure', 49),
		('g3p-aldehyde-h', 'g3p-structure', 243),
	):
		structure = highlighted(key, (2, 1, 0), '#CCE6FF', expanded=True, numbers=True)
		replace_group(tree, group_id, ferrum.panel(structure, 420, y, 690, 166))
	tree.write(str(path), encoding='ascii')


def routes() -> None:
	path = CALVIN / 'photosynthesis-atom-routes.drawn.svg'
	tree = etree.parse(str(path))
	water = highlighted('water', (1,), '#CEEBFD')
	oxygen = highlighted('oxygen', (0, 1), '#CEEBFD')
	carbon_dioxide = highlighted('carbon-dioxide', (0,), '#E6FFCC', expanded=True)
	replace_group(tree, 'water-structures', ''.join(
		ferrum.panel(water, x, 82, 108, 61) for x in (35, 150)
	))
	replace_group(tree, 'oxygen-structure', ferrum.panel(oxygen, 1134, 98, 155, 48))
	replace_group(tree, 'carbon-dioxide-structures', ''.join(
		ferrum.panel(carbon_dioxide, 73, y, 146, 32) for y in (364, 403, 442)
	))
	tree.write(str(path), encoding='ascii')


def main() -> None:
	reduction()
	routes()
	nucleotides()
	pigment_spectra()


if __name__ == '__main__':
	main()
