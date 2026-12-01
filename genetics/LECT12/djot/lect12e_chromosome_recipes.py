#!/usr/bin/env python3
"""Rebuild LECT12E chromosome schematics with the shared v2 chromosome family.

Run with source source_me.sh && python3 genetics/LECT12/djot/lect12e_chromosome_recipes.py.
Crossover source centerlines, all repeat blocks, labels, overlap order and
reciprocal ancestry tails are retained from the original instructor schematic.
Unmeasured chromosome lengths; molecular gene tracks and empirical assets stay separate.
"""

import math
import pathlib
import subprocess

import svgpathtools
from genetics.LECT12.djot import lect12e_opsin_recipes
from svg_tools import chromosome_topology as topology
from svg_tools import annotations, chromosomes, drawing, parts

REPO_ROOT = pathlib.Path(subprocess.check_output(
	['git', 'rev-parse', '--show-toplevel'], text=True).strip())
ASSETS = REPO_ROOT / 'genetics/LECT12/djot/assets/lect12e-chromo_alter_2-duplications'
FONT = 'Atkinson Hyperlegible Next'
INK = '#213547'
LEADER = '#526879'
REPEAT_COLOR = '#995819'
REPEAT_LENGTH = 40
CHROMATID_WIDTH = 25


#============================================
def _shoulder(x: float, y: float, neck: float) -> str:
	"""Give each sister an authored path into and out of the shared centromere."""
	return (f'M{x} {y} C{x+30} {y} {x+52} {neck} {x+80} {neck} '
		f'S{x+130} {y} {x+160} {y}')


