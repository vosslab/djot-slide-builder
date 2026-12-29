"""Rebuild Ferrum structures in BIOL 301 photosynthesis figures."""

import pathlib
import statistics
import subprocess
from xml.sax import saxutils

import lxml.etree as etree
import PIL.Image

from biol301.chemistry import ferrum


COURSE = pathlib.Path(__file__).resolve().parents[2]
PIGMENTS = COURSE / 'LECT13/djot/assets/lect13c-photo2-light'
ELECTRON_FLOW = COURSE / 'LECT14/djot/assets/lect14b-photo4-electron_flow'
CALVIN = COURSE / 'LECT14/djot/assets/lect14d-photo6-dark_reactions'
SVG = '{http://www.w3.org/2000/svg}'
FONT = 'Atkinson Hyperlegible Next, sans-serif'
INK = '#17374b'
TEAL = '#175a54'
GOLD = '#875908'


def atom_positions(key: str, *, expanded: bool = False) -> list[tuple[float, float]]:
	"""Read layout positions in Ferrum's verified SMILES atom order."""
	root = etree.fromstring(ferrum.molecule_cdml(key, expanded=expanded).encode())
	points = root.findall(f'.//{ferrum.CDML}point')
	return [(float(point.attrib['x']), float(point.attrib['y'])) for point in points]


