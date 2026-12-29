"""Rebuild lipid and odorant figures from verified whole-molecule Ferrum exports."""

import pathlib
import subprocess
import xml.sax.saxutils

import lxml.etree as etree
import PIL.Image
import PIL.ImageDraw
import rdkit.Chem as Chem
import yaml

from biol301.chemistry import ferrum
from biol301.LECT15.chemistry import reception as receptor_figures

DIRECTORY = pathlib.Path(__file__).resolve().parent
LIPIDS = DIRECTORY.parent / 'djot/assets/lect04d-lipid'
SIGNALS = DIRECTORY.parents[1] / 'LECT15/djot/assets/lect15c-cell_comm_2-reception'
SVG = '{http://www.w3.org/2000/svg}'
CATALOG = yaml.safe_load((DIRECTORY / 'lipids.yaml').read_text())
FONT = 'Atkinson Hyperlegible Next, Atkinson Hyperlegible, sans-serif'
SLIDE_STANDARD = {'font_size': '22', 'line_width': '4', 'bond_width': '8', 'wedge_width': '12'}



def label(x: float, y: float, words: str, size: int = 26, color: str = '#213547') -> str:
	return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{FONT}" '
		f'font-size="{size}" fill="{color}">{xml.sax.saxutils.escape(words)}</text>')


def save(path: pathlib.Path, title: str, width: int, height: int,
	parts: list[str], description: str | None = None) -> None:
	content = '\n'.join(parts)
	desc = f"<desc>{xml.sax.saxutils.escape(description)}</desc>\n" if description else ""
	path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
		f'viewBox="0 0 {width} {height}" role="img"><title>{xml.sax.saxutils.escape(title)}</title>\n'
		f'{desc}{content}\n</svg>\n', encoding='ascii', errors='xmlcharrefreplace')


def slide_molecule(key: str, **options) -> str:
	standard = SLIDE_STANDARD
	if key in ('glycerol', 'butyric-acid'):
		standard = {**SLIDE_STANDARD, 'line_width': '2.7'}
	return ferrum.molecule(key, skeletal=key != "glycerol", expanded=key == "glycerol",
		standard=standard, **options)


def structure(key: str, x: float, y: float, width: float, height: float) -> str:
	return ferrum.panel(slide_molecule(key), x, y, width, height)


