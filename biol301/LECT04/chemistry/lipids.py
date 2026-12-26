"""Rebuild lipid and odorant figures from verified whole-molecule Ferrum exports."""

import base64
import io
import pathlib
import subprocess
import xml.sax.saxutils

import lxml.etree as etree
import PIL.Image
import PIL.ImageDraw
import rdkit.Chem as Chem
import yaml

from biol301.chemistry import ferrum
from biol301.LECT05.chemistry import summary

DIRECTORY = pathlib.Path(__file__).resolve().parent
LIPIDS = DIRECTORY.parent / 'djot/assets/lect04d-lipid'
SIGNALS = DIRECTORY.parents[1] / 'LECT15/djot/assets/lect15c-cell_comm_2-reception'
SVG = '{http://www.w3.org/2000/svg}'
CATALOG = yaml.safe_load((DIRECTORY / 'lipids.yaml').read_text())



def label(x: float, y: float, words: str, size: int = 26, color: str = '#213547') -> str:
	return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial,sans-serif" '
		f'font-size="{size}" fill="{color}">{xml.sax.saxutils.escape(words)}</text>')


def save(path: pathlib.Path, title: str, width: int, height: int, parts: list[str]) -> None:
	content = '\n'.join(parts)
	path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
		f'viewBox="0 0 {width} {height}" role="img"><title>{xml.sax.saxutils.escape(title)}</title>\n'
		f'{content}\n</svg>\n', encoding='ascii', errors='xmlcharrefreplace')


def structure(key: str, x: float, y: float, width: float, height: float) -> str:
	return ferrum.panel(ferrum.molecule(key, skeletal=key != "glycerol"), x, y, width, height)