#============================================
def crossover() -> None:
	"""Show the source's tandem-repeat products from conserved chromatids."""
	upper_end = _shoulder(40, 180, 160) + ' C221 180 230 200 251 220'
	lower_end = _shoulder(0, 260, 280) + ' H200 C221 260 230 240 251 220'
	first_cut = svgpathtools.parse_path(upper_end).length()
	second_cut = first_cut + REPEAT_LENGTH
	length = first_cut + 120
	half_repeat = REPEAT_LENGTH / 2
	centromere = svgpathtools.parse_path(_shoulder(0, 180, 160))[0].length()
	regions = ((0, 'proximal'), ((first_cut-half_repeat)/length, 'L'),
		((first_cut+half_repeat)/length, 'R'), ((second_cut+half_repeat)/length, 'distal'))
	blue = topology.chromosome('blue', length=length, centromere=centromere/length,
		regions=regions)
	violet = topology.homolog(blue, 'violet')
	blue_pair, violet_pair = topology.replicate(blue), topology.replicate(violet)
	inputs = (blue_pair.first, blue_pair.second, violet_pair.first, violet_pair.second)
	blue_left, blue_right = topology.split(inputs[1], first_cut/length)
	violet_left, violet_right = topology.split(inputs[2], second_cut/length)
	single = topology.join(blue_left, violet_right)
	triple = topology.join(violet_left, blue_right)
	products = (inputs[0], single, triple, inputs[3])
	topology.validate_conservation(inputs, products)
	copy_lengths = tuple(sum(region.stop-region.start for region in topology.project_regions(model)
		if region.region_id in ('L', 'R')) for model in products)
	if any(not math.isclose(observed, count*REPEAT_LENGTH)
		for observed, count in zip(copy_lengths, (2, 1, 3, 2))) or any(
		len(topology.project_centromeres(model)) != 1 for model in products):
		raise ValueError('Expected 2, 1, 3, and 2 copies with one centromere per product')
	palette = {(source, region): REPEAT_COLOR if region in ('L', 'R') else color
		for source, color in (('blue', '#287caf'), ('violet', '#6076b2'))
		for _, region in regions}
	body: list[str] = []

	def pose(name: str, model: topology.Chromatid, path_d: str, *, attached: bool = False,
		hybrid_callout: tuple[float, float] | None = None) -> parts.SvgPart:
		curve = svgpathtools.parse_path(path_d)
		part = chromosomes.render_path(f'c53-{name}', model,
			f'{path_d} H{curve.end.real + model.length-curve.length():.9f}',
			width=CHROMATID_WIDTH, palette=palette, texture=False,
			draw_centromeres=not attached)
		body.append(part.fragment)
		regions = topology.project_regions(model)
		for index, (left, right) in enumerate(zip(regions, regions[1:]), start=1):
			if (left.region_id, right.region_id) != ('L', 'R') or left.source_id != right.source_id:
				continue
			x, y = part.anchors[f'boundary_{index}']
			tangent = curve.unit_tangent(curve.ilength(left.stop)) if left.stop < curve.length() else 1
			delta = 1j * tangent * (CHROMATID_WIDTH/2 - 1)
			body.append(drawing.line(x-delta.real, y-delta.imag, x+delta.real, y+delta.imag,
				color='#56330f', width=1.7))
		hybrid = []
		for index, region in enumerate(regions):
			if region.region_id not in ('L', 'R'):
				continue
			if math.isclose(region.stop-region.start, REPEAT_LENGTH):
				x, y = part.anchors[f'segment_{index}']
				body.append(drawing.text(x, y+8, region.region_id, size=22,
					color='#ffffff', font=FONT))
			else:
				hybrid.append((index, region.region_id))
		if hybrid:
			(_, first), (second_index, second) = hybrid
			x, y = part.anchors[f'boundary_{second_index}']
			label_x, label_y = (x, y-19) if hybrid_callout is None else hybrid_callout
			if hybrid_callout is not None:
				target_x, target_y = part.anchors[f'segment_{second_index}']
				leader_y = label_y+4 if label_y < y else label_y-20
				body.append(drawing.line(label_x, leader_y, target_x, target_y,
					color=LEADER, width=1.8))
			body.append(drawing.text(label_x, label_y, f'{first}/{second}', size=22, color=INK, font=FONT))
		return part

	def belt(name: str, first: parts.SvgPart, second: parts.SvgPart) -> None:
		first_x, first_y = first.anchors['centromere']
		second_x, second_y = second.anchors['centromere']
		if not math.isclose(first_x, second_x, abs_tol=.01):
			raise ValueError('Sister poses must share one centromere belt')
		part = chromosomes.centromere_part(f'c53-{name}', thickness=CHROMATID_WIDTH,
			across=abs(first_y-second_y)+CHROMATID_WIDTH*1.3)
		body.append(parts.transform(part, x=(first_x+second_x)/2, y=(first_y+second_y)/2).fragment)

	def pairing(stage: str, upper_x: float, lower_x: float) -> list[parts.SvgPart]:
		paths = (_shoulder(upper_x, 110, 130), _shoulder(upper_x, 180, 160),
			_shoulder(lower_x, 260, 280), _shoulder(lower_x, 330, 310))
		chromatids = [pose(f'{stage}-{index}', model, centerline, attached=True)
			for index, (model, centerline)
			in enumerate(zip(inputs, paths))]
		belt(f'{stage}-blue', *chromatids[:2])
		belt(f'{stage}-violet', *chromatids[2:])
		return chromatids

	for x, value in ((20, '(A) Normal pairing'), (394, '(B) Mispairing'),
		(790, '(C) Unequal crossing over'), (1210, '(D) Result of crossover')):
		body.append(f'<text x="{x}" y="38" font-size="27" text-anchor="start" '
			f'fill="{INK}" font-family="{FONT}" font-weight="bold">{value}</text>')
	normal = pairing('normal', 24, 24)
	body.append(drawing.text(198, 402, 'Tandem duplication', size=25, color=INK, font=FONT))
	for index in (1, 2):
		x, y = normal[-1].anchors[f'segment_{index}']
		body.append(drawing.line(178, 374, x, y+CHROMATID_WIDTH/2, color=LEADER, width=2))
	pairing('mispaired', 437, 397)
	exchange_start = len(body)
	upper_outer = pose('exchange-upper-outer', inputs[0], _shoulder(40, 110, 130), attached=True)
	lower_outer = pose('exchange-lower-outer', inputs[3], _shoulder(0, 330, 310), attached=True)
	upper_inner = pose('exchange-single', single, upper_end+' C272 240 281 260 302 260',
		attached=True, hybrid_callout=(274, 297))
	lower_inner = pose('exchange-triple', triple, lower_end+' C272 200 281 180 302 180',
		attached=True, hybrid_callout=(246, 151))
	belt('exchange-blue', upper_outer, upper_inner)
	belt('exchange-violet', lower_inner, lower_outer)
	body[exchange_start:] = [f'<g transform="translate(795 0)">{"".join(body[exchange_start:])}</g>']
	for x in (740, 1147):
		body.append(f'<path d="M{x} 220 h37 m-12 -9 l12 9 -12 9" fill="none" '
			f'stroke="{INK}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>')
	for index, (model, label) in enumerate(zip(products,
		('Duplication', 'Single copy', 'Triplication', 'Duplication'))):
		y = 95+90*index
		pose(f'product-{index}', model, f'M1215 {y} h1')
		body.append(drawing.text(1375, y+42, label, size=25, color=INK, font=FONT))
	drawing.write_svg(ASSETS / 'unequal_tandem_crossover.drawn.svg', 1635, 430,
		'Unequal crossing over expands or contracts a tandem duplication',
		'Two homologs each have two sister chromatids. The inner nonsister chromatids cross '
		'over inside misaligned repeats. L and R label intact repeats; L/R and R/L each label '
		'one recombinant repeat. From top to bottom, products have two, one, three, and two '
		'repeat copies.', ''.join(body))


