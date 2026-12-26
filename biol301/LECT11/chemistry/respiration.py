"""Rebuild glycolysis molecule matching and NAD redox figures from the course catalog."""

from pathlib import Path
from xml.sax.saxutils import escape

from lxml import etree
import yaml
from rdkit import Chem

from biol301.chemistry.ferrum import molecule, molecule_cdml, panel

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
		mol = molecule(key)
		basename = 'glucose' if letter == 'D' else key
		(GLYCOLYSIS / f'mol11-{basename}.drawn.svg').write_text(mol, encoding='ascii', errors='xmlcharrefreplace')
		(GLYCOLYSIS / f'mol11-{basename}.cdml').write_text(molecule_cdml(key))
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
		cdml = etree.fromstring(molecule_cdml(key).encode())
		atoms = cdml.xpath('//*[local-name()="atom"]')
		graph = structure_graph(key)
		ring = next(r for r in graph.GetRingInfo().AtomRings() if len(r) == 6
			and sum(graph.GetAtomWithIdx(i).GetSymbol() == 'N' for i in r) == 1)
		points = [atoms[i].find('{urn:ferrum:cdml}point') for i in ring]
		xs = [float(p.get('x')) for p in points]
		ys = [float(p.get('y')) for p in points]
		drawing = etree.fromstring(molecule(key).encode())
		highlight = etree.Element('{http://www.w3.org/2000/svg}ellipse',
			cx=str(sum(xs) / len(xs)), cy=str(sum(ys) / len(ys)),
			rx=str((max(xs) - min(xs)) / 2 + 12), ry=str((max(ys) - min(ys)) / 2 + 12),
			fill='#d5f1e7')
		drawing.insert(0, highlight)
		content.append(panel(etree.tostring(drawing, encoding='unicode'), x + 10, 73, 525, 440))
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
	cdml = etree.fromstring(molecule_cdml(key).encode())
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
			root = etree.fromstring(molecule(key).encode())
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


def main() -> None:
	matching()
	nicotine = GLYCOLYSIS / 'mol11-nicotine.drawn.svg'
	nicotine.write_text(molecule('nicotine'), encoding='ascii', errors='xmlcharrefreplace')
	nad_redox()
	ring_comparison('nad', ('NAD\u207a', 'NADH'), 'C4 gains one hydrogen.', 'nad-ring-detail.drawn.svg')
	ring_comparison('fad', ('FAD', 'FADH\u2082'), 'N1 and N5 each gain one hydrogen.', 'fad-ring-detail.drawn.svg')


if __name__ == '__main__':
	main()
