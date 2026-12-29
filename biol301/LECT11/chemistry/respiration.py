"""Rebuild glycolysis pathways, matching structures and cofactor figures."""

import functools
from pathlib import Path
from xml.sax.saxutils import escape

from lxml import etree
import yaml
from rdkit import Chem

from biol301.chemistry.ferrum import CDML, molecule, molecule_cdml, panel, render, smiles_cdml
from biol301.LECT04.chemistry import sugars

COURSE = Path(__file__).resolve().parents[2]
GLYCOLYSIS = COURSE / 'LECT11/djot/assets/lect11c-glycolysis'
MATCHING = COURSE / 'LECT12/djot/assets/lect12b-respiration/original'
FERRUM = 'Ferrum Chemical Forge 26.12.0'
FONT = 'Atkinson Hyperlegible Next, sans-serif'
INK, TEAL = '#18324b', '#00775f'
SVG = '{http://www.w3.org/2000/svg}'
EMPHASIS = {'line_width': '2.1', 'font_size': '18', 'bond_width': '7.5'}
PATHWAY_CREDIT = (
	'Glycolysis pathway reference: OpenStax Biology 2e, \u00a77.2, figures 7.8 and 7.9, CC BY-NC-SA 4.0. '
	f'Original BIOL 301 Ferrum drawing. {FERRUM}'
)
STRUCTURES = {
	'A': '2-phosphoglycerate', 'B': 'glucose-6-phosphate', 'C': 'phosphoenolpyruvate',
	'D': 'alpha_d_glucopyranose', 'E': 'glyceraldehyde-3-phosphate', 'F': 'pyruvate',
	'G': '1-3-bisphosphoglycerate', 'H': '3-phosphoglycerate', 'J': 'fructose-6-phosphate',
	'K': 'fructose-1-6-bisphosphate', 'L': 'dihydroxyacetone-phosphate',
}
STRUCTURE_DESCRIPTIONS = {
	'1-3-bisphosphoglycerate': 'Acyl phosphate at C1, a chiral hydroxyl at C2, and phosphate ester at C3.',
	'2-phosphoglycerate': 'A carboxylate at C1, phosphate ester at chiral C2, and a terminal hydroxymethyl group.',
	'3-phosphoglycerate': 'Carboxylate at C1, chiral hydroxyl at C2, and phosphate ester at C3.',
	'dihydroxyacetone-phosphate': 'A central ketone, a terminal hydroxyl, and a terminal phosphate ester.',
	'fructose-1-6-bisphosphate': 'Alpha-D-fructofuranose has a five-membered ring and phosphate esters at C1 and C6.',
	'fructose-6-phosphate': 'Alpha-D-fructofuranose has a five-membered ring and one phosphate ester at C6.',
	'glucose-6-phosphate': 'Alpha-D-glucopyranose has a six-membered ring and one phosphate ester at C6.',
	'glyceraldehyde-3-phosphate': 'A three-carbon aldehyde with a chiral hydroxyl at C2 and a phosphate ester at C3.',
	'nicotine': 'A pyridine ring attached to an N-methylpyrrolidine ring with the marked stereocenter.',
	'phosphoenolpyruvate': 'A carboxylate and an enol phosphate on adjacent carbons of a three-carbon molecule.',
	'pyruvate': 'A three-carbon carboxylate with a ketone at C2.',
}


def figure(
	width: int, height: int, title: str, description: str, content: str, *, credit: str = '',
) -> str:
	metadata = f'<metadata>{escape(credit)}</metadata>\n' if credit else ''
	fill = '' if credit else ' fill="#263238"'
	return (
		f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
		f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc" '
		f'font-family="{FONT}"{fill}>\n'
		f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>\n'
		f'{metadata}{content}\n</svg>\n'
	)


def label(x: int, y: int, value: str, size: int, color: str = '#263238') -> str:
	return (f'<text x="{x}" y="{y}" text-anchor="middle" font-weight="600" '
		f'font-size="{size}" fill="{color}">{escape(value)}</text>')


def diagram_label(
	x: float, y: float, value: str, size: int, color: str = INK, *,
	weight: int = 600, anchor: str = 'middle',
) -> str:
	return (
		f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" '
		f'text-anchor="{anchor}">{escape(value)}</text>'
	)


