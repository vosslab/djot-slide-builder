"""Rebuild glycolysis molecule matching and NAD redox figures from the course catalog."""

from pathlib import Path
from xml.sax.saxutils import escape

from lxml import etree
import yaml
from rdkit import Chem

from biol301.chemistry.ferrum import molecule, molecule_cdml, panel
from biol301.LECT04.chemistry import sugars

COURSE = Path(__file__).resolve().parents[2]
GLYCOLYSIS = COURSE / 'LECT11/djot/assets/lect11c-glycolysis'
MATCHING = COURSE / 'LECT12/djot/assets/lect12b-respiration/original'
STRUCTURES = {
	'A': '2-phosphoglycerate', 'B': 'glucose-6-phosphate', 'C': 'phosphoenolpyruvate',
	'D': 'alpha_d_glucopyranose', 'E': 'glyceraldehyde-3-phosphate', 'F': 'pyruvate',
	'G': '1-3-bisphosphoglycerate', 'H': '3-phosphoglycerate', 'J': 'fructose-6-phosphate',
	'K': 'fructose-1-6-bisphosphate', 'L': 'dihydroxyacetone-phosphate',
}


def figure(width: int, height: int, title: str, description: str, content: str) -> str:
	return (
		f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
		f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc" '
		'font-family="Atkinson Hyperlegible Next, sans-serif" fill="#263238">\n'
		f'<title id="title">{escape(title)}</title><desc id="desc">{escape(description)}</desc>\n'
		f'{content}\n</svg>\n'
	)


def label(x: int, y: int, value: str, size: int, color: str = '#263238') -> str:
	return (f'<text x="{x}" y="{y}" text-anchor="middle" font-weight="600" '
		f'font-size="{size}" fill="{color}">{escape(value)}</text>')


def matching() -> None:
	for letter, key in STRUCTURES.items():
		if key == sugars.ALPHA:
			mol = sugars.project(key)
			cdml = sugars.haworth_cdml(key)
		else:
			mol = molecule(key)
			cdml = molecule_cdml(key)
		basename = 'glucose' if letter == 'D' else key
		(GLYCOLYSIS / f'mol11-{basename}.drawn.svg').write_text(mol, encoding='ascii', errors='xmlcharrefreplace')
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
	content = []
	for x, key, name in ((0, 'nad-oxidized', 'NAD\u207a'), (565, 'nad-reduced', 'NADH')):
		content.append(label(x + 270, 48, name, 42))
		graph = structure_graph(key)
		ring = next(r for r in graph.GetRingInfo().AtomRings() if len(r) == 6
			and sum(graph.GetAtomWithIdx(i).GetSymbol() == 'N' for i in r) == 1)
		drawing = molecule(key, skeletal=True, atoms=tuple((i, '#abe5d1') for i in ring))
		content.append(panel(drawing, x + 10, 73, 525, 440))
	content.append(label(550, 565, 'NAD\u207a + 2 e\u207b + H\u207a \u2192 NADH', 34, '#11645d'))
	title = 'Nicotinamide adenine dinucleotide in its two redox states'
	desc = ('Each structure contains two riboses linked by diphosphate. The nicotinamide '
		'ring accepts a hydride at C4. Its positively charged ring nitrogen becomes neutral.')
	artwork = figure(1110, 589, title, desc, ''.join(content))
	(GLYCOLYSIS / 'nad-full-redox.drawn.svg').write_text(artwork, encoding='ascii', errors='xmlcharrefreplace')


def structure_graph(key: str) -> Chem.Mol:
	record = yaml.safe_load(Path(__file__).with_suffix('.yaml').read_text())[key]
	graph = Chem.MolFromSmiles(record['smiles'].replace('[H]', '[1H]'))
	if graph is None:
		raise ValueError(f'Invalid SMILES for {key}')
	return graph


