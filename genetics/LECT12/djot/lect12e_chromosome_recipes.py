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
from svg_tools import chromosome_topology as topology
from svg_tools import chromosomes, drawing, parts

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
		label_repeats: bool = False) -> parts.SvgPart:
		curve = svgpathtools.parse_path(path_d)
		part = chromosomes.render_path(f'c53-{name}', model,
			f'{path_d} H{curve.end.real + model.length-curve.length():.9f}',
			width=CHROMATID_WIDTH, palette=palette, texture=False,
			draw_centromeres=not attached)
		body.append(part.fragment)
		for index, (left, right) in enumerate(zip(topology.project_regions(model),
			topology.project_regions(model)[1:]), start=1):
			if (left.region_id, right.region_id) != ('L', 'R') or left.source_id != right.source_id:
				continue
			x, y = part.anchors[f'boundary_{index}']
			tangent = curve.unit_tangent(curve.ilength(left.stop)) if left.stop < curve.length() else 1
			delta = 1j * tangent * (CHROMATID_WIDTH/2 - 1)
			body.append(drawing.line(x-delta.real, y-delta.imag, x+delta.real, y+delta.imag,
				color='#56330f', width=1.7))
		if label_repeats:
			for index, region in enumerate(topology.project_regions(model)):
				if region.region_id in ('L', 'R'):
					x, y = part.anchors[f'segment_{index}']
					body.append(drawing.text(x, y+8, region.region_id, size=22,
						color='#ffffff', font=FONT))
		return part

	def belt(name: str, first: parts.SvgPart, second: parts.SvgPart) -> None:
		first_x, first_y = first.anchors['centromere']
		second_x, second_y = second.anchors['centromere']
		if not math.isclose(first_x, second_x, abs_tol=.01):
			raise ValueError('Sister poses must share one centromere belt')
		part = chromosomes.centromere_part(f'c53-{name}', thickness=CHROMATID_WIDTH,
			across=abs(first_y-second_y)+CHROMATID_WIDTH*1.3)
		body.append(parts.transform(part, x=(first_x+second_x)/2, y=(first_y+second_y)/2).fragment)

	def pairing(stage: str, upper_x: float, lower_x: float, *, label_repeats: bool = False) -> None:
		paths = (_shoulder(upper_x, 110, 130), _shoulder(upper_x, 180, 160),
			_shoulder(lower_x, 260, 280), _shoulder(lower_x, 330, 310))
		chromatids = [pose(f'{stage}-{index}', model, centerline, attached=True,
			label_repeats=label_repeats) for index, (model, centerline)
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
	pairing('mispaired', 437, 397, label_repeats=True)
	exchange_start = len(body)
	upper_outer = pose('exchange-upper-outer', inputs[0], _shoulder(40, 110, 130), attached=True)
	lower_outer = pose('exchange-lower-outer', inputs[3], _shoulder(0, 330, 310), attached=True)
	upper_inner = pose('exchange-single', single, upper_end+' C272 240 281 260 302 260', attached=True)
	lower_inner = pose('exchange-triple', triple, lower_end+' C272 200 281 180 302 180', attached=True)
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
		'over inside misaligned repeats. From top to bottom, products have two, one, three, '
		'and two repeat copies.', ''.join(body))


#============================================
def overview() -> None:
	"""Retain ABCDE|FGH to ABCBCDE|FGH, BC emphasis, and source cut arrows."""
	base = topology.chromosome('overview-source', length=8, centromere=5/8,
		regions=tuple((index/8, label) for index, label in enumerate('ABCDEFGH')))
	left, rest = topology.split(base, 1/8)
	bc, tail = topology.split(rest, 2/7)
	after = topology.join(left, bc, topology.copy(bc, 'duplicated-bc'), tail)
	if ''.join(region.region_id for region in topology.project_regions(after)) != 'ABCBCDEFGH':
		raise ValueError('Duplication overview must insert one B/C copy')
	body: list[str] = []
	for stage, model, y, cuts in (
		('Before', base, 60, (1, 3)), ('After', after, 220, ())):
		body.append(drawing.text(48, y+43, stage, size=32, color='#344651',
			anchor='start', font=FONT))
		palette = {(span.source_id, span.region_id): '#B48CDE' if span.region_id in 'BC'
			else '#D9C9EF' for span in topology.project_regions(model)}
		part = chromosomes.render(f'duplication-{stage.lower()}', model,
			points=((218, y+31), (858, y+31)), width=62, scale=64,
			palette=palette, texture=False)
		body.append(part.fragment)
		for index, region in enumerate(topology.project_regions(model)):
			x, label_y = part.anchors[f'segment_{index}']
			body.append(drawing.text(x, label_y+9, region.region_id, size=25, color=INK, font=FONT))
		for cut in cuts:
			x, _ = part.anchors[f'boundary_{cut}']
			body.append(f'<path d="M {x} {y-32} V {y-12}" stroke="#BD2929" stroke-width="4"/>')
			body.append(f'<path d="M {x-7} {y-15} L {x} {y-3} L {x+7} {y-15} Z" fill="#BD2929"/>')
	drawing.write_svg(ASSETS / 'duplication_overview.drawn.svg', 980, 340,
		'Duplication', 'Source image001: ABCDE, centromere, FGH becomes ABCBCDE, '
		'centromere, FGH. BC remains emphasized; source red cuts at A/B and C/D. '
		'Hollow purple centromere markers and white joins are distinct. '
		'Single chromatids; gene spacing and decorative bands are schematic.', ''.join(body))


