"""Draw LECT12D's direct-repeat recombination figure from conserved material."""

import math
import pathlib

import svg_tools.annotations
from genetics.LECT12.djot.lect12d_topology_recipes import gene_card_palette
from svg_tools import chromosome_topology as topology
from svg_tools import chromosomes, drawing, parts


WIDTH = 28
INK = '#344651'
REGIONS = ((0, 'left-flank'), (.18, 'left-repeat'), (.30, 'intervening'),
	(.70, 'right-repeat'), (.82, 'right-flank'))
PALETTE = {('direct-repeat', region): color for (_, region), color in zip(REGIONS,
	('#666666', '#a719db', '#ff6e1a', '#076dad', '#666666'), strict=True)}
GENES = {'A': .329, 'B': .362, 'Y': .615, 'Z': .672}
FOLDS = (
	('M326 278 C400 278 450 325 450 420 C450 510 390 548 300 548 '
		'C200 548 175 520 175 475 C175 420 200 385 244 385'),
	('M326 313 C365 313 415 340 415 420 C415 485 375 513 300 513 '
		'C230 513 210 500 210 475 C210 445 225 420 244 420'),
)


#============================================
def products(original: topology.Chromatid) -> tuple[topology.Chromatid, topology.Chromatid]:
	"""Exchange between directly oriented repeat midpoints."""
	left, remainder = topology.split(original, .24)
	ring, right = topology.split(remainder, (.76-.24)/(1-.24))
	return topology.join(left, right), ring


#============================================
def label(x: float, y: float, value: str, size: float = 25) -> str:
	"""Write a compact figure label."""
	return drawing.text(x, y, value, size=size, color=INK)


#============================================
def rendered_path(name: str, model: topology.Chromatid, geometry: str) -> parts.SvgPart:
	"""Paint a source-material model along its authored path."""
	return chromosomes.render_path(name, model, geometry, width=WIDTH,
		palette=PALETTE, gene_palette=gene_card_palette(model), texture=False)


#============================================
def continuation(x: float, y: float, direction: int) -> str:
	"""Show that the pictured sequence window continues beyond its cut ends."""
	points = [(x-5*direction, y-9), (x+5*direction, y), (x-5*direction, y+9)]
	return svg_tools.annotations.connector(points, kind='callout', stroke_width=1.7).fragment


#============================================
def build(output_path: pathlib.Path) -> None:
	"""Render the paired direct-repeat sequence without asserting a replication stage."""
	material = topology.chromosome('direct-repeat', length=100, genes=GENES, regions=REGIONS)
	# The source pictures an internal sequence window rather than chromosome termini.
	original = topology.Chromatid(material.id, material.spans, ('break', 'break'))
	copies = (original, topology.copy(original, 'direct-repeat-second'))
	products_by_copy = tuple(products(copy) for copy in copies)
	all_products = tuple(product for pair in products_by_copy for product in pair)
	topology.validate_conservation(copies, all_products)

	start = []
	clips = [
		'<clipPath id="fold-in-clip"><rect width="330.5" height="630"/></clipPath>',
		'<clipPath id="fold-out-clip"><rect x="239.5" width="760.5" height="630"/></clipPath>',
	]
	folded = []
	overpass = []
	deletions = []
	rings = []
	for index, (copy, (deletion, ring)) in enumerate(zip(copies, products_by_copy, strict=True), start=1):
		offset = (index-1)*35
		direction = 1 if index == 1 else -1
		if tuple(gene.allele for gene in topology.project_genes(ring)) != tuple(GENES):
			raise ValueError('Direct-repeat ring must retain A, B, Y, and Z in source order')

		y = 117+offset
		part = rendered_path(f'initial-{index}', copy, f'M40 {y} H610')
		start.extend((part.fragment, continuation(40, y, direction),
			continuation(610, y, direction), label(325, y+5, '...', 22)))

		incoming, remainder = topology.split(copy, .30)
		loop, outgoing = topology.split(remainder, (.70-.30)/(1-.30))
		y_in, y_out = 278+offset, 385+offset
		fold = rendered_path(f'fold-loop-{index}', loop, FOLDS[index-1])
		clip_id = f'fold-loop-clip-{index}'
		clip_geometry = (f'M0 0 H1000 V630 H0 Z M0 {y_in-15} H330 V{y_in+15} H0 Z '
			'M240 367 H1000 V438 H240 Z')
		clips.append(f'<clipPath id="{clip_id}"><path clip-rule="evenodd" d="{clip_geometry}"/></clipPath>')
		folded.extend((f'<g clip-path="url(#{clip_id})">', fold.fragment, '</g>',
			'<g clip-path="url(#fold-in-clip)">',
			rendered_path(f'fold-in-{index}', incoming, f'M65 {y_in} H334').fragment, '</g>',
			label(300, 553-offset, '...', 22), continuation(65, y_in, direction)))
		overpass.extend(('<g clip-path="url(#fold-out-clip)">',
			rendered_path(f'fold-out-{index}', outgoing, f'M236 {y_out} H512').fragment, '</g>',
			continuation(512, y_out, direction)))

		y_deletion = 220+offset
		x_end = 690+570*deletion.length/copy.length
		deletions.extend((
			rendered_path(f'deletion-{index}', deletion, f'M690 {y_deletion} H{x_end}').fragment,
			continuation(690, y_deletion, direction), continuation(x_end, y_deletion, direction),
		))

		radius = 108-offset
		closed = chromosomes.render_ring(f'ring-{index}', ring, center=(810, 453), width=WIDTH,
			scale=math.tau*radius/ring.length, palette=PALETTE, gene_palette=gene_card_palette(ring),
			texture=False)
		rings.extend((closed.fragment, label(810, 453+radius+5, '...', 22)))

	body = [
		'<defs>', *clips, '</defs>',
		'<g id="initial">', *start, label(325, 36, 'Repeated DNA sequences with'),
		label(325, 65, 'same (direct) orientation.'),
		drawing.line(205, 77, 177, 101, color=INK, width=1.8),
		drawing.line(447, 77, 473, 101, color=INK, width=1.8), '</g>',
		svg_tools.annotations.connector([(300, 184), (300, 237)], head_size=17).fragment,
		'<g id="folded">', *folded, '<g id="outgoing-overpass">', *overpass, '</g>',
		'<path id="exchange-x" d="M267 338 L288 359 M288 338 L267 359" fill="none" '
			'stroke="#20252B" stroke-width="3"/>', '</g>',
		svg_tools.annotations.connector([(545, 338), (650, 252)], head_size=17).fragment,
		svg_tools.annotations.connector([(545, 484), (658, 461)], head_size=17).fragment,
		'<g id="deletion">', *deletions, label(825, 301, 'Deletion', 27), '</g>',
		'<g id="acentric-ring">', *rings, label(810, 608, 'Acentric ring fragment (lost)'), '</g>',
	]
	drawing.write_svg(output_path, 1000, 630, 'Direct-repeat recombination',
		'Two parallel ribbons have directly oriented purple and blue repeats around A B ... Y Z. '
		'The ribbons fold so the repeats can exchange at the X. The outgoing arms pass over the '
		'right bends. The shorter deletion product joins purple to blue. The closed acentric ring '
		'retains A B ... Y Z, with blue joined to purple. Chevrons show continuation beyond the '
		'sequence window. The paired ribbons have no specified molecular or replication state.',
		''.join(body))