def reactive_end(key: str) -> str:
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
				standard={'line_width': '1.7', 'font_size': '17', 'bond_width': '7'})
			root = etree.fromstring(svg_text.encode())
			margin = 24
			box = [min(xs) - margin, min(ys) - margin, max(xs) - min(xs) + 2 * margin,
				max(ys) - min(ys) + 2 * margin]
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
			for x, y in zip(xs, ys, strict=True):
				etree.SubElement(mask, svg + 'circle', cx=str(x), cy=str(y), r='24', fill='white')
			group = etree.SubElement(root, svg + 'g', mask=f'url(#{key}-crop)')
			group.extend(layers)
			return etree.tostring(root, encoding='unicode')
	raise ValueError(f'Cannot locate redox-active end in {key}')


def ring_comparison(family: str, names: tuple[str, str], explanation: str, filename: str) -> None:
	content = []
	for x, suffix, name in ((0, 'oxidized', names[0]), (410, 'reduced', names[1])):
		root = etree.fromstring(reactive_end(f'{family}-{suffix}').encode())
		for attribute, value in dict(x=x + 8, y=55, width=383, height=275).items():
			root.set(attribute, str(value))
		content.extend((label(x + 200, 40, name, 34), etree.tostring(root, encoding='unicode')))
	content.extend((label(404, 377, explanation, 27, '#11645d'),
		label(404, 409, 'Cofactor continues beyond each crop.', 22)))
	description = explanation + ' Each panel magnifies the reactive end of the complete molecule.'
	artwork = figure(810, 430, f'{names[0]} and {names[1]}', description, ''.join(content))
	(GLYCOLYSIS / filename).write_text(artwork, encoding='ascii', errors='xmlcharrefreplace')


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
		svg = figure(1200, 650 if i >= 6 else 600, enzyme, change, ''.join(parts))
		(GLYCOLYSIS / f'{filename}.drawn.svg').write_text(svg, encoding='ascii', errors='xmlcharrefreplace')


def phase_overviews() -> None:
	"""Show the split and the per-glucose stoichiometry beside each carbon skeleton."""
	for start, name, title, notes in (
		(0, 'first', 'Investment   \xb7   2 ATP used',
			('ATP \u2192 ADP', '', 'ATP \u2192 ADP', '+ GAP', '2 GAP total')),
		(5, 'second', 'Payoff   \xb7   Each step runs twice',
			('NAD\u207a + Pi \u2192 NADH', 'ADP \u2192 ATP', '', '\u2212 H\u2082O', 'ADP \u2192 ATP')),
	):
		parts = [label(675, 43, title, 33)]
		for j, key in enumerate(ROUTE[start:start+6]):
			x, y = (j if j < 3 else 5-j)*460 + 215, 60 if j < 3 else 443
			parts.append(panel(intermediate(key, overview=True), x-162, y, 324, 176))
			parts.append(label(x, y+210, key, 30))
			if j == 5:
				break
			ax, ay = (x+230, y+134) if j < 2 else ((x, 360) if j == 2 else (x-230, y+134))
			arrow = '\u2192' if j < 2 else ('\u2193' if j == 2 else '\u2190')
			parts.append(label(ax, ay, f'{start+j+1}  {arrow}', 37, '#00685e'))
			parts.append(label(ax, ay+40, notes[j], 23))
		art = figure(1350, 684, title, 'Follow the numbered reactions in order.', ''.join(parts))
		(GLYCOLYSIS / f'glycolysis-{name}-half.drawn.svg').write_text(art, encoding='ascii', errors='xmlcharrefreplace')


def main() -> None:
	reaction_steps()
	phase_overviews()
	matching()
	nicotine = GLYCOLYSIS / 'mol11-nicotine.drawn.svg'
	nicotine.write_text(molecule('nicotine'), encoding='ascii', errors='xmlcharrefreplace')
	nad_redox()
	ring_comparison('nad', ('NAD\u207a', 'NADH'), 'C4 gains one hydrogen.', 'nad-ring-detail.drawn.svg')
	ring_comparison('fad', ('FAD', 'FADH\u2082'), 'N1 and N5 each gain one hydrogen.', 'fad-ring-detail.drawn.svg')


if __name__ == '__main__':
	main()