@functools.cache
def catalog() -> dict:
	return yaml.safe_load(Path(__file__).with_suffix('.yaml').read_text())


def structure_artwork(key: str, mol: str) -> str:
	"""Add the catalog identity and retain the Ferrum ink for the standalone slide."""
	if key == sugars.ALPHA:
		title = 'Alpha-D-glucopyranose, Haworth projection'
		desc = ('In the six-membered ring, the ring oxygen is back right. The C5 hydroxymethyl group '
			'points up and the C1 hydroxyl points down.')
		cid = '79025'
	else:
		record = catalog()[key]
		title = record['name']
		title = title[0].upper() + title[1:]
		desc = STRUCTURE_DESCRIPTIONS[key]
		cid = record['source'].rsplit('/', 1)[1]
	if key in ('glucose-6-phosphate', 'fructose-1-6-bisphosphate'):
		# Group bonded hydroxyls as OH so their stereo wedges and the phosphate
		# branches can occupy the full height of the matching panel.
		cdml = etree.fromstring(smiles_cdml(record['smiles'].replace('O[H]', 'O')).encode())
		cdml.insert(0, etree.Element(CDML + 'standard', line_width='2.8', font_size='27', bond_width='10'))
		mol = render(etree.tostring(cdml, encoding='unicode'), skeletal=True)
	if key in ('1-3-bisphosphoglycerate', '2-phosphoglycerate'):
		emphasized = molecule(key, standard=EMPHASIS)
		_, _, width, height = map(float, etree.fromstring(emphasized.encode()).attrib['viewBox'].split())
		height = round(600 * height / width)
		credit = f'{FERRUM}. Verified PubChem CID {cid}. Matching figure labels remain implicit on-slide.'
		return figure(600, height, title, desc, panel(emphasized, 6, 6, 588, height - 12), credit=credit)

	root = etree.fromstring(mol.encode())
	root.attrib.update({'role': 'img', 'aria-labelledby': 'title desc', 'font-family': FONT})
	for index, (tag, text) in enumerate((
		('title', title), ('desc', desc), ('metadata', f'{FERRUM}; PubChem CID {cid}.'),
	)):
		node = etree.Element(SVG + tag)
		if tag != 'metadata':
			node.set('id', tag)
		node.text = text
		root.insert(index, node)
	return etree.tostring(root, encoding='unicode') + '\n'


def matching() -> None:
	for letter, key in STRUCTURES.items():
		if key == sugars.ALPHA:
			mol = sugars.project(key)
			cdml = sugars.haworth_cdml(key)
		else:
			mol = molecule(key)
			cdml = molecule_cdml(key)
		basename = 'glucose' if letter == 'D' else key
		artwork = structure_artwork(key, mol)
		(GLYCOLYSIS / f'mol11-{basename}.drawn.svg').write_text(artwork, encoding='utf-8')
		(GLYCOLYSIS / f'mol11-{basename}.cdml').write_text(cdml)
		badge = (
			'<rect width="540" height="265" rx="20" fill="#f5faf9"/>'
			'<circle cx="35" cy="36" r="22" fill="#176b69"/>'
			+ label(35, 44, letter, 24, '#ffffff')
		)
		card = figure(540, 265, f'Glycolysis structure {letter}',
			'Lettered structure for the glycolysis matching activity.',
			badge + panel(mol, 61, 8, 470, 249))
		(MATCHING / f'glycolysis-{letter.lower()}.svg').write_text(card, encoding='ascii', errors='xmlcharrefreplace')


def nad_redox() -> None:
	content = [diagram_label(305, 46, 'NAD\u207a', 40), diagram_label(915, 46, 'NADH', 40)]
	for x, key in ((5, 'nad-oxidized'), (615, 'nad-reduced')):
		graph = structure_graph(key)
		ring = next(r for r in graph.GetRingInfo().AtomRings() if len(r) == 6
			and sum(graph.GetAtomWithIdx(i).GetSymbol() == 'N' for i in r) == 1)
		drawing = molecule(key, skeletal=True, atoms=tuple((i, '#9be1cb') for i in ring), standard=EMPHASIS)
		content.append(panel(drawing, x, 67, 600, 391))
	content.extend([
		diagram_label(610, 483, 'NAD\u207a + 2 e\u207b + H\u207a \u2192 NADH', 36, TEAL),
		diagram_label(610, 520, 'The highlighted nicotinamide ring accepts a hydride at C4.', 25, weight=500),
	])
	description = (
		'Both complete dinucleotide structures retain the same phosphate charges and ribose configurations. '
		'The highlighted C4-bearing nicotinamide ring accepts a hydride and its nitrogen becomes neutral.'
	)
	credit = f'{FERRUM}. PubChem CID 15938971 and 21604869. See OpenStax Biology 2e, \u00a77.1, Figure 7.3.'
	artwork = figure(1220, 540, 'Full oxidized and reduced NAD structures', description, ''.join(content),
		credit=credit)
	(GLYCOLYSIS / 'nad-full-redox.drawn.svg').write_text(artwork, encoding='utf-8')