#============================================
def copy_number() -> None:
	"""Retain source image020 neck, interval position and length increase."""
	before = topology.chromosome('cnv-source', length=260, centromere=35/260,
		regions=((0, 'A'), (20.25/260, 'B'), (47/260, 'C'), (117.5/260, 'D'), (174/260, 'E')))
	left, c_and_tail = topology.split(before, 47/260)
	c, tail = topology.split(c_and_tail, 70.5/(260-47))
	after = topology.join(left, c, topology.copy(c, 'duplicated-c'), tail)
	if [span.region_id for span in topology.project_regions(after)].count('C') != 2:
		raise ValueError('Copy-number interval must contain two C copies after duplication')
	if len(topology.project_centromeres(after)) != 1:
		raise ValueError('Copy-number duplication must retain one source centromere')
	body: list[str] = []
	for name, stage, model, x in (('before', 'Before duplication', before, 160),
		('after', 'After duplication', after, 610)):
		body.append(drawing.text(x-80, 40, stage, size=27, color='#344651',
			anchor='start', font=FONT))
		palette = {(span.source_id, span.region_id): '#D6C9F0' if span.region_id == 'C'
			else '#E2E2E2' for span in topology.project_regions(model)}
		part = chromosomes.render(f'cnv-{name}', model,
			points=((x+45, 98), (x+45, 98+model.length)), width=45,
			palette=palette, texture=False)
		body.append(part.fragment)
		for index, region in enumerate(topology.project_regions(model)):
			label_x, label_y = part.anchors[f'segment_{index}']
			label_x += 55 if region.region_id == 'B' else 42
			body.append(drawing.line(part.anchors[f'segment_{index}'][0]+CHROMATID_WIDTH/2,
				label_y, label_x-8, label_y, color=LEADER, width=1.5))
			body.append(drawing.text(label_x, label_y+8, region.region_id, size=25,
				color='#344651', anchor='start', font=FONT))
	body.append('<path d="M275 215 L575 215" stroke="#007A00" stroke-width="3" fill="none"/>')
	body.append(drawing.text(300, 195, 'Copied interval', size=22, color='#344651',
		anchor='start', font=FONT))
	drawing.write_svg(ASSETS / 'copy_number_interval.drawn.svg', 900, 460,
		'Copy number interval', 'Source image020: duplicated chromosome interval C; '
		'ABCDE becomes ABCCDE. This preserves the existing lettered teaching abstraction; '
		'letters and lengths are schematic, not measured cytological bands. '
		'The original source neck is retained above B at the same proximal distance in both '
		'chromosomes. Source body lengths 538 and 679 pixels are represented at half scale.', ''.join(body))


OPSIN_TRACKS = '<g font-family="Atkinson Hyperlegible Next" fill="#242334"><g id="array-1"><text x="30" y="82" font-size="25">X chromosome: r + 1 g</text><path d="M35 135 H920" stroke="#655A85" stroke-width="9"/><rect x="100" y="110" width="140" height="50" rx="10" fill="#D40000"/><text x="170" y="145" text-anchor="middle" font-size="29" fill="white">r</text><rect x="280" y="110" width="140" height="50" rx="10" fill="#007A00"/><text x="350" y="145" text-anchor="middle" font-size="29" fill="white">g</text></g><g id="array-2"><text x="30" y="217" font-size="25">X chromosome: r + 2 g</text><path d="M35 270 H920" stroke="#655A85" stroke-width="9"/><rect x="100" y="245" width="140" height="50" rx="10" fill="#D40000"/><text x="170" y="280" text-anchor="middle" font-size="29" fill="white">r</text><rect x="280" y="245" width="140" height="50" rx="10" fill="#007A00"/><text x="350" y="280" text-anchor="middle" font-size="29" fill="white">g</text><rect x="460" y="245" width="140" height="50" rx="10" fill="#007A00"/><text x="530" y="280" text-anchor="middle" font-size="29" fill="white">g</text></g><g id="array-3"><text x="30" y="352" font-size="25">X chromosome: r + 3 g</text><path d="M35 405 H920" stroke="#655A85" stroke-width="9"/><rect x="100" y="380" width="140" height="50" rx="10" fill="#D40000"/><text x="170" y="415" text-anchor="middle" font-size="29" fill="white">r</text><rect x="280" y="380" width="140" height="50" rx="10" fill="#007A00"/><text x="350" y="415" text-anchor="middle" font-size="29" fill="white">g</text><rect x="460" y="380" width="140" height="50" rx="10" fill="#007A00"/><text x="530" y="415" text-anchor="middle" font-size="29" fill="white">g</text><rect x="640" y="380" width="140" height="50" rx="10" fill="#007A00"/><text x="710" y="415" text-anchor="middle" font-size="29" fill="white">g</text></g></g>'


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
	body.append(f'<g transform="translate(0 180)">{OPSIN_TRACKS}</g>')
	drawing.write_svg(ASSETS / 'opsin_arrays.drawn.svg', 1000, 680,
		'Red and green pigment gene arrays on the X chromosome',
		'Source image004: banded whole X chromosome with source neck and left-tip locus '
		'leaders to an expanded molecular region. One r gene followed by one, two, or three '
		'g genes; original molecular gene tracks unchanged. Whole chromosome source bands '
		'are illustration identities, not measured cytoband data. Expansion is not to scale.', ''.join(body))


#============================================
def main() -> None:
	"""Regenerate only whole-chromosome schematic consumers."""
	overview()
	copy_number()
	crossover()
	opsin_arrays()


if __name__ == '__main__':
	main()