#============================================
def copy_number() -> None:
	"""Duplicate a labeled locus and render both copies with native gene cards."""
	letters = 'ABCDE'
	edges = (0, 86, 172, 246, 316, 402)
	length = edges[-1]
	c_start, c_end = edges[2:4]
	before = topology.chromosome('cnv-source', length=length, centromere=edges[1]/length,
		regions=tuple((start/length, gene) for start, gene in zip(edges[:-1], letters, strict=True)),
		genes={gene: (start+stop)/(2*length)
			for gene, start, stop in zip(letters, edges[:-1], edges[1:], strict=True)})
	prefix, tail = topology.split(before, c_end/length)
	_, c = topology.split(prefix, c_start/c_end)
	after = topology.join(prefix, topology.copy(c, 'duplicated-c'), tail)
	if ''.join(gene.allele for gene in topology.project_genes(after)) != 'ABCCDE':
		raise ValueError('Copy-number duplication must add exactly one C to ABCDE')
	if len(topology.project_centromeres(after)) != 1:
		raise ValueError('Copy-number duplication must retain one source centromere')
	copied_color = '#A719DB'
	palette = {(before.id, gene): '#A5B1BD' for gene in letters}
	cards = {(before.id, gene): copied_color if gene == 'C' else '#FFFFFF' for gene in letters}
	width = 52
	top = 103
	before_x, after_x = 107, 373
	body: list[str] = []
	for stage, model, x in (('Before', before, before_x), ('After', after, after_x)):
		body.append(drawing.text(x, 41, stage, size=30, color=INK, font=FONT))
		body.append(drawing.text(x, 74, 'duplication', size=30, color=INK, font=FONT))
		part = chromosomes.render_path(f'cnv-{stage.lower()}', model,
			f'M{x} {top} v{model.length}', width=width, palette=palette, gene_palette=cards,
			marker_size=(24, 75), texture=False)
		body.append(part.fragment)
	original_y = top + (c_start+c_end)/2
	for gene in topology.project_genes(after):
		if gene.allele == 'C':
			body.append(annotations.connector(
				[(before_x+width/2+9, original_y), (after_x-width/2-9, top+gene.position)],
				color=copied_color, stroke_width=2.5, head_size=14).fragment)
	body.append(drawing.text((before_x+after_x)/2, original_y-19, 'Copied interval',
		size=24, color=copied_color, font=FONT))
	drawing.write_svg(ASSETS / 'copy_number_interval.drawn.svg', 480, 601,
		'Copy number interval', 'The chromosome with loci A, B, C, D, E gains a second C '
		'beside the first and retains its centromere between A and B. Purple gene cards and '
		'arrows trace the original C to both copies. Locus spacing and chromosome length are schematic.',
		''.join(body))