def structure_graph(key: str) -> Chem.Mol:
	record = catalog()[key]
	graph = Chem.MolFromSmiles(record['smiles'].replace('[H]', '[1H]'))
	if graph is None:
		raise ValueError(f'Invalid SMILES for {key}')
	return graph


@functools.cache
def reactive_end(key: str, *, large_labels: bool = False) -> str:
	"""Magnify the cofactor end of the intact Ferrum drawing."""
	# C4 on nicotinamide, or N1 and N5 on the flavin ring system.
	sites = {
		'nad-oxidized': (1,), 'nad-reduced': (1,),
		'fad-oxidized': (45, 53), 'fad-reduced': (54, 46),
	}[key]
	direction = (0, sites[0]) if key.startswith('fad') else None
	cdml = etree.fromstring(molecule_cdml(key, direction=direction).encode())
	atoms = cdml.xpath('//*[local-name()="atom"]')
	graph = structure_graph(key)
	for bond in graph.GetBonds():
		endpoints = {bond.GetBeginAtom().GetSymbol(), bond.GetEndAtom().GetSymbol()}
		if bond.IsInRing() or endpoints != {'N', 'C'}:
			continue
		cut = Chem.RWMol(graph)
		cut.RemoveBond(bond.GetBeginAtomIdx(), bond.GetEndAtomIdx())
		for component in Chem.GetMolFrags(cut):
			elements = [graph.GetAtomWithIdx(index).GetSymbol() for index in component]
			carbon_count = 6 if key.startswith('nad') else 12
			if elements.count('C') != carbon_count or 'P' in elements or 'O' not in elements:
				continue
			points = [atoms[i].find('{urn:ferrum:cdml}point') for i in component]
			xs = [float(p.get('x')) for p in points]
			ys = [float(p.get('y')) for p in points]
			svg_text = molecule(key, direction=direction, atoms=tuple((i, '#86e0ca') for i in sites),
				standard={'line_width': '2' if large_labels else '1.7', 'font_size': '21' if large_labels else '17',
						'bond_width': '7'})
			root = etree.fromstring(svg_text.encode())
			margin = 24
			box = [min(xs) - margin, min(ys) - margin, max(xs) - min(xs) + 2 * margin,
				max(ys) - min(ys) + 2 * margin]
			# The enlarged, left-facing carboxamide includes the full H2N glyph.
			wide_amide = large_labels and key.startswith('nad')
			if wide_amide:
				box[0] -= 18
				box[2] += 18
			root.set('viewBox', ' '.join(str(value) for value in box))
			root.set('overflow', 'hidden')
			# Crop along the outside of the ring so portions of the ribityl chain
			# sharing the same rectangular field do not enter the magnification.
			svg = '{http://www.w3.org/2000/svg}'
			layers = list(root)
			defs = etree.SubElement(root, svg + 'defs')
			mask = etree.SubElement(defs, svg + 'mask', id=f'{key}-crop',
				maskUnits='userSpaceOnUse', x=str(box[0]), y=str(box[1]),
				width=str(box[2]), height=str(box[3]))
			for index, x, y in zip(component, xs, ys, strict=True):
				atom = graph.GetAtomWithIdx(index)
				radius = '42' if wide_amide and atom.GetSymbol() == 'N' and atom.GetDegree() == 1 else '24'
				etree.SubElement(mask, svg + 'circle', cx=str(x), cy=str(y), r=radius, fill='white')
			group = etree.SubElement(root, svg + 'g', mask=f'url(#{key}-crop)')
			group.extend(layers)
			return etree.tostring(root, encoding='unicode')
	raise ValueError(f'Cannot locate redox-active end in {key}')