def highlighted(
	key: str, indices: tuple[int, ...], fill: str, *, expanded: bool = False, numbers: bool = False,
) -> str:
	"""Use native highlights. Add carbon numbers only for the Calvin cycle comparison."""
	marks = tuple((i, fill) for i in indices)
	svg = ferrum.molecule(key, expanded=expanded, atoms=marks)
	if not numbers:
		return svg
	positions = atom_positions(key, expanded=expanded)
	root = etree.fromstring(svg.encode())
	for number, index in enumerate(indices, 1):
		x, y = positions[index]
		dx = 14 if number == 1 else -3
		label = etree.SubElement(
			root, f'{SVG}text', x=str(x + dx), y=str(y + 17),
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
		plot = original.crop((584, 12, 1170, 859))
		plot.save(PIGMENTS / 'openstax-8-14-spectra-panel.jpg', quality=95, subsampling=0, comment=credit.encode())

	structure = ferrum.molecule('beta-carotene', skeletal=True, standard={'line_width': '2.4'})
	content = (
		'<desc>A long conjugated carbon chain connects two ring structures.</desc>'
		'<metadata>Drawn with Ferrum from PubChem CID 5280489.</metadata>'
		'<circle cx="24" cy="24" r="21" fill="black"/>'
		'<text x="24" y="35" text-anchor="middle" font-size="31" font-weight="700" fill="white">C</text>'
		'<text x="58" y="35" font-size="34" font-weight="700">&#946;-Carotene</text>'
		+ ferrum.panel(structure, 8, 52, 684, 120)
	)
	title = 'Panel C. All-trans-beta-carotene, PubChem CID 5280489'
	(PIGMENTS / 'beta-carotene.drawn.svg').write_text(
		figure(700, 172, title, content), encoding='ascii', errors='xmlcharrefreplace',
	)


def nucleotides() -> None:
	"""Rebuild both nucleotide figures for callers of the original recipe."""
	from biol301.LECT15.chemistry import signaling

	signaling.cyclic_amp()
	nadp_fragment()


def nadp_fragment() -> None:
	fragment = highlighted('adenosine-2-5-bisphosphate', (22,), '#FFECC4')
	description = (
		'<desc>Adenine and ribose are linked to phosphate groups, with the 2&#8242; phosphate highlighted.</desc>'
	)
	fragment = description + ferrum.panel(fragment, 16, 12, 868, 481)
	fragment += '<text x="450" y="539" text-anchor="middle" font-size="35">2&#8242;-phosphate highlighted</text>'
	nadp_title = 'Adenosine 2-prime,5-prime-bisphosphate fragment, PubChem CID 440141'
	(ELECTRON_FLOW / 'nadp-adenosine-fragment.drawn.svg').write_text(
		figure(900, 560, nadp_title, fragment), encoding='ascii', errors='xmlcharrefreplace',
	)


def label(
	x: int, y: int, text: str, size: int, color: str = INK, weight: int = 400, anchor: str = 'middle',
) -> str:
	return (
		f'<text font-weight="{weight}" x="{x}" y="{y}" font-size="{size}" fill="{color}" '
		f'text-anchor="{anchor}" font-family="{FONT}">{saxutils.escape(text)}</text>'
	)


def save_comparison(
	path: pathlib.Path, size: tuple[int, int], title: str, description: str, metadata: str, content: str,
) -> None:
	width, height = size
	markup = (
		f'<svg xmlns="{SVG[1:-1]}" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
		f'role="img" aria-labelledby="title description" font-family="{FONT}">\n'
		f'  <title id="title">{saxutils.escape(title)}</title>\n'
		f'  <desc id="description">{saxutils.escape(description)}</desc>\n'
		f'  {metadata}\n  \n  {content}\n</svg>\n'
	)
	path.write_bytes(etree.tostring(etree.fromstring(markup.encode()), encoding='ascii', pretty_print=True))


def gold_callout(x: int, y: int, w: int, h: int, radius: int, text: str, size: int, baseline: int) -> str:
	return (
		f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="#fff4d9" '
		'stroke="none" stroke-width="2"/>'
		+ label(x + w // 2, baseline, text, size, GOLD, 700)
	)


def divider(d: str) -> str:
	return (
		f'<path d="{d}" fill="none" stroke="#b9c7c9" stroke-width="2" '
		'stroke-linecap="round" stroke-linejoin="round"/>'
	)


def reduction() -> None:
	parts = []
	for x, stage, short, name, key, caption, partner in (
		(0, 'Before reduction', '6 \u00d7 3-PGA', '3-phosphoglycerate',
			'3-phosphoglycerate', 'C1 carboxylate', 4),
		(669, 'After reduction', '6 \u00d7 G3P', 'Glyceraldehyde 3-phosphate',
			'g3p-aldehyde-h', 'C1 aldehyde', 3),
	):
		native = ferrum.molecule(
			key, expanded=True, standard={'font_size': '14', 'line_width': '1.6'},
			atoms=((0, '#ddf1fb'), (1, '#ddf1fb'), (2, '#ffd887')),
			bonds=((2, partner, '#ffd887'),),
		)
		structure = etree.fromstring(native.encode())
		positions = atom_positions(key, expanded=True)
		for number, index in enumerate((2, 1, 0), 1):
			px, py = positions[index]
			# Give the C2 labels clearance from the hydroxyl groups.
			annotation = etree.SubElement(
				structure, SVG + 'text', x=str(px + (12 if number == 1 else -2)),
				y=str(py + (27 if number == 2 else 19)),
				fill=INK, attrib={
					'font-family': FONT, 'font-size': '11', 'font-weight': '700', 'text-anchor': 'middle',
				},
			)
			annotation.text = f'C{number}'
		parts.extend([
			label(x + 331, 42, stage, 27, TEAL, 700),
			label(x + 331, 100, short, 47, INK, 700),
			label(x + 331, 140, name, 26),
			ferrum.panel(etree.tostring(structure, encoding='unicode'), x + 34, 158, 594, 253),
			gold_callout(x + 176, 426, 310, 52, 13, caption, 30, 460),
		])
	parts.append(divider('M665 13V477'))
	version = subprocess.check_output([ferrum.CLI, '--version'], text=True).strip()
	metadata = (
		f'<metadata xmlns="{SVG[1:-1]}">Original BIOL 301 course artwork by Codex, December 24, 2026. '
		"Carbon connectivity checked against LECT11's 3-phosphoglycerate and glyceraldehyde 3-phosphate "
		'CDML references. OpenStax Biology 2e, section 8.3, supports the three-turn counts. Molecular '
		'structures generated by Ferrum using the BIOL 301 SMILES catalog.</metadata>'
		f'<metadata>{saxutils.escape(version)}. Course IsoSMILES for PubChem 25245548 and 24794350. '
		'Gold marks C1 and its changing single bond.</metadata>'
	)
	save_comparison(
		CALVIN / 'calvin-reduction-carbon-bonds.drawn.svg', (1335, 493),
		'Carbon bonds before and after Calvin cycle reduction',
		'Each structure represents six molecules. C1 has a single bond to negatively charged oxygen in '
		'3-PGA and a single bond to hydrogen in G3P. C1 retains the carbonyl bond. C2 retains the hydroxyl '
		'group and C3 retains the phosphate ester. The carbons remain in order.',
		metadata, ''.join(parts),
	)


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


def coordinated_chlorophyll(
	species: str, indices: tuple[int, ...], *, comparison: bool = False, full_figure: bool = False,
) -> str:
	"""Place Mg at the donor centroid and let Ferrum draw the four coordination dashes."""
	cdml = ferrum.CDML
	root = etree.fromstring(ferrum.molecule_cdml(f'chlorophyll-{species}').encode())
	molecule, = root.iter(cdml + 'molecule')
	atoms = list(molecule.iter(cdml + 'atom'))
	magnesium = atoms[-1]
	donors = [atom for atom in atoms if atom.get('name') == 'N']
	if magnesium.get('name') != 'Mg' or len(donors) != 4:
		raise ValueError(f'Check Mg and its four donors in chlorophyll {species}')
	point = magnesium.find(cdml + 'point')
	for axis in ('x', 'y'):
		point.set(axis, str(statistics.mean(float(donor.find(cdml + 'point').attrib[axis]) for donor in donors)))
	for index, donor in enumerate(donors):
		etree.SubElement(
			molecule, cdml + 'bond', id=f'coordination-{index}', start=magnesium.attrib['id'],
			end=donor.attrib['id'], type='d1',
		)
	etree.SubElement(root, cdml + 'paper', type='A3', orientation='landscape')
	labeled = comparison or full_figure
	font_size, line_width = ('21', '2.8') if labeled else ('15', '1.6')
	if labeled:
		# Let Ferrum label the C7 substituent and clip its bonds around the explicit C, H and O glyphs.
		for i, atom in enumerate(atoms):
			if i in indices:
				atom.set('hydrogens', 'on')
				size = '24' if atom.get('name') == 'O' else '27'
				etree.SubElement(atom, cdml + 'font', size=size, color='#774800')
			elif atom.get('name') == 'Mg':
				etree.SubElement(atom, cdml + 'font', size='36')
			elif full_figure and atom.get('name') == 'O':
				etree.SubElement(atom, cdml + 'font', size='34')
			elif full_figure and atom.get('name') == 'N':
				# The upper N-minus sits beside a ring bond that limits its label size.
				etree.SubElement(atom, cdml + 'font', size='21' if i == 25 else '32', color='#164777')
			elif atom.get('name') == 'C':
				atom.set('show', 'no')
	root.insert(0, etree.Element(cdml + 'standard', font_size=font_size, line_width=line_width, double_space='5'))
	return ferrum.render(
		etree.tostring(root, encoding='unicode'), skeletal=not labeled, atoms=tuple((i, '#ffd887') for i in indices),
	)


def chlorophyll(output: pathlib.Path | None = None) -> None:
	if output is not None:
		output.mkdir(parents=True, exist_ok=True)
		a = coordinated_chlorophyll('a', (63,))
		b = coordinated_chlorophyll('b', (63, 64))
		(output / 'chlorophyll_a.svg').write_text(a, encoding='utf-8')
		(output / 'chlorophyll_b.svg').write_text(b, encoding='utf-8')
	version = subprocess.check_output([ferrum.CLI, '--version'], text=True).strip()
	metadata = (
		f'<metadata>{saxutils.escape(version)} with verified course IsoSMILES. Magnesium placed at the centroid '
		'of its four coordinated nitrogen donors. Atom and dash geometry produced by Ferrum. '
		'Source PubChem CIDs 12085802 and 11593175.</metadata>'
	)
	a = coordinated_chlorophyll('a', (63,), full_figure=True)
	full = ferrum.panel(a, 10, 52, 840, 391)
	full += label(20, 37, 'Chlorophyll a', 31, TEAL, 700, 'start')
	full += label(198, 480, 'Hydrophobic phytol tail', 25, TEAL, 700)
	full += label(660, 480, 'Mg-binding chlorin ring', 25, TEAL, 700)
	save_comparison(
		PIGMENTS / 'chlorophyll-a.drawn.svg', (860, 498), 'Chlorophyll a',
		'Skeletal view of the full chlorophyll a structure. A long hydrophobic phytol tail extends from the '
		'magnesium-binding ring. The C7 methyl substituent is highlighted.', metadata, full,
	)

	parts = []
	for x, letter, species, indices, group, zoom_x, zoom_y in (
		(0, 'A', 'a', (63,), 'Methyl  CH\u2083', 501, 36),
		(453, 'B', 'b', (63, 64), 'Formyl  CHO', 496, 39),
	):
		parts.append(label(x + 222, 38, f'{letter}  Chlorophyll {species}', 41, TEAL, 700))
		native = coordinated_chlorophyll(species, indices, comparison=True)
		ring = etree.fromstring(native.encode())
		# Both views use the same Ferrum strokes. Only the overview needs the gold atom highlights.
		scene, = ring.findall(SVG + 'g')
		scene.set('id', f'structure-{species}')
		# Clip in figure coordinates to keep the phytol continuation and hashed methyl wedge.
		ring.set('viewBox', '175 -56 400 392')
		left, top, width, height = x + 20, 40, 374, 366.52
		overview = ferrum.panel(etree.tostring(ring, encoding='unicode'), left, top, width, height)
		parts.append(
			f'<defs><clipPath id="overview-{species}" clipPathUnits="userSpaceOnUse">'
			f'<rect x="{left}" y="{top}" width="{width}" height="{height}"/>'
			f'</clipPath></defs><g clip-path="url(#overview-{species})">{overview}</g>'
		)
		parts.append(label(x + 19, 297, '\u2026', 17, INK, 700, 'end'))
		cx = x + 351
		circle = f'cx="{cx}" cy="363" r="87"'
		parts.append(
			f'<clipPath id="lens-{species}"><circle {circle}/></clipPath>'
			f'<circle {circle} fill="#fff4d9"/>'
			f'<g clip-path="url(#lens-{species})"><use xmlns:xlink="http://www.w3.org/1999/xlink" '
			f'xlink:href="#structure-{species}" transform="translate({cx} 363) scale(1.82) '
			f'translate({-zoom_x} {-zoom_y})"/></g>'
			f'<circle {circle} fill="none" stroke="#a97520" stroke-width="3"/>'
		)
		parts.append(gold_callout(x + 28, 454, 389, 53, 12, group, 41, 489))
	parts.append(divider('M448 12V494'))
	parts.append(label(450, 534, 'C7 groups enlarged \u00b7 phytol tails cropped', 31))
	save_comparison(
		PIGMENTS / 'chlorophyll-ab.drawn.svg', (900, 545), 'Chlorophyll a and chlorophyll b',
		'Gold marks the C7 substituent on each magnesium-binding ring. The circles enlarge the same bonds '
		'and atoms. Chlorophyll a has a methyl group (CH3). Chlorophyll b has a formyl group (CHO), '
		'with a double bond to oxygen. Ellipses mark the cropped phytol tails.', metadata, ''.join(parts),
	)


def phosphoinositides(output: pathlib.Path) -> None:
	"""Rebuild the updated Lecture 15 figure for callers of the original recipe."""
	from biol301.LECT15.chemistry import signaling

	signaling.phosphoinositides(output)


def main() -> None:
	chlorophyll()
	reduction()
	routes()
	nadp_fragment()
	pigment_spectra()


if __name__ == '__main__':
	main()