def grid(path: pathlib.Path, title: str, columns: int, width: int, height: int,
	cards: list[tuple[str, str]]) -> None:
	"""Each cell contains one independently positioned whole molecule and its legend."""
	rows = (len(cards) + columns - 1) // columns
	w, h = width / columns, height / rows
	parts = []
	for i, (key, name) in enumerate(cards):
		x, y = (i % columns) * w, (i // columns) * h
		parts.extend([structure(key, x + 16, y + 12, w - 32, h - 63),
			label(x + w / 2, y + h - 14, name)])
	save(path, title, width, height, parts)


def quiz() -> None:
	cards = [('B', 'steroid', 'cholesterol'), ('E', 'triacylglycerol', 'tricaprylin'),
		('F', 'fatty-acid', 'alpha-linolenic-acid'), ('G', 'butyrate', 'butyric-acid')]
	for letter, filename, key in cards:
		parts = [structure(key, 24, 70, 472, 247),
			'<circle cx="48" cy="48" r="31" fill="#17324d"/>',
			label(48, 62, letter, 42, 'white')]
		save(LIPIDS / f'quiz-{letter}-{filename}.drawn.svg', f'Structure {letter}', 520, 340, parts)
	grid(LIPIDS / 'classify-E-triacylglycerol.drawn.svg', 'Three esterified fatty acids',
		1, 840, 390, [('tricaprylin', 'Triacylglycerol')])


def labelled_molecule(key: str, marks: list[tuple[list[int] | tuple[int, ...], str]]) -> str:
	"""Add annotations at native atom locations without changing Ferrum geometry."""
	svg = etree.fromstring(ferrum.molecule(key, skeletal=True).encode())
	cdml = etree.fromstring(ferrum.molecule_cdml(key).encode())
	points = [(float(p.get('x')), float(p.get('y'))) for p in cdml.iter(f'{ferrum.CDML}point')]
	for indices, text in marks:
		x = sum(points[i][0] for i in indices) / len(indices)
		y = sum(points[i][1] for i in indices) / len(indices)
		if text:
			annotation = label(x, y + 5, text, 16, '#176568')
			svg.append(etree.fromstring(annotation.encode()))
		else:
			circle = etree.Element(f'{SVG}circle', cx=str(x), cy=str(y), r='12', fill='#bde8dc')
			svg.insert(0, circle)
	return etree.tostring(svg, encoding='unicode')


def steroids() -> None:
	cholesterol = [('cholesterol', 'Cholesterol')]
	for name in ['steroid-cholesterol', 'cholesterol-four-rings']:
		grid(LIPIDS / f'{name}.drawn.svg', 'Cholesterol', 1, 850, 340, cholesterol)
	grid(LIPIDS / 'steroid-examples.drawn.svg', 'Four steroids', 2, 1120, 640,
		[('cholesterol', 'A   Cholesterol'), ('estradiol', 'B   Estradiol'),
		('testosterone', 'C   Testosterone'), ('cortisol', 'D   Cortisol')])
	# Ring numbering follows the steroid nucleus from the hydroxyl-bearing A ring.
	smiles = CATALOG['cholesterol']['smiles']
	graph = Chem.MolFromSmiles(smiles)
	rings = graph.GetRingInfo().AtomRings()
	marks = [(ring, letter) for ring, letter in zip(sorted(rings, key=max, reverse=True), 'ABCD', strict=True)]
	save(LIPIDS / 'steroid-ring-map.drawn.svg', 'Four fused rings in cholesterol', 820, 345,
		[ferrum.panel(labelled_molecule('cholesterol', marks), 12, 10, 796, 320)])
	# Preserve the existing independent space-filling model and its live legend.
	path = LIPIDS / 'cholesterol-views.drawn.svg'
	root = etree.parse(str(path)).getroot()
	native = etree.fromstring(structure('cholesterol', 20, 30, 590, 359).encode())
	root.replace(root.find(SVG + 'g'), native)
	path.write_bytes(etree.tostring(root, encoding='ascii'))


def compare_tails(name: str, cards: list[tuple[str, str]]) -> None:
	"""Hold bond length constant so the cis bend changes the width of the tail."""
	molecules = [(ferrum.molecule(key, skeletal=True), caption) for key, caption in cards]
	boxes = [list(map(float, etree.fromstring(svg.encode()).get('viewBox').split())) for svg, caption in molecules]
	scale = 830 / max(w for _, _, w, h in boxes)
	y = 12
	parts = []
	for (svg, caption), (_, _, w, h) in zip(molecules, boxes, strict=True):
		parts.append(ferrum.panel(svg, (900-w*scale)/2, y, w*scale, h*scale))
		y += h*scale + 36
		parts.append(label(450, y, caption))
		y += 24
	save(LIPIDS / f'{name}.drawn.svg', 'Equal-length fatty acids compared at the same scale', 900, round(y), parts)


def fatty_acids() -> None:
	compare_tails('cis-trans-fatty-acids', [('oleic-acid', 'Cis   \u00b7   same side'),
		('elaidic-acid', 'Trans   \u00b7   opposite sides')])
	grid(LIPIDS / 'omega3-comparison.drawn.svg', 'Three omega-3 fatty acids',
		3, 1240, 315, [('alpha-linolenic-acid', 'ALA   \u00b7   18:3'),
		('epa', 'EPA   \u00b7   20:5'), ('dha', 'DHA   \u00b7   22:6')])
	compare_tails('fatty-acid-packing', [('stearic-acid', 'Stearic acid   \u00b7   saturated'),
		('oleic-acid', 'Oleic acid   \u00b7   cis'),
		('elaidic-acid', 'Elaidic acid   \u00b7   trans')])
	key = 'alpha-linolenic-acid'
	svg = labelled_molecule(key, [([i], '') for i in range(4)])
	save(LIPIDS / 'omega3-end-clear.drawn.svg', 'Count from the omega end of alpha-linolenic acid', 870, 465,
		[ferrum.panel(svg, 35, 18, 800, 355), label(435, 411, 'Count the four marked carbons from the methyl end.'),
		label(435, 447, 'The first double bond joins carbons 3 and 4.', 25, '#176568')])


def ester_connections(esters: tuple[tuple[int, ...], ...]) -> None:
	"""Magnify the native glycerol region while keeping all three tails in view."""
	cdml = etree.fromstring(ferrum.molecule_cdml('tripalmitin').encode())
	points = list(cdml.iter(ferrum.CDML + 'point'))
	region = [points[i] for ester in esters for i in ester]
	x = [float(point.get('x')) for point in region]
	y = [float(point.get('y')) for point in region]
	left, top = min(x) - 36, min(y) - 30
	width, height = max(x) - left + 36, max(y) - top + 30
	overview = etree.fromstring(summary.tripalmitin().encode())
	for oxygen, _, _ in esters:
		point = points[oxygen]
		circle = etree.Element(SVG + 'circle', cx=point.get('x'), cy=point.get('y'), r='14', fill='#bde8dc')
		overview.insert(0, circle)
	detail = etree.fromstring(etree.tostring(overview))
	etree.SubElement(overview, SVG + 'rect', x=str(left), y=str(top), width=str(width), height=str(height),
		fill='none', stroke='#176568', attrib={'stroke-width': '5'})
	detail.set('x', '430')
	detail.set('y', '55')
	detail.set('width', '585')
	detail.set('height', '326')
	detail.set('viewBox', f'{left} {top} {width} {height}')
	detail.set('overflow', 'hidden')
	parts = [label(209, 34, 'Tripalmitin'), label(722, 34, 'Glycerol and its three ester linkages'),
		ferrum.panel(etree.tostring(overview, encoding='unicode'), 12, 55, 394, 326),
		etree.tostring(detail, encoding='unicode')]
	save(LIPIDS / 'tripalmitin-ester-connections.drawn.svg', 'Tripalmitin and its three ester linkages',
		1030, 390, parts)


def triglycerides() -> None:
	grid(LIPIDS / 'glycerol-and-fatty-acid-structures.drawn.svg', 'Glycerol and palmitic acid',
		2, 1000, 265, [('glycerol', 'Glycerol   \u00b7   three hydroxyls'),
		('palmitic-acid', 'Palmitic acid   \u00b7   terminal carboxyl')])
	smiles = CATALOG['tripalmitin']['smiles']
	graph = Chem.MolFromSmiles(smiles)
	esters = graph.GetSubstructMatches(Chem.MolFromSmarts('[O;X2]-C(=O)'))
	marks = [([oxygen], '') for oxygen, _, _ in esters]
	tripalmitin = labelled_molecule('tripalmitin', marks)
	ester_connections(esters)
	parts = [structure('glycerol', 36, 18, 258, 140), label(165, 194, 'Glycerol'),
		label(165, 244, '+', 42), structure('palmitic-acid', 14, 267, 310, 88), label(170, 398, '3 palmitic acids'),
		label(400, 203, '\u2192', 70), ferrum.panel(tripalmitin, 460, 12, 625, 318),
		label(775, 384, 'Tripalmitin  +  3 H\u2082O')]
	save(LIPIDS / 'tripalmitin-condensation-model.drawn.svg', 'Formal condensation of glycerol and three palmitic acids',
		1110, 430, parts)


def phospholipid() -> None:
	# Clip the original model at its silhouette to remove leaders from the formula panel.
	source = PIL.Image.open(LIPIDS / 'openstax-3-19.png').convert('RGBA')
	scale = source.width / 760
	outline = [(401,0),(491,0),(497,112),(491,200),(495,297),(557,378),(566,462),
		(344,462),(344,285),(349,208),(359,163),(381,151),(386,133),(412,127),
		(423,116),(440,106),(425,103),(418,84),(424,72),(412,60),(399,40)]
	mask = PIL.Image.new('L', source.size)
	PIL.ImageDraw.Draw(mask).polygon([(round(x * scale), round(y * scale)) for x, y in outline], fill=255)
	model = PIL.Image.new('RGBA', source.size)
	model.paste(source, mask=mask)
	model = model.crop(mask.getbbox())
	parts = []
	for picture, x, y, w, h in [(model, 722, 18, 190, 400),
		(source.crop(tuple(round(v * scale) for v in (580, 280, 760, 450))), 943, 108, 245, 238)]:
		buffer = io.BytesIO()
		picture.save(buffer, format='PNG')
		data = base64.b64encode(buffer.getvalue()).decode('ascii')
		parts.append(f'<image xmlns:xlink="http://www.w3.org/1999/xlink" x="{x}" y="{y}" width="{w}" '
			f'height="{h}" xlink:href="data:image/png;base64,{data}"/>')
	smiles = CATALOG['popc']['smiles']
	graph = Chem.MolFromSmiles(smiles)
	phosphate = next(atom.GetIdx() for atom in graph.GetAtoms() if atom.GetSymbol() == 'P')
	cis = next(bond for bond in graph.GetBonds() if bond.GetStereo() == Chem.BondStereo.STEREOZ)
	cdml = etree.fromstring(ferrum.molecule_cdml('popc', skeletal=True).encode())
	atoms = list(cdml.iter(ferrum.CDML + 'atom'))
	stereo_ends = {bond.get(end) for bond in cdml.iter(ferrum.CDML + 'bond')
		if bond.get('type') in ('w1', 'h1') for end in ('start', 'end')}
	for atom in atoms:
		if atom.get('name') in ('P', 'O', 'N'):
			etree.SubElement(atom, ferrum.CDML + 'font', size='17')
		elif atom.get('name') == 'C' and atom.get('id') not in stereo_ends:
			etree.SubElement(atom, ferrum.CDML + 'font', size='0.05')
	cli = str(ferrum.FERRUM / 'build/bin/ferrum')
	document = etree.tostring(cdml)
	subprocess.run([cli, 'validate', '-'], input=document, check=True, stdout=subprocess.PIPE)
	result = subprocess.run([cli, 'render', '-', '--to', 'svg', '-o', '-'], input=document,
		check=True, stdout=subprocess.PIPE)
	svg = etree.fromstring(result.stdout)
	# Keep the native hash spacing at the glycerol stereocenter.
	for group in svg.iter(SVG + 'g'):
		lines = group.findall(SVG + 'line')
		if len(lines) in (1, 2):
			for line in lines:
				line.set('stroke-width', '4' if len(lines) == 1 else '2')
	svg.set('viewBox', ' '.join(map(str, ferrum._bounds(svg))))
	for indices, caption, dx, dy, color in [
		([phosphate], 'Phosphate', -150, -34, '#00676a'),
		([cis.GetBeginAtomIdx(), cis.GetEndAtomIdx()], 'cis C=C', 72, -88, '#754200'),
	]:
		points = [atoms[i].find(ferrum.CDML + 'point') for i in indices]
		x = sum(float(p.get('x')) for p in points) / len(points)
		y = sum(float(p.get('y')) for p in points) / len(points)
		svg.insert(0, etree.Element(SVG + 'circle', cx=str(x), cy=str(y), r='31',
			fill='#b5e8df' if len(indices) == 1 else '#ffdea1'))
		etree.SubElement(svg, SVG + 'path', d=f'M{x+dx*0.72},{y+dy*0.72} L{x+dx*0.26},{y+dy*0.26}',
			stroke=color, fill='none', attrib={'stroke-width': '3'})
		svg.append(etree.fromstring(label(x+dx, y+dy, caption, 39, color).encode()))
	parts.extend([ferrum.panel(etree.tostring(svg, encoding='unicode'), 15, 22, 680, 377),
		label(355, 446, 'Phosphatidylcholine'),
		label(817, 446, 'Space-filling model', 23), label(1065, 446, 'Membrane symbol', 23)])
	save(LIPIDS / 'phospholipid-three-views.image.svg',
		'Phosphatidylcholine structure, space-filling model, and membrane symbol',
		1200, 472, parts)


def odorants() -> None:
	odors = [('benzaldehyde', 'Benzaldehyde', 'almond'), ('isoamyl-thiol', '3-Methylbutane-1-thiol', 'skunk'),
		('geraniol', 'Geraniol', 'rose'), ('zingiberene', 'Zingiberene', 'ginger')]
	carvones = [('r-carvone', '(R)-(\u2212)-Carvone', 'spearmint'), ('s-carvone', '(S)-(+)-Carvone', 'caraway')]
	for compounds, question, answer, height in [
		(odors, 'odor-four-structures.question.svg', 'odor-four-molecules.svg', 640),
		(carvones, 'odor-carvone-structures.question.svg', 'odor-carvone-enantiomers.svg', 360)]:
		grid(SIGNALS / question, 'Compare the odorant structures', 2, 940, height,
			[(key, name) for key, name, odor in compounds])
		grid(SIGNALS / answer, 'Odorants and their associated odors', 2, 940, height,
			[(key, f'{name}   \u00b7   {odor}') for key, name, odor in compounds])


def reception() -> None:
	"""Replace only molecular panel contents, preserving pathway edges and legends."""
	targets = {
		'recording/steroid-18-pathways': [('cholesterol',53,106,184,129),
			('pregnenolone',338,106,184,129), ('progesterone',623,106,184,129)],
		'recording/steroid-19-trenbolone-acetate': [('trenbolone-acetate',72,45,616,330)],
		'recording/steroid-15-overview': [('cholesterol',445,30,390,205),
			('testosterone',55,388,240,140), ('estradiol',365,388,240,140),
			('cortisol',675,388,240,140), ('aldosterone',985,388,240,140)],
		'steroid-21-structures-aromatase': [('cholesterol',65,45,300,200), ('testosterone',470,45,300,200),
			('estradiol',875,45,300,200), ('androstenedione',55,413,270,82), ('estrone',915,413,270,82),
			('testosterone',55,578,270,82), ('estradiol',915,578,270,82)],
	}
	for name, boxes in targets.items():
		path = SIGNALS / f'{name}.drawn.svg'
		root = etree.parse(str(path)).getroot()
		molecules = [child for child in root if child.tag in (SVG + 'svg', SVG + 'g')]
		for old, box in zip(molecules, boxes, strict=True):
			native = etree.fromstring(structure(*box).encode())
			root.replace(old, native)
		path.write_bytes(etree.tostring(root, encoding='ascii'))

	# Keep the other three authored structures while native mixed-stereo
	# insertion for their lipid side chains is under review.
	path = SIGNALS / 'recording/steroid-13-eicosanoids.drawn.svg'
	root = etree.parse(str(path)).getroot()
	molecules = root.findall(SVG + 'g')
	for index, key, x, y in [(2, 'ltb4', 763, 31), (4, 'lte4', 403, 250)]:
		root.replace(molecules[index], etree.fromstring(structure(key, x, y, 304, 139).encode()))
	path.write_bytes(etree.tostring(root, encoding='ascii'))


if __name__ == '__main__':
	quiz()
	steroids()
	fatty_acids()
	triglycerides()
	phospholipid()
	reception()
	odorants()