def stacked_rings(family: str, names: tuple[str, str], conclusion: str, chain: str) -> str:
	"""Place oxidized and reduced ends in the two aligned rows of the comparison slide."""
	content = []
	for y, state, name in zip((0, 250), ('oxidized', 'reduced'), names, strict=True):
		view = reactive_end(f'{family}-{state}', large_labels=True)
		content.append(diagram_label(190, y + 26, f'{name}  \xb7  {state}', 25))
		content.append(placed_crop(view, 4, y + 34, 372, 213))
		content.append(site_labels(view, 4, y + 34, 372, 213, family))
	content.extend((diagram_label(190, 527, conclusion, 22, TEAL),
		diagram_label(190, 555, f'Open bond leads to {chain}.', 18, weight=500)))
	return ''.join(content)


def fad_ring_detail() -> None:
	content = stacked_rings('fad', ('FAD', 'FADH\u2082'), 'N1 and N5 each gain one H.', 'the ribityl chain')
	credit = f'{FERRUM}. PubChem CID 15938970 and 46931118. Flavin ends of the full cofactors.'
	art = figure(380, 565, 'FAD and FADH\u2082', 'N1 and N5 each gain one hydrogen. '
		'The open bond leads to the ribityl chain.', content, credit=credit)
	(GLYCOLYSIS / 'fad-ring-detail.drawn.svg').write_text(art, encoding='ascii', errors='xmlcharrefreplace')


def nad_ring_detail() -> None:
	content = stacked_rings('nad', ('NAD\u207a', 'NADH'), 'C4 accepts a hydride (H\u207b).', 'ribose')
	credit = f'{FERRUM}. PubChem CID 15938971 and 21604869. Nicotinamide ends of the full cofactors.'
	art = figure(380, 565, 'NAD\u207a and NADH', 'The marked C4 carries one H in NAD\u207a and two in NADH. '
		'The open bond at the ring nitrogen leads to ribose.', content, credit=credit)
	(GLYCOLYSIS / 'nad-ring-detail.drawn.svg').write_text(art, encoding='utf-8')


def placed_crop(svg: str, x: int, y: int, width: int, height: int) -> str:
	root = etree.fromstring(svg.encode())
	root.attrib.update({key: str(value) for key, value in {
		'x': x, 'y': y, 'width': width, 'height': height,
	}.items()})
	return etree.tostring(root, encoding='unicode')


def site_labels(svg: str, x: int, y: int, width: int, height: int, family: str) -> str:
	"""Map the native highlight centers into the panel's uniform fit."""
	root = etree.fromstring(svg.encode())
	left, top, w, h = map(float, root.attrib['viewBox'].split())
	scale = min(width / w, height / h)
	offset_x = x + (width - w * scale) / 2
	offset_y = y + (height - h * scale) / 2
	points = sorted(
		(offset_x + (float(node.attrib['cx']) - left) * scale,
			offset_y + (float(node.attrib['cy']) - top) * scale)
		for node in root.iter(SVG + 'ellipse') if node.get('fill') == '#86e0ca'
	)
	labels = (('N5', -53, -33), ('N1', 51, 24)) if family == 'fad' else (('C4', 65, 29),)
	content = []
	for (px, py), (name, dx, dy) in zip(points, labels, strict=True):
		side = 1 if dx > 0 else -1
		direction = 1 if dy > 0 else -1
		leader = f'M{px+dx-side*17:.1f} {py+dy+direction*2:.1f}L{px+side*13:.1f} {py+direction*9:.1f}'
		content.append(f'<path d="{leader}" stroke="{TEAL}" stroke-width="1.8" fill="none" '
			'stroke-linejoin="round" stroke-linecap="round"/>')
		content.append(diagram_label(round(px + dx), round(py + dy + 6), name, 23, TEAL))
	return ''.join(content)