def grid(path: pathlib.Path, title: str, columns: int, width: int, height: int,
	cards: list[tuple[str, str]], description: str | None = None) -> None:
	"""Each cell contains one independently positioned whole molecule and its legend."""
	rows = (len(cards) + columns - 1) // columns
	w, h = width / columns, height / rows
	parts = []
	for i, (key, name) in enumerate(cards):
		x, y = (i % columns) * w, (i // columns) * h
		parts.extend([structure(key, x + 16, y + 12, w - 32, h - 63),
			label(x + w / 2, y + h - 14, name, 34)])
	save(path, title, width, height, parts, description)


def quiz() -> None:
	cards = [('B', 'steroid', 'cholesterol'), ('E', 'triacylglycerol', 'tricaprylin'),
		('F', 'fatty-acid', 'alpha-linolenic-acid'), ('G', 'butyrate', 'butyric-acid')]
	descriptions = {
		'B': 'A molecule has four fused rings, an OH group, and a branched hydrocarbon tail.',
		'E': 'A central backbone is connected through three ester groups to long hydrocarbon chains.',
		'F': 'A long bent hydrocarbon chain has three carbon-carbon double bonds and a terminal COOH group.',
		'G': 'A short four-carbon zigzag ends in a COOH group.',
	}
	quiz_clues = {
		'B': 'Four fused rings bear an OH group and a branched hydrocarbon tail',
		'E': descriptions['E'].removesuffix('.'),
		'F': 'A long bent hydrocarbon chain has three double bonds and a terminal COOH group',
		'G': 'A short four-carbon zigzag chain ends in COOH',
	}
	for letter, filename, key in cards:
		molecule = (ferrum.molecule(key, skeletal=True, standard={**SLIDE_STANDARD, 'font_size': '33'})
			if key == 'tricaprylin' else slide_molecule(key))
		parts = [ferrum.panel(molecule, 10, 70, 500, 264),
			'<circle cx="48" cy="48" r="31" fill="#17324d"/>',
			label(48, 62, letter, 42, 'white')]
		save(LIPIDS / f'quiz-{letter}-{filename}.drawn.svg', f'Structure {letter}', 520, 340, parts,
			quiz_clues[letter] + f'; the image is marked {letter}.')
	grid(LIPIDS / 'classify-E-triacylglycerol.drawn.svg', 'Three esterified fatty acids',
		1, 840, 390, [('tricaprylin', 'Triacylglycerol')], descriptions['E'])
	for letter, name, key in (cards[0], *cards[2:]):
		save(LIPIDS / f'classify-{letter}-{name}.drawn.svg', f'Structure {letter}', 510, 330,
			[structure(key, 14, 16, 482, 298)], descriptions[letter])


def labelled_molecule(key: str, marks: list[tuple[list[int] | tuple[int, ...], str]]) -> str:
	"""Add annotations at native atom locations without changing Ferrum geometry."""
	svg = etree.fromstring(slide_molecule(key).encode())
	cdml = etree.fromstring(ferrum.molecule_cdml(key).encode())
	points = [(float(p.get('x')), float(p.get('y'))) for p in cdml.iter(f'{ferrum.CDML}point')]
	for indices, text in marks:
		x = sum(points[i][0] for i in indices) / len(indices)
		y = sum(points[i][1] for i in indices) / len(indices)
		annotation = label(x, y + 5, text, 16, '#176568')
		svg.append(etree.fromstring(annotation.encode()))
	return etree.tostring(svg, encoding='unicode')


def steroids() -> None:
	cholesterol = [('cholesterol', 'Cholesterol')]
	for name, kind in [('steroid-cholesterol', 'formula'), ('cholesterol-four-rings', 'structure')]:
		grid(LIPIDS / f'{name}.drawn.svg', 'Cholesterol', 1, 820, 430, cholesterol,
			f'A skeletal {kind} shows four fused rings, an OH group, and a branched hydrocarbon tail.')
	grid(LIPIDS / 'steroid-examples.drawn.svg', 'Four steroids', 2, 1050, 596,
		[('cholesterol', 'A   Cholesterol'), ('estradiol', 'B   Estradiol'),
		('testosterone', 'C   Testosterone'), ('cortisol', 'D   Cortisol')],
		'Four labeled skeletal structures compare cholesterol, estradiol, testosterone, and '
		'cortisol, each with a fused-ring core.')
	# Ring numbering follows the steroid nucleus from the hydroxyl-bearing A ring.
	smiles = CATALOG['cholesterol']['smiles']
	graph = Chem.MolFromSmiles(smiles)
	rings = graph.GetRingInfo().AtomRings()
	marks = [(ring, letter) for ring, letter in zip(sorted(rings, key=max, reverse=True), 'ABCD', strict=True)]
	save(LIPIDS / 'steroid-ring-map.drawn.svg', 'Four fused rings in cholesterol', 820, 345,
		[ferrum.panel(labelled_molecule('cholesterol', marks), 12, 10, 796, 320)],
		'The four fused rings of a cholesterol structure are labeled A through D; an OH and a '
		'hydrocarbon tail extend from the core.')
	# Preserve the space-filling model and enlarge its placement independently of the native line drawing.
	path = LIPIDS / 'cholesterol-views.drawn.svg'
	root = etree.parse(str(path)).getroot()
	models = root.xpath('.//*[@id="space-filling-model"]')
	if not models:
		models = root.xpath('.//*[local-name()="g" and count(*[local-name()="circle"]) > 50]')
	model, = models
	model.set('id', 'space-filling-model')
	left = min(float(c.get('cx')) - float(c.get('r')) for c in model)
	top = min(float(c.get('cy')) - float(c.get('r')) for c in model)
	right = max(float(c.get('cx')) + float(c.get('r')) for c in model)
	bottom = max(float(c.get('cy')) + float(c.get('r')) for c in model)
	model_svg = f'<svg xmlns="{SVG[1:-1]}" viewBox="{left} {top} {right-left} {bottom-top}">' + (
		etree.tostring(model, encoding='unicode')) + '</svg>'
	save(path, 'Cholesterol in two representations', 1040, 340, [
		structure('cholesterol', 18, 12, 490, 271), ferrum.panel(model_svg, 532, 12, 490, 271),
		label(263, 319, 'Line structure', 33), label(777, 319, 'Space-filling model', 33)],
		'A skeletal line structure with four fused rings and a hydrocarbon tail is shown beside a '
		'space-filling model.')


def fatty_acid_panel(key: str, *, align_ends: bool = True) -> str:
	"""Orient the acid end to the right and emphasize the carbon-carbon double bonds."""
	graph = Chem.MolFromSmiles(CATALOG[key]['smiles'])
	carboxyl = graph.GetSubstructMatch(Chem.MolFromSmarts('C(=O)O'))[0]
	marks = tuple((b.GetBeginAtomIdx(), b.GetEndAtomIdx(), 'FFD580') for b in graph.GetBonds()
		if b.GetStereo() in (Chem.BondStereo.STEREOZ, Chem.BondStereo.STEREOE))
	return slide_molecule(key, direction=(0, carboxyl) if align_ends else None, bonds=marks)


def compare_tails(name: str, title: str, cards: list[tuple[str, str]], heading: str | None = None,
	description: str | None = None) -> None:
	"""Hold bond scale constant so the cis bend changes the width of the tail."""
	molecules = [(fatty_acid_panel(key), caption) for key, caption in cards]
	boxes = [list(map(float, etree.fromstring(svg.encode()).get('viewBox').split())) for svg, caption in molecules]
	scale = 930 / max(w for _, _, w, h in boxes)
	y = 10
	parts = []
	if heading:
		parts.append(label(485, 36, heading, 34, '#00695e'))
		y = 64
	for (svg, caption), (_, _, w, h) in zip(molecules, boxes, strict=True):
		parts.extend([ferrum.panel(svg, (970-w*scale)/2, y, w*scale, h*scale),
			label(485, y + h*scale + 30, caption, 31)])
		y += h*scale + 59
	save(LIPIDS / f'{name}.drawn.svg', title, 970, round(y), parts, description)


def fatty_acids() -> None:
	compare_tails('cis-trans-fatty-acids', 'Two 18-carbon fatty acids at the same scale',
		[('oleic-acid', 'Cis  \u00b7  same side'), ('elaidic-acid', 'Trans  \u00b7  opposite sides')],
		description='Two fatty acid chains contrast a bend at a cis double bond with a more extended trans double bond.')
	omega_parts = ['<path d="M362 79V312M724 79V312" stroke="#becacf" stroke-width="2" fill="none"/>']
	for i, (key, caption) in enumerate((('alpha-linolenic-acid', 'ALA  \u00b7  18:3'),
		('epa', 'EPA  \u00b7  20:5'), ('dha', 'DHA  \u00b7  22:6'))):
		svg = fatty_acid_panel(key, align_ends=False)
		omega_parts.extend([ferrum.panel(svg, 15 + i*362, 10, 332, 302),
			label(181 + i*362, 354, caption, 34)])
	save(LIPIDS / 'omega3-comparison.drawn.svg', 'Three omega-3 fatty acids', 1086, 371, omega_parts,
		'Skeletal formulas compare ALA 18:3, EPA 20:5, and DHA 22:6, each with multiple bends at '
		'double bonds.')
	tails = [('stearic-acid', 'Stearic acid  \u00b7  saturated'),
		('oleic-acid', 'Oleic acid  \u00b7  cis'), ('elaidic-acid', 'Elaidic acid  \u00b7  trans')]
	compare_tails('fatty-acid-packing', 'Three 18-carbon fatty acids at the same scale', tails,
		description=(
			'Stearic acid is saturated, oleic acid bends at a cis double bond, and elaidic acid has '
			'a more extended trans double bond.'))
	compare_tails('partial-hydrogenation', 'Possible components after partial hydrogenation of a cis fatty acid',
		[tails[0], (tails[1][0], 'Oleic acid  \u00b7  cis retained'),
		(tails[2][0], 'Elaidic acid  \u00b7  trans formed')],
		heading='Partial hydrogenation of oleic acid',
		description="Possible components are fully saturated stearic acid, retained cis oleic acid, "
		"and its trans isomer, elaidic acid.")
	key = 'alpha-linolenic-acid'
	svg = slide_molecule(key, atoms=tuple((i, '#86e4ce') for i in range(4)))
	save(LIPIDS / 'omega3-end-clear.drawn.svg', 'Count from the omega end of alpha-linolenic acid', 870, 465,
		[ferrum.panel(svg, 35, 18, 800, 355), label(435, 411, 'Count the four marked carbons from the methyl end.'),
		label(435, 447, 'The first double bond joins carbons 3 and 4.', 25, '#176568')],
		'Four carbons at the methyl end of a long fatty acid chain are highlighted; the first '
		'double bond lies between carbons 3 and 4.')
	native = etree.fromstring(slide_molecule(key, direction=(17, 0),
		atoms=tuple((i, '#86e4ce') for i in range(4)), bonds=((2, 3, '#FFD580'),)).encode())
	cdml = etree.fromstring(ferrum.molecule_cdml(key, direction=(17, 0)).encode())
	points = list(cdml.iter(ferrum.CDML + 'point'))[:4]
	for i, (point, (dx, dy)) in enumerate(zip(points, ((4, -30), (-51, 26), (49, -19), (53, 17)),
		strict=True), 1):
		x, y = float(point.get('x')), float(point.get('y'))
		if i in (2, 3, 4):
			etree.SubElement(native, SVG+'path', d=f'M{x+dx*.25:g},{y+dy*.25:g}L{x+dx*.60:g},{y+dy*.60:g}',
				fill='none', stroke='#176568', attrib={'stroke-width': '2'})
		native.append(etree.fromstring(label(x+dx, y+dy+8, f'C{i}', 26, '#176568').encode()))
	left, top, w, h = map(float, native.get('viewBox').split())
	native.set('viewBox', f'{left-20} {top-28} {w+90} {h+48}')
	save(LIPIDS / 'omega3-end-labels.drawn.svg', 'Number the omega end of alpha-linolenic acid', 860, 475,
		[ferrum.panel(etree.tostring(native, encoding='unicode'), 12, 20, 836, 337),
		label(430, 407, 'C1 is the methyl (omega) end.', 31),
		label(430, 449, 'C3 and C4 form the first double bond.', 31, '#176568')],
		'Four consecutive carbons are numbered from the methyl end, C1. The first double bond joins C3 and C4.')


def molecule_detail(svg: str, key: str, indices: tuple[int, ...], xpad: int, ypad: int,
	direction: tuple[int, int] | None = None) -> etree._Element:
	"""Frame part of a native Ferrum drawing using its own atom coordinates."""
	cdml = etree.fromstring(ferrum.molecule_cdml(key, direction=direction).encode())
	points = list(cdml.iter(ferrum.CDML + 'point'))
	x = [float(points[i].get('x')) for i in indices]
	y = [float(points[i].get('y')) for i in indices]
	detail = etree.fromstring(svg.encode())
	detail.set('viewBox', f'{min(x)-xpad} {min(y)-ypad} {max(x)-min(x)+2*xpad} {max(y)-min(y)+2*ypad}')
	return detail


def detail_panel(detail: etree._Element, x: int, y: int, width: float, height: float) -> str:
	"""Clip in slide coordinates so Impress keeps magnified chains inside the inset."""
	clip_id = f'detail-clip-{x}-{y}'
	panel = ferrum.panel(etree.tostring(detail, encoding='unicode'), x, y, width, height)
	return (f'<defs><clipPath id="{clip_id}" clipPathUnits="userSpaceOnUse">'
		f'<rect x="{x}" y="{y}" width="{width}" height="{height}"/></clipPath></defs>'
		f'<g clip-path="url(#{clip_id})">{panel}</g>')


def ester_drawing(*, overview_line_width: str | None = None) -> tuple[str, etree._Element]:
	"""Use Ferrum for a full molecule and a magnification of its glycerol region."""
	graph = Chem.MolFromSmiles(CATALOG['tripalmitin']['smiles'])
	esters = graph.GetSubstructMatches(Chem.MolFromSmarts('[O;X2]-C(=O)'))
	assert len(esters) == 3
	atoms = tuple((e[0], '#9CE5D7') for e in esters)
	bonds = tuple((e[0], e[1], '#9CE5D7') for e in esters)
	overview = slide_molecule('tripalmitin', atoms=atoms, bonds=bonds)
	detail = molecule_detail(overview, 'tripalmitin', tuple(i for ester in esters for i in ester), 38, 28)
	if overview_line_width is not None:
		overview = ferrum.molecule('tripalmitin', skeletal=True, atoms=atoms, bonds=bonds,
			standard={**SLIDE_STANDARD, 'line_width': overview_line_width})
	return overview, detail


def triglycerides() -> None:
	save(LIPIDS / 'glycerol-and-fatty-acid-structures.drawn.svg', 'Glycerol and palmitic acid', 920, 450, [
		structure('glycerol', 270, 7, 380, 177), label(460, 220, 'Glycerol \u00b7 three hydroxyls', 34),
		structure('palmitic-acid', 20, 251, 880, 126), label(460, 423, 'Palmitic acid \u00b7 terminal carboxyl', 34)],
		'A three-carbon glycerol structure with three hydroxyls appears beside a long hydrocarbon '
		'chain ending in a carboxyl group.')
	save(LIPIDS / 'glycerol-course.drawn.svg', 'Glycerol, a three-carbon alcohol', 630, 364, [
		structure('glycerol', 16, 8, 598, 283), label(315, 342, 'Glycerol \u00b7 three-carbon alcohol', 37)],
		'Glycerol has a three-carbon chain with one hydroxyl group on each carbon.')
	full, native_detail = ester_drawing()

	detail_level = detail_panel(native_detail, 496, 54, 527, 283)
	save(LIPIDS / 'triacylglycerol-course.drawn.svg', 'Tripalmitin has three ester links on one glycerol',
		1040, 413, [
			ferrum.panel(full, 14, 54, 465, 283), detail_level,
			label(249, 42, 'Tripalmitin', 32), label(760, 42, 'Three ester linkages', 32),
			label(760, 385, 'Teal marks the glycerol O-C links.', 27, '#176568')],
		'Three palmitoyl chains join one glycerol. The magnification highlights each new oxygen-carbonyl carbon bond.')
	overview = etree.fromstring(full.encode())
	left, top, width, height = native_detail.get('viewBox').split()
	etree.SubElement(overview, SVG+'rect', x=left, y=top, width=width, height=height,
		fill='none', stroke='#176568', attrib={'stroke-width': '4'})
	save(LIPIDS / 'tripalmitin-ester-connections.drawn.svg', 'Tripalmitin and its three ester linkages', 1040, 413, [
		ferrum.panel(etree.tostring(overview, encoding='unicode'), 14, 54, 465, 283), detail_level,
		label(249, 42, 'Tripalmitin', 32), label(760, 42, 'Glycerol and its three ester links', 29),
		label(760, 385, 'Teal marks the glycerol O-C links.', 27, '#176568')],
		'An inset enlarges the glycerol backbone and highlights the three oxygens connecting it '
		'to fatty acid residues.')

	glycerol = slide_molecule('glycerol', atoms=tuple((i, '#9CE5D7') for i in (3, 4, 5)))
	acid = slide_molecule('palmitic-acid', atoms=((17, '#FFD580'),))

	detail_level = detail_panel(native_detail, 573, 327, 401, 204)
	parts = [label(248, 43, 'Reactants', 34), label(768, 43, 'Products', 34),
		ferrum.panel(glycerol, 99, 60, 298, 132), label(248, 225, 'Glycerol', 30),
		label(248, 282, '+', 42), ferrum.panel(acid, 10, 299, 476, 79),
		label(248, 424, '3 palmitic acids', 30),
		label(248, 501, 'Water uses OH from each acid', 26, '#854e00'),
		label(248, 536, 'and H from each glycerol OH.', 26, '#854e00'),
		label(522, 246, '\u2192', 67, '#176568'),
		ferrum.panel(full, 572, 59, 402, 187), label(772, 285, 'Tripalmitin + 3 H\u2082O', 30),
		detail_level, label(772, 563, 'Three glycerol O-C ester links', 27, '#176568')]
	save(LIPIDS / 'triacylglycerol-formation.drawn.svg', 'Formal condensation of glycerol and three palmitic acids',
		994, 584, parts,
		'Glycerol and three palmitic acids yield tripalmitin and three waters in this formal model. '
		'Teal marks each ester bond to a glycerol oxygen.')

	acid_tip = molecule_detail(acid, 'palmitic-acid', (15, 16, 17), 29, 22)
	# Match the overview box to the whole inset, including the extra width around the fitted viewBox.
	left, top, width, height = map(float, native_detail.get('viewBox').split())
	visible_width = height * 538 / 222
	frame = overview.find(SVG+'rect')
	frame.set('x', str(left - (visible_width - width) / 2))
	frame.set('width', str(visible_width))
	parts = [label(114, 30, 'Glycerol', 29), label(505, 30, '3 palmitic acids', 29),
		label(977, 30, 'Acid OH detail', 29),
		ferrum.panel(glycerol, 7, 42, 205, 117), label(235, 113, '+', 44),
		ferrum.panel(acid, 266, 42, 487, 106),
		detail_panel(acid_tip, 862, 35, 236, 108),
		label(693, 172, 'Each water takes H from a glycerol OH and OH from a fatty acid.', 24, '#854e00'),
		'<path d="M42 182V228M27 212L42 229L57 212" fill="none" stroke="#176568" stroke-width="4"/>',
		label(346, 214, 'Tripalmitin + 3 H\u2082O', 29),
		ferrum.panel(etree.tostring(overview, encoding='unicode'), 40, 216, 541, 228),
		label(931, 216, 'Three ester links, enlarged', 29),
		detail_panel(native_detail, 668, 228, 538, 222),
		'<rect x="668" y="228" width="538" height="222" fill="none" stroke="#176568" stroke-width="1.6"/>']
	save(LIPIDS / 'tripalmitin-condensation-model.drawn.svg', 'Condensation of glycerol and three palmitic acids',
		1240, 458, parts, 'The three glycerol oxygens form ester bonds to three palmitoyl carbonyl carbons. '
		'Teal marks the three new O-C links in the enlarged product detail. Gold marks the acid OH that '
		'combines with a glycerol H to produce one water per link.')


def phospholipid_models() -> None:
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
	symbol = source.crop(tuple(round(value * scale) for value in (580, 280, 760, 450)))
	gap = round(25 * scale)
	models = PIL.Image.new('RGBA', (model.width + gap + symbol.width, model.height))
	models.paste(model, (0, 0))
	models.paste(symbol, (model.width + gap, (model.height - symbol.height) // 2))
	models.save(LIPIDS / 'openstax-3-19-model-and-symbol.png', optimize=True)


def phospholipid() -> None:
	phospholipid_models()
	graph = Chem.MolFromSmiles(CATALOG['popc']['smiles'])
	head = graph.GetSubstructMatch(Chem.MolFromSmarts('[N+](C)(C)(C)CCOP(=O)([O-])OCC(OC=O)COC=O'))
	if not head:
		raise ValueError('The phosphocholine and ester-linked glycerol were not found in POPC.')
	cis, = (bond for bond in graph.GetBonds() if bond.GetStereo() == Chem.BondStereo.STEREOZ)

	# Repose four single bonds to place both acyl chains side by side. Mirroring the
	# distal fragment about the bond preserves its bond lengths and valence angles.
	api = ferrum.ferrum
	session = api.DocumentSession.load(ferrum.molecule_cdml('popc'))
	before = session.observe(0)
	molecule, = before.projection.molecules
	points = [complex(a.position.x, a.position.y) for a in molecule.atoms]
	for near, far in ((19, 18), (18, 17), (33, 35), (46, 47)):
		bond = graph.GetBondBetweenAtoms(near, far)
		if bond.GetBondType() != Chem.BondType.SINGLE:
			raise ValueError('The POPC projection requires rotatable single bonds.')
		cut = Chem.FragmentOnBonds(graph, [bond.GetIdx()], addDummies=False)
		branch, = (part for part in Chem.GetMolFrags(cut) if far in part)
		axis = points[far] - points[near]
		for i in branch:
			offset = (points[i] - points[near]) / axis
			points[i] = points[near] + axis * offset.conjugate()
	# Leave room for both P=O strokes between the two large element labels.
	phosphorus, oxygen = head[7:9]
	points[oxygen] += 0.2 * (points[oxygen] - points[phosphorus])
	# Set the long axis of the saturated tail horizontally, from ester to methyl.
	axis = points[0] - points[4]
	points = [p * (axis.conjugate() / abs(axis)) for p in points]
	update = api.prepare_mapped_coordinates_v1(before, molecule.document_object_id,
		tuple((p.real, p.imag) for p in points))
	after = session.apply_molecule_coordinates_v1(before.snapshot.revision, update).observation
	root = etree.fromstring(after.snapshot.cdml.encode())
	root.insert(0, etree.Element(ferrum.CDML + 'standard',
		**{**SLIDE_STANDARD, 'font_size': '28', 'bond_width': '9'}))
	phosphoryl_index = graph.GetBondBetweenAtoms(phosphorus, oxygen).GetIdx()
	list(root.iter(ferrum.CDML + 'bond'))[phosphoryl_index].set('bond_width', '10')
	formula = ferrum.render(etree.tostring(root, encoding='unicode'), skeletal=True,
		atoms=((head[7], '94DCD0'),), bonds=((cis.GetBeginAtomIdx(), cis.GetEndAtomIdx(), 'FFC04B'),))
	parts = [ferrum.panel(formula, 11, 9, 978, 390),
		'<path d="M160 90L110 170 M177 376L258 329 M637 120L658 174" fill="none" stroke="#547176" stroke-width="1.6"/>',
		label(160, 84, 'Choline', 31), label(114, 390, 'Glycerol', 31), label(617, 111, 'cis C=C', 31)]
	save(LIPIDS / 'phosphatidylcholine.drawn.svg', 'Phosphatidylcholine', 1000, 408, parts,
		'At left, positively charged choline connects through the teal phosphate to glycerol. '
		'Two esters connect glycerol to the hydrocarbon tails. The upper tail bends at the '
		'gold cis double bond. The lower tail is saturated.')


def odorants() -> None:
	odors = (
		('benzaldehyde', 'Benzaldehyde', 'almond', (2,)), ('isoamyl-thiol', '3-Methylbutane-1-thiol', 'skunk', ()),
		('geraniol', 'Geraniol', 'rose', (3, 6)), ('zingiberene', 'Zingiberene', 'ginger', (1, 11)),
	)
	carvones = (
		('r-carvone', '(R)-(\u2212)-Carvone', 'spearmint', (1,)), ('s-carvone', '(S)-(+)-Carvone', 'caraway', (1,)),
	)
	for compounds, question, answer, height in (
		(odors, 'odor-four-structures.question.svg', 'odor-four-molecules.svg', 640),
		(carvones, 'odor-carvone-structures.question.svg', 'odor-carvone-enantiomers.svg', 360),
	):
		row_height = height / (len(compounds) // 2)
		question_parts, answer_parts = [], []
		for index, (key, name, odor, centered) in enumerate(compounds):
			x, y = (index % 2) * 470, (index // 2) * row_height
			svg = receptor_figures.centered_structure(key, centered)
			panel = ferrum.panel(svg, x + 16, y + 12, 438, row_height - 63)
			for parts, caption in ((question_parts, name), (answer_parts, f'{name}   \u00b7   {odor}')):
				parts.extend([panel, f'<text x="{x + 235.0}" y="{y + row_height - 14}" text-anchor="middle" '
					f'font-family="Arial,sans-serif" font-size="26" fill="#213547">{xml.sax.saxutils.escape(caption)}</text>'])
		save(SIGNALS / question, 'Compare the odorant structures', 940, height, question_parts)
		save(SIGNALS / answer, 'Odorants and their associated odors', 940, height, answer_parts)


def reception() -> None:
	receptor_figures.steroid_overview(SIGNALS)
	receptor_figures.steroid_pathway(SIGNALS)
	receptor_figures.aromatase(SIGNALS)
	receptor_figures.recording_trenbolone(SIGNALS)


def archived_trenbolone() -> None:
	"""Draw the unplaced teaching card with explicit ring-junction H atoms and local CIP labels."""
	entry = CATALOG['trenbolone-acetate']
	smiles = entry['junction_h_smiles']
	if Chem.MolToSmiles(Chem.MolFromSmiles(smiles)) != Chem.MolToSmiles(Chem.MolFromSmiles(entry['smiles'])):
		raise ValueError('The explicit-H trenbolone acetate must match PubChem CID 66359.')
	# Keep the Ferrum atom order, including the two visible hydrogens.
	graph = Chem.MolFromSmiles(smiles.replace('[H]', '[1H]'))
	centers = dict(Chem.FindMolChiralCenters(graph, useLegacyImplementation=False))
	offsets = {4: (8, 7), 7: (-17, -22), 9: (-20, -9), 23: (-28, 4)}
	if centers != dict.fromkeys(offsets, 'S'):
		raise ValueError('Check the four trenbolone acetate CIP labels against their atoms.')
	doc = etree.fromstring(ferrum.smiles_cdml(smiles, direction=(18, 4)).encode())
	doc.insert(0, etree.Element(ferrum.CDML + 'standard', line_width='2.3', font_size='15', bond_width='7',
		wedge_width='9'))
	atoms = list(doc.iter(ferrum.CDML + 'atom'))
	for atom in atoms:
		if atom.get('name') == 'O':
			etree.SubElement(atom, ferrum.CDML + 'font', color='#a31e24')
	for index, (dx, dy) in offsets.items():
		point = atoms[index].find(ferrum.CDML + 'point')
		mark = etree.SubElement(doc, ferrum.CDML + 'text', id=f'cip-{index}')
		etree.SubElement(mark, ferrum.CDML + 'font', size='12', color='#27475b')
		etree.SubElement(mark, ferrum.CDML + 'point', x=str(float(point.get('x')) + dx), y=str(float(point.get('y')) + dy))
		etree.SubElement(mark, ferrum.CDML + 'ftext').text = f'({centers[index]})'
	panel = ferrum.render(etree.tostring(doc, encoding='unicode'), skeletal=True)
	version = subprocess.check_output([ferrum.CLI, '--version'], text=True).strip()
	save(SIGNALS / 'steroid-19-trenbolone-acetate.drawn.svg', 'Trenbolone acetate structure', 760, 500, [
		f'<metadata>{version}. PubChem CID 66359, {entry["source"]}. Isomeric SMILES {entry["smiles"]}.</metadata>',
		'<rect x="40" y="30" width="680" height="420" rx="16" fill="#f5f8fa" stroke="#96adbc" stroke-width="1.5"/>',
		ferrum.panel(panel, 60, 87, 640, 300),
		f'<g font-weight="700">{label(380, 385, "Trenbolone acetate", 20, "#20364b")}</g>',
	], 'Four fused rings carry a ketone and an acetate ester. All four stereocenters are labeled S. '
		'One ring-junction hydrogen projects forward on a solid wedge and the other back on a hashed wedge.')


def eicosanoids() -> None:
	receptor_figures.eicosanoids(SIGNALS)


if __name__ == '__main__':
	quiz()
	steroids()
	fatty_acids()
	triglycerides()
	phospholipid()