OPSIN_TRACKS = REPO_ROOT / 'genetics/LECT12/djot/source_artwork/lect12e/opsin_tracks.drawn.svg'


#============================================
def opsin_arrays() -> None:
	"""Restore source image004 X context without changing molecular array geometry."""
	# Purple/tan boundaries traced on source y=55, x=330..809; neck center x=619.
	# These are source illustration bands, not named or measured human cytobands.
	boundaries = (330, 333, 340, 351, 381, 409, 434, 449, 466, 470, 480,
		487, 523, 527, 545, 581, 590, 619, 637, 649, 663, 675, 688,
		710, 713, 733, 757, 765, 809)
	purple_starts = (333, 351, 409, 449, 470, 487, 527, 581, 637, 663,
		688, 713, 757)
	length = boundaries[-1]-boundaries[0]
	regions = tuple(((start-boundaries[0])/length, f'band-{start}')
		for start in boundaries[:-1])
	model = topology.chromosome('X', length=length,
		centromere=(619-boundaries[0])/length, regions=regions)
	palette = {('X', f'band-{start}'): '#776098' if start in purple_starts else '#EDCF90'
		for start in boundaries[:-1]}
	part = chromosomes.render_path('opsin-source-x', model, f'M280 54 h{length}',
		width=42, palette=palette, texture=False)
	chromosome_x, chromosome_y = part.anchors['start']
	body = [part.fragment,
		drawing.text(247, 65, 'X', size=32, color=INK, font=FONT),
		f'<path d="M{chromosome_x} {chromosome_y+24} V96 L32 172 V249 H20 '
		f'M{chromosome_x} 96 L968 172 V249 H947" fill="none" stroke="{LEADER}" '
		'stroke-width="2" stroke-linejoin="round"/>']
	unit = 180
	red = topology.chromosome('red-opsin', length=unit, genes={'r': 70/unit})
	green = topology.chromosome('green-opsin', length=unit, genes={'g': 70/unit})
	for count in (1, 2, 3):
		array = topology.join(topology.copy(red, f'array-{count}-red'),
			*(topology.copy(green, f'array-{count}-green-{index+1}') for index in range(count)))
		genes = topology.project_genes(array)
		if (tuple(gene.allele for gene in genes) != ('r',)+('g',)*count
			or len({gene.copy_id for gene in genes}) != count+1):
			raise ValueError('Expected one red opsin followed by distinct green opsin copies')
	# The molecular arrays are source-authored teaching material; retain their geometry.
	body.append(
		f'<g transform="translate(0 180)">{OPSIN_TRACKS.read_text()}</g>'
	)
	drawing.write_svg(ASSETS / 'opsin_arrays.drawn.svg', 1000, 680,
		'Red and green pigment gene arrays on the X chromosome',
		'Source image004: banded whole X chromosome with source neck and left-tip locus '
		'leaders to an expanded molecular region. One r gene followed by one, two, or three '
		'g genes; original molecular gene tracks unchanged. Whole chromosome source bands '
		'are illustration identities, not measured cytoband data. Expansion is not to scale.', ''.join(body))


#============================================
def main() -> None:
	"""Regenerate the whole-chromosome figures and opsin locus schematics."""
	copy_number()
	crossover()
	opsin_arrays()
	lect12e_opsin_recipes.build(ASSETS)


if __name__ == '__main__':
	main()