def annotated_cofactors(
	family: str, names: tuple[str, str], explanation: str, connection: str, source: str,
	pairs: tuple[str, ...], singles: tuple[str, str],
) -> None:
	left, right = names
	views = tuple(reactive_end(f'{family}-{state}') for state in ('oxidized', 'reduced'))
	credit = f'{FERRUM}. Verified full-cofactor IsoSMILES from PubChem CID {source}; reactive-end crop.'
	content = [diagram_label(215, 42, left, 34), diagram_label(645, 42, right, 34)]
	content.extend(placed_crop(view, x, 51, 392, 272) for view, x in zip(views, (19, 449), strict=True))
	content.extend(site_labels(view, x, 51, 392, 272, family) for view, x in zip(views, (19, 449), strict=True))
	content.extend([
		diagram_label(430, 354, explanation, 28, TEAL),
		diagram_label(430, 389, f'Each crop ends at the bond to the {connection}.', 22, weight=500),
	])
	description = f'{explanation} The cofactor extends from each ring toward the {connection}.'
	artwork = figure(860, 412, f'{left} and {right} reactive rings', description, ''.join(content),
		credit=credit)
	for name in pairs:
		(GLYCOLYSIS / f'{name}.drawn.svg').write_text(artwork, encoding='utf-8')
	for name, state, view in zip(singles, names, views, strict=True):
		content = [
			placed_crop(view, 12, 2, 474, 301),
			diagram_label(249, 336, f'{state} \u00b7 reactive ring', 27),
			diagram_label(249, 373, f'Bond to {connection} at the open end', 20, weight=500),
		]
		description = f'Ferrum drawing of the {state} redox-active ring. The open bond leads to the {connection}.'
		artwork = figure(498, 394, f'{state} reactive ring', description, ''.join(content), credit=credit)
		(GLYCOLYSIS / f'{name}.drawn.svg').write_text(artwork, encoding='utf-8')


# Atom indices follow the source SMILES. The two fragments of F1,6BP retain
# distinct colors when aldolase splits the carbon chain between C3 and C4.
# Orient each carbon chain from the first carbon to the last. DHAP uses
# the corresponding GAP numbering so the phosphate stays on the same side.
INTERMEDIATES = {
	'Glucose': ('d_glucose_open', (1, 10)), 'G6P': ('open-glucose-6-phosphate', (5, 0)),
	'F6P': ('open-fructose-6-phosphate', (6, 0)), 'F1,6BP': ('open-fructose-1-6-bisphosphate', (6, 0)),
	'DHAP': (STRUCTURES['L'], (0, 3)), 'GAP': (STRUCTURES['E'], (2, 0)), '1,3-BPG': (STRUCTURES['G'], (2, 0)),
	'3-PG': (STRUCTURES['H'], (2, 0)), '2-PG': (STRUCTURES['A'], (2, 0)),
	'PEP': (STRUCTURES['C'], (2, 0)), 'Pyruvate': (STRUCTURES['F'], (3, 0)),
}
ROUTE = tuple(INTERMEDIATES)
# Enzyme, change, coupled reactants/products, marked atoms before and after.
STEPS = (
	('Hexokinase', 'A phosphate attaches at C6', 'ATP \u2192 ADP + H\u207a', (10,), (0, 12)),
	('Phosphoglucose isomerase', 'The carbonyl moves from C1 to C2', '', (5, 6), (4, 5)),
	('Phosphofructokinase', 'A second phosphate attaches at C1', 'ATP \u2192 ADP + H\u207a', (6,), (6, 8)),
	('Aldolase', 'The bond between C3 and C4 breaks', '', (3, 4, 6), (0, 1, 3)),
	('Triose phosphate isomerase', 'DHAP becomes a second GAP', '', (1, 2), (2, 3)),
	('GAP dehydrogenase', 'Oxidation and phosphate addition at C1', 'NAD\u207a + Pi \u2192 NADH + H\u207a', (2,), (2, 5)),
	('Phosphoglycerate kinase', 'The C1 phosphate transfers to ADP', 'ADP \u2192 ATP', (2, 5), (2,)),
	('Phosphoglycerate mutase', 'The phosphate moves from C3 to C2', '', (0, 7), (1, 6)),
	('Enolase', 'Water leaves and a double bond forms', 'H\u2082O released', (1, 10), (0, 1)),
	('Pyruvate kinase', 'PEP transfers its phosphate to ADP', 'ADP + H\u207a \u2192 ATP', (1, 6), (1, 2)),
)


def intermediate(name: str, atoms: tuple[tuple[int, str], ...] = (),
	bonds: tuple[tuple[int, int, str], ...] = (), *, overview: bool = False) -> str:
	"""Keep carbon numbering consistent across the step and overview panels."""
	key, direction = INTERMEDIATES[name]
	return molecule(key, direction=direction, expanded=not overview and name in ROUTE[4:], atoms=atoms, bonds=bonds,
		standard={'line_width': '1.7', 'font_size': '16', 'bond_width': '7'})


