"""Draw the opsin loci for the two unequal crossing-over examples."""

from pathlib import Path

from svg_tools import annotations, chromosomes, drawing
from svg_tools import chromosome_topology as topology


INK = '#213547'
MUTED = '#465C6F'
OPSIN_CARDS = {'r': '#D40000', 'g': '#007A00', 'g/r': '#FFAB1A', 'r/g': '#FFAB1A'}
ARRAY_ONE = '#C3B5D7'
ARRAY_TWO = '#A6BCCE'
GENE_START = 44
GENE_LENGTH = 78
GENE_STEP = 116


#============================================
def _label(x: float, y: float, value: str, size: float = 24, color: str = INK) -> str:
	return drawing.text(x, y, value, size=size, color=color, anchor='start')


#============================================
def _array(name: str, *alleles: str) -> topology.Chromatid:
	"""Model a window of the X-chromosome locus with one card per gene."""
	starts = [(0, 'flank')]
	genes = []
	for index, allele in enumerate(alleles):
		start = GENE_START + index * GENE_STEP
		middle = start + GENE_LENGTH / 2
		first, _, last = allele.partition('/')
		starts.append((start, first))
		if last:
			starts.append((middle, last))
		starts.append((start + GENE_LENGTH, 'flank'))
		genes.append(topology.Gene(f'opsin-{index+1}', middle, allele))
	length = starts[-1][0] + 104
	stops = [start for start, _ in starts[1:]] + [length]
	regions = tuple(topology.Region(region, start, stop)
		for (start, region), stop in zip(starts, stops, strict=True))
	locus = topology.SourceMaterial(name, length, regions, tuple(genes), ())
	span = topology.Span(locus, name, 0, length)
	return topology.Chromatid(name, (span,), ('break', 'break'))


#============================================
def _draw_array(name: str, model: topology.Chromatid, x: float, y: float,
	flanks: dict[str, str], width: float) -> str:
	colors = {(region.source_id, region.region_id): flanks[region.source_id]
		for region in topology.project_regions(model)}
	cards = {(gene.source_id, gene.locus_id): OPSIN_CARDS[gene.allele]
		for gene in topology.project_genes(model)}
	return chromosomes.render_path(name, model, f'M{x} {y} h{model.length}',
		width=width, palette=colors, gene_palette=cards, texture=False).fragment


#============================================
def between_genes(output: Path) -> None:
	"""Exchange flanks at offset positions to lose and gain one green opsin."""
	upper = _array('upper', 'r', 'g')
	lower = _array('lower', 'r', 'g')
	cut = GENE_START + (GENE_LENGTH + GENE_STEP) / 2
	upper_left, upper_right = topology.split(upper, cut / upper.length)
	lower_left, lower_right = topology.split(lower, (cut + GENE_STEP) / lower.length)
	loss = topology.join(upper_left, lower_right)
	gain = topology.join(lower_left, upper_right)
	topology.validate_conservation((upper, lower), (loss, gain))
	products = tuple(tuple(gene.allele for gene in topology.project_genes(model))
		for model in (loss, gain))
	if products != (('r',), ('r', 'g', 'g')):
		raise ValueError('Between-gene exchange must delete and duplicate the green opsin')

	left = 34
	right = left + GENE_STEP
	exchange_x = right + cut
	flanks = {'upper': ARRAY_ONE, 'lower': ARRAY_TWO}
	body = [
		_label(34, 40, 'Misaligned opsin arrays', 29),
		_draw_array('upper-parent', upper, right, 90, flanks, 42),
		_draw_array('lower-parent', lower, left, 150, flanks, 42),
		drawing.line(exchange_x, 58, exchange_x, 182, color=INK, width=3, dash='5 5'),
		annotations.connector([(exchange_x, 194), (exchange_x, 239)],
			color=INK, stroke_width=3, head_size=14).fragment,
		_label(exchange_x + 21, 222, 'Crossover between genes', 24),
		_draw_array('green-loss', loss, right, 281, flanks, 42),
		_label(right + loss.length + 14, 290, 'Green copy lost', 25),
		_draw_array('green-gain', gain, left, 351, flanks, 42),
		_label(left + gain.length + 16, 345, 'Extra green', 25),
		_label(left + gain.length + 16, 373, 'copy', 25),
		_label(34, 426, 'Unequal crossing over in the region of homology between', 22, MUTED),
		_label(34, 453, 'the genes results in deletion or duplication of the', 22, MUTED),
		_label(34, 480, 'green-opsin gene.', 22, MUTED),
	]
	drawing.write_svg(output, 662, 500, 'Unequal crossing over between opsin genes',
		'Two X-chromosome locus windows each carry red and green opsin. The misaligned '
		'windows exchange distal DNA between genes. One product has r alone and the '
		'other has r, g, g. Red and green cards mark the genes. The lavender and '
		'blue-gray chromosome bodies distinguish the source arrays.',
		''.join(body))


#============================================
def hybrid_outcomes(output: Path) -> None:
	"""Compare green-to-red and red-to-green hybrids from the source case study."""
	body = [
		_label(38, 55, 'Unequal crossing-over within the opsin genes results in chimeric', 28),
		_label(38, 90, 'genes and defects in either green or red perception.', 28),
		_label(38, 137, 'r = red opsin', 23, MUTED),
		_label(215, 137, 'g = green opsin', 23, MUTED),
		_label(420, 137, 'g/r and r/g = hybrid genes', 23, MUTED),
		_label(38, 205, '(A) Defects in green vision', 26),
		_label(38, 240, 'R\u207A G\u207B', 29),
		_label(38, 315, '(B) Defects in red vision', 26),
		_label(38, 350, 'R\u207B G\u207A', 29),
	]
	for name, y, alleles in (
		('green-vision', 213, ('r', 'g/r')),
		('red-vision-two', 323, ('r/g', 'g')),
		('red-vision-three', 399, ('r/g', 'g', 'g')),
	):
		model = _array(name, *alleles)
		body.append(_draw_array(name, model, 367, y, {name: ARRAY_ONE}, 58))
	body.extend((
		_label(38, 481, 'FIGURE 8.18 Genetic basis of absent or impaired red\u2013green color vision.',
			22, MUTED),
		_label(38, 510, '(A) Defects in green vision. (B) Defects in red vision.', 22, MUTED),
	))
	drawing.write_svg(output, 918, 535, 'Opsin hybrid genes and impaired color vision',
		'Example A has an intact red opsin and a green-to-red hybrid. The two examples '
		'in B have a red-to-green hybrid followed by one or two intact green opsins. '
		'Each amber card represents one hybrid gene. Its g/r or r/g label gives the '
		'order of the green and red portions.',
		''.join(body))


#============================================
def build(assets: Path) -> None:
	"""Write both native SVG figures used by LECT12E."""
	between_genes(assets / 'opsin_unequal_crossover.drawn.svg')
	hybrid_outcomes(assets / 'opsin_hybrid_vision_outcomes.drawn.svg')