def investment_detail(i: int) -> str:
	"""Stack full-width open chains so the changing carbons read at the archive's 600 px width."""
	enzyme, change, coupled, before, after = STEPS[i-1]
	left, right = ROUTE[i-1:i+1]
	gold = '#ffcf75'
	parts = [diagram_label(300, 25, f'{i}   {enzyme}', 24), diagram_label(300, 49, change, 18, TEAL)]
	rows = [(left, before), (right, after)]
	if i == 4:
		rows.append(('GAP', ()))
	for row, (name, marks) in enumerate(rows):
		key, direction = INTERMEDIATES[name]
		bonds = ()
		if i == 4:
			# Mark the scissile bond only. Fragment identities are explicit in the product captions.
			marks = ()
			if row == 0:
				bonds = ((2, 3, gold),)
		view = molecule(key, direction=direction, expanded=i == 4 and row > 0,
			atoms=tuple((j, gold) for j in marks), bonds=bonds,
			standard={'line_width': '2.1', 'font_size': '20', 'bond_width': '7'})
		y = 58 + (169 if i != 4 else 140)*row
		parts.append(panel(view, 118, y, 470, 141 if i != 4 else 122))
		parts.append(diagram_label(59, y+61, name, 20))
		if i == 4 and row:
			parts.append(diagram_label(59, y+87, ('C1\u2013C3', 'C4\u2013C6')[row-1], 17, TEAL))
	middle = 207 if i != 4 else 184
	parts.append(diagram_label(59, middle+10, '\u2193' if i in (1, 3) else '\u21c5', 32, TEAL))
	if i == 4:
		parts.append(diagram_label(59, 349, '+', 25, TEAL))
	if coupled:
		parts.append(diagram_label(300, middle+7, coupled, 18, TEAL))
	height = 474 if i == 4 else 375
	desc = f'{left} becomes {right}. {change}.' if i != 4 else 'F1,6BP splits at C3-C4 into DHAP and GAP.'
	return figure(600, height, enzyme, desc, ''.join(parts), credit=PATHWAY_CREDIT)


def reaction_steps() -> None:
	"""Place the intact structures on each side of the net reaction."""
	gold, teal = '#ffd580', '#86e0ca'
	for i, (enzyme, change, coupled, before, after) in enumerate(STEPS, 1):
		left, right = ROUTE[i-1:i+1]
		parts = [label(600, 46, f'{i}   {enzyme}', 38), label(600, 93, change, 31, '#00685e')]
		for x, name, indices in ((255, left, before), (945, right, after)):
			marks = tuple((j, gold) for j in indices)
			bonds = ()
			if i == 4 and name == left:
				marks += tuple((j, teal) for j in (0, 1, 2))
				bonds = ((2, 3, '#f99a90'),)
			if i == 9 and name == right:
				bonds = ((0, 1, gold),)
			svg = intermediate(name, marks, bonds)
			height = 143 if i == 4 and name == right else 342
			parts.extend([panel(svg, x-239, 124, 478, height), label(x, 165+height, name, 32)])
		parts.extend([label(600, 325, '\u2192' if i in (1, 3, 10) else '\u21cc', 83, '#00685e'),
			label(600, 573, coupled, 33)])
		if i == 4:
			gap = intermediate('GAP', atoms=tuple((j, teal) for j in (0, 1, 2)))
			parts.extend([panel(gap, 706, 331, 478, 143), label(945, 514, 'GAP', 32),
				label(600, 573, 'C1\u2013C3 form DHAP. C4\u2013C6 form GAP.', 31)])
		elif i == 5:
			parts.append(label(600, 573, 'The other GAP continues unchanged.', 31))
		if i >= 6:
			parts.append(label(600, 623, 'This reaction runs twice per glucose.', 26, '#00685e'))
		filename = 'enolase_highlights' if i == 9 else f'glycolysis-step-{i:02}'
		height = 650 if i >= 6 else 600
		svg = figure(1200, height, enzyme, change, ''.join(parts))
		(GLYCOLYSIS / f'{filename}.drawn.svg').write_text(svg, encoding='ascii', errors='xmlcharrefreplace')
		if i <= 4:
			(GLYCOLYSIS / f'openstax-stage{i:02}-focus.drawn.svg').write_text(investment_detail(i), encoding='utf-8')
			continue
		root = etree.fromstring(svg.encode())
		focus = ''.join(etree.tostring(node, encoding='unicode') for node in root[2:])
		focus = figure(1200, height, enzyme, change, f'<g fill="{INK}">{focus}</g>', credit=PATHWAY_CREDIT)
		(GLYCOLYSIS / f'openstax-stage{i:02}-focus.drawn.svg').write_text(focus, encoding='utf-8')


def phase_overviews() -> None:
	"""Show the split and the per-glucose stoichiometry beside each carbon skeleton."""
	for start, name, title, notes in (
		(0, 'first', 'Investment \xb7 2 ATP used',
			('ATP \u2192 ADP', '', 'ATP \u2192 ADP', '+ GAP', '2 GAP total')),
		(5, 'second', 'Payoff \xb7 each step runs twice',
			('NAD\u207a + P\u1d62 \u2192 NADH', 'ADP \u2192 ATP', '', 'H\u2082O released', 'ADP \u2192 ATP')),
	):
		parts = [
			'<defs><marker id="arrow" markerUnits="userSpaceOnUse" markerWidth="14" markerHeight="14" '
			'refX="12" refY="7" orient="auto"><path d="M0 1L13 7L0 13Z" fill="#425a6d"/></marker></defs>',
			diagram_label(600, 45, title, 38),
		]
		for j, substrate in enumerate(ROUTE[start:start + 6]):
			column = j if j < 3 else 5 - j
			x, y = 185 + 415 * column, 62 if j < 3 else 385
			key, direction = INTERMEDIATES[substrate]
			parts.append(panel(molecule(key, direction=direction, standard=EMPHASIS), x - 172, y, 344, 183))
			parts.append(diagram_label(x, y + 222, substrate, 34))
			if j == 5:
				break
			if j == 2:
				movement = f'M{x} {y + 235}v61'
				number = diagram_label(x - 25, y + 276, str(start + j + 1), 28, TEAL, anchor='end')
				note = diagram_label(x - 63, y + 277, notes[j], 24, anchor='end')
			else:
				step_x = x + (208 if j < 2 else -208)
				step_y = y + 123
				movement = f'M{step_x - 28} {step_y}h56' if j < 2 else f'M{step_x + 28} {step_y}h-56'
				number = diagram_label(step_x, step_y - 17, str(start + j + 1), 26, TEAL)
				note = diagram_label(step_x, y + 271, notes[j], 25)
			parts.append(f'<path d="{movement}" stroke="#425a6d" stroke-width="3" fill="none" '
				'stroke-linejoin="round" stroke-linecap="round" marker-end="url(#arrow)"/>')
			parts.extend((number, note))
		description = ('Follow the numbered reactions in order through two rows. '
			'Arrows and annotations identify the direction and stoichiometry.')
		art = figure(1200, 690, title, description, ''.join(parts), credit=PATHWAY_CREDIT)
		(GLYCOLYSIS / f'glycolysis-{name}-half.drawn.svg').write_text(art, encoding='ascii', errors='xmlcharrefreplace')


def main() -> None:
	reaction_steps()
	phase_overviews()
	matching()
	nicotine = GLYCOLYSIS / 'mol11-nicotine.drawn.svg'
	nicotine.write_text(structure_artwork('nicotine', molecule('nicotine')), encoding='utf-8')
	nad_redox()
	nad_ring_detail()
	fad_ring_detail()
	annotated_cofactors(
		'nad', ('NAD\u207a', 'NADH'), 'NAD\u207a accepts a hydride at C4.', 'ribose', '15938971 and 21604869',
		('nad-nicotinamide-pair', 'nad-ring-redox-pair-vector', 'nad-ring-redox-pair'), ('mol11-nad-plus', 'mol11-nadh'),
	)
	annotated_cofactors(
		'fad', ('FAD', 'FADH\u2082'), 'N1 and N5 each gain one hydrogen.', 'ribityl chain', '15938970 and 46931118',
		('flavin-ring-redox-pair-vector', 'flavin-ring-redox-pair'), ('mol11-fad', 'mol11-fadh2'),
	)


if __name__ == '__main__':
	main()
