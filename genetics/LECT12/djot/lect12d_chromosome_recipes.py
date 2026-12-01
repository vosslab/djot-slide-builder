#!/usr/bin/env python3
"""Regenerate LECT12D chromosome scenes with the shared chromosome renderer.

Scene backdrops preserve source callouts and phenotype wording. Source evidence is
retained where its chromosome bands cannot be reconstructed. Use the repository bootstrap.
"""
# Standard Library
import base64
import subprocess
import zipfile
from pathlib import Path

# Local repo modules
import lxml.etree
import svg_tools._xml
import svg_tools.chromosome_topology as topology
import svg_tools.drawing
from genetics.LECT12.djot import lect12d_topology_recipes
from genetics.LECT12.djot import lect12d_ring_recipe
from svg_tools import chromosomes

NS = '{http://www.w3.org/2000/svg}'

REPO_ROOT = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
ASSETS = REPO_ROOT / 'genetics/LECT12/djot/assets/lect12d-chromo_alter_1-deletions'
SOURCE_ODP = REPO_ROOT / 'genetics/LECT12/lect12d-chromo_alter_1-deletions.odp'
SOURCE_IMAGES = {
	'image_015.png': 'Pictures/1000000100000297000001F40FF1B515.png',
	'image_006.png': 'Pictures/10000001000000F20000009DE3468877.png',
}

MODELS = {'deletion_overview': [('deletion-before',
																								[('A', '#D9C9EF', 64.0),
																									('B', '#D9C9EF', 64.0),
																									('C', '#D9C9EF', 64.0),
																									('D', '#B48CDE', 64.0),
																									('E', '#D9C9EF', 64.0),
																									('F', '#D9C9EF', 64.0),
																									('G', '#D9C9EF', 64.0),
																									('H', '#D9C9EF', 64.0)],
																								5,
																								62.0,
																								()),
																							('deletion-after',
																								[('A', '#D9C9EF', 64.0),
																									('B', '#D9C9EF', 64.0),
																									('C', '#D9C9EF', 64.0),
																									('E', '#D9C9EF', 64.0),
																									('F', '#D9C9EF', 64.0),
																									('G', '#D9C9EF', 64.0),
																									('H', '#D9C9EF', 64.0)],
																								4,
																								62.0,
																								(3,))],
	'duplication_overview': [('duplication-before',
																											[('A', '#D9C9EF', 64.0),
																												('B', '#B48CDE', 64.0),
																												('C', '#B48CDE', 64.0),
																												('D', '#D9C9EF', 64.0),
																												('E', '#D9C9EF', 64.0),
																												('F', '#D9C9EF', 64.0),
																												('G', '#D9C9EF', 64.0),
																												('H', '#D9C9EF', 64.0)],
																											5,
																											62.0,
																											()),
																										('duplication-after',
																											[('A', '#D9C9EF', 64.0),
																												('B', '#B48CDE', 64.0),
																												('C', '#B48CDE', 64.0),
																												('B', '#B48CDE', 64.0),
																												('C', '#B48CDE', 64.0),
																												('D', '#D9C9EF', 64.0),
																												('E', '#D9C9EF', 64.0),
																												('F', '#D9C9EF', 64.0),
																												('G', '#D9C9EF', 64.0),
																												('H', '#D9C9EF', 64.0)],
																											7,
																											62.0,
																											(3, 5))],
	'inversion_overview': [('inversion-before',
																									[('A', '#D9C9EF', 64.0),
																										('B', '#B48CDE', 64.0),
																										('C', '#B48CDE', 64.0),
																										('D', '#B48CDE', 64.0),
																										('E', '#D9C9EF', 64.0),
																										('F', '#D9C9EF', 64.0),
																										('G', '#D9C9EF', 64.0),
																										('H', '#D9C9EF', 64.0)],
																									5,
																									62.0,
																									()),
																								('inversion-after',
																									[('A', '#D9C9EF', 64.0),
																										('D', '#B48CDE', 64.0),
																										('C', '#B48CDE', 64.0),
																										('B', '#B48CDE', 64.0),
																										('E', '#D9C9EF', 64.0),
																										('F', '#D9C9EF', 64.0),
																										('G', '#D9C9EF', 64.0),
																										('H', '#D9C9EF', 64.0)],
																									5,
																									62.0,
																									(1, 4))],
	'translocation_overview': [('translocation-before-1',
																													[('A', '#B48CDE', 64.0),
																														('B', '#B48CDE', 64.0),
																														('C', '#D9C9EF', 64.0),
																														('D', '#D9C9EF', 64.0),
																														('E', '#D9C9EF', 64.0),
																														('F', '#D9C9EF', 64.0),
																														('G', '#D9C9EF', 64.0),
																														('H', '#D9C9EF', 64.0)],
																													5,
																													62.0,
																													()),
																												('translocation-before-2',
																													[('M', '#77CBDC', 64.0),
																														('N', '#77CBDC', 64.0),
																														('O', '#77CBDC', 64.0),
																														('P', '#C1E7EE', 64.0),
																														('Q', '#C1E7EE', 64.0),
																														('R', '#C1E7EE', 64.0)],
																													5,
																													62.0,
																													()),
																												('translocation-after-1',
																													[('M', '#77CBDC', 64.0),
																														('N', '#77CBDC', 64.0),
																														('O', '#77CBDC', 64.0),
																														('C', '#D9C9EF', 64.0),
																														('D', '#D9C9EF', 64.0),
																														('E', '#D9C9EF', 64.0),
																														('F', '#D9C9EF', 64.0),
																														('G', '#D9C9EF', 64.0),
																														('H', '#D9C9EF', 64.0)],
																													6,
																													62.0,
																													(3,)),
																												('translocation-after-2',
																													[('A', '#B48CDE', 64.0),
																														('B', '#B48CDE', 64.0),
																														('P', '#C1E7EE', 64.0),
																														('Q', '#C1E7EE', 64.0),
																														('R', '#C1E7EE', 64.0)],
																													4,
																													62.0,
																													(2,))],
	'deletion_parent': [('parent-intact',
																						[('', '#B8D9EC', 86.0),
																							('a+', '#E5ADC3', 86.0),
																							('b+', '#B8D5AB', 86.0),
																							('c+', '#CDB49D', 86.0),
																							('d+', '#F1BC8F', 86.0),
																							('e+', '#E7D17F', 86.0),
																							('f+', '#CDB4E6', 86.0)],
																						1,
																						52.0,
																						()),
																					('parent-deleted',
																						[('', '#B8D9EC', 86.0),
																							('a+', '#E5ADC3', 86.0),
																							('b+', '#B8D5AB', 86.0),
																							('f+', '#CDB4E6', 86.0)],
																						1,
																						52.0,
																						())],
	'mutant_tester': [('tester-1',
																				[('', '#B8D9EC', 86.0),
																					('a-', '#E5ADC3', 86.0),
																					('b-', '#B8D5AB', 86.0),
																					('c-', '#CDB49D', 86.0),
																					('d-', '#F1BC8F', 86.0),
																					('e-', '#E7D17F', 86.0),
																					('f-', '#CDB4E6', 86.0)],
																				1,
																				52.0,
																				()),
																			('tester-2',
																				[('', '#B8D9EC', 86.0),
																					('a-', '#E5ADC3', 86.0),
																					('b-', '#B8D5AB', 86.0),
																					('c-', '#CDB49D', 86.0),
																					('d-', '#F1BC8F', 86.0),
																					('e-', '#E7D17F', 86.0),
																					('f-', '#CDB4E6', 86.0)],
																				1,
																				52.0,
																				())],
	'deletion_progeny': [('progeny-wildtype-mutant',
																							[('', '#B8D9EC', 86.0),
																								('a-', '#E5ADC3', 86.0),
																								('b-', '#B8D5AB', 86.0),
																								('c-', '#CDB49D', 86.0),
																								('d-', '#F1BC8F', 86.0),
																								('e-', '#E7D17F', 86.0),
																								('f-', '#CDB4E6', 86.0)],
																							1,
																							52.0,
																							()),
																						('progeny-wildtype-intact',
																							[('', '#B8D9EC', 86.0),
																								('a+', '#E5ADC3', 86.0),
																								('b+', '#B8D5AB', 86.0),
																								('c+', '#CDB49D', 86.0),
																								('d+', '#F1BC8F', 86.0),
																								('e+', '#E7D17F', 86.0),
																								('f+', '#CDB4E6', 86.0)],
																							1,
																							52.0,
																							()),
																						('progeny-deletion-mutant',
																							[('', '#B8D9EC', 86.0),
																								('a-', '#E5ADC3', 86.0),
																								('b-', '#B8D5AB', 86.0),
																								('c-', '#CDB49D', 86.0),
																								('d-', '#F1BC8F', 86.0),
																								('e-', '#E7D17F', 86.0),
																								('f-', '#CDB4E6', 86.0)],
																							1,
																							52.0,
																							()),
																						('progeny-deletion-deleted',
																							[('', '#B8D9EC', 86.0),
																								('a+', '#E5ADC3', 86.0),
																								('b+', '#B8D5AB', 86.0),
																								('f+', '#CDB4E6', 86.0)],
																							1,
																							52.0,
																							())],
	'deletion_testcross_outcomes': [('chromosome-parent-intact',
																																		[('', '#B8D9EC', 58.0),
																																			('a+', '#E5ADC3', 58.0),
																																			('b+', '#B8D5AB', 58.0),
																																			('c+', '#CDB49D', 58.0),
																																			('d+', '#F1BC8F', 58.0),
																																			('e+', '#E7D17F', 58.0),
																																			('f+', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-parent-deleted',
																																		[('', '#B8D9EC', 58.0),
																																			('a+', '#E5ADC3', 58.0),
																																			('b+', '#B8D5AB', 58.0),
																																			('f+', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-tester-upper',
																																		[('', '#B8D9EC', 58.0),
																																			('a-', '#E5ADC3', 58.0),
																																			('b-', '#B8D5AB', 58.0),
																																			('c-', '#CDB49D', 58.0),
																																			('d-', '#F1BC8F', 58.0),
																																			('e-', '#E7D17F', 58.0),
																																			('f-', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-tester-lower',
																																		[('', '#B8D9EC', 58.0),
																																			('a-', '#E5ADC3', 58.0),
																																			('b-', '#B8D5AB', 58.0),
																																			('c-', '#CDB49D', 58.0),
																																			('d-', '#F1BC8F', 58.0),
																																			('e-', '#E7D17F', 58.0),
																																			('f-', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-gamete-intact',
																																		[('', '#B8D9EC', 58.0),
																																			('a+', '#E5ADC3', 58.0),
																																			('b+', '#B8D5AB', 58.0),
																																			('c+', '#CDB49D', 58.0),
																																			('d+', '#F1BC8F', 58.0),
																																			('e+', '#E7D17F', 58.0),
																																			('f+', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-gamete-deleted',
																																		[('', '#B8D9EC', 58.0),
																																			('a+', '#E5ADC3', 58.0),
																																			('b+', '#B8D5AB', 58.0),
																																			('f+', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-gamete-tester',
																																		[('', '#B8D9EC', 58.0),
																																			('a-', '#E5ADC3', 58.0),
																																			('b-', '#B8D5AB', 58.0),
																																			('c-', '#CDB49D', 58.0),
																																			('d-', '#F1BC8F', 58.0),
																																			('e-', '#E7D17F', 58.0),
																																			('f-', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-offspring-wild-tester',
																																		[('', '#B8D9EC', 58.0),
																																			('a-', '#E5ADC3', 58.0),
																																			('b-', '#B8D5AB', 58.0),
																																			('c-', '#CDB49D', 58.0),
																																			('d-', '#F1BC8F', 58.0),
																																			('e-', '#E7D17F', 58.0),
																																			('f-', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-offspring-wild-intact',
																																		[('', '#B8D9EC', 58.0),
																																			('a+', '#E5ADC3', 58.0),
																																			('b+', '#B8D5AB', 58.0),
																																			('c+', '#CDB49D', 58.0),
																																			('d+', '#F1BC8F', 58.0),
																																			('e+', '#E7D17F', 58.0),
																																			('f+', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-offspring-uncovered-tester',
																																		[('', '#B8D9EC', 58.0),
																																			('a-', '#E5ADC3', 58.0),
																																			('b-', '#B8D5AB', 58.0),
																																			('c-', '#CDB49D', 58.0),
																																			('d-', '#F1BC8F', 58.0),
																																			('e-', '#E7D17F', 58.0),
																																			('f-', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		()),
																																	('chromosome-offspring-uncovered-deleted',
																																		[('', '#B8D9EC', 58.0),
																																			('a+', '#E5ADC3', 58.0),
																																			('b+', '#B8D5AB', 58.0),
																																			('f+', '#CDB4E6', 58.0)],
																																		1,
																																		54.0,
																																		())]}

BACKDROP_ROOT = REPO_ROOT / "genetics/LECT12/djot/source_artwork/lect12d"
BACKDROP_PATHS = {
	stem: BACKDROP_ROOT / f"{stem}.drawn.svg"
	for stem in MODELS
}

def _model_from_regions(name: str, regions: list[tuple[str, str, float]],
	centromere: int | None) -> tuple[topology.Chromatid, dict[tuple[str, str], str]]:
	"""Translate the source's labelled rod into immutable shared-model material."""
	length = sum(length for _, _, length in regions)
	starts = []
	position = 0.0
	for index, (label, color, segment_length) in enumerate(regions):
		starts.append((position, f'region-{index}', label, color, segment_length))
		position += segment_length
	source_regions = tuple(topology.Region(region_id, start, start + segment_length)
		for start, region_id, _, _, segment_length in starts)
	genes = tuple(topology.Gene(f'locus-{index}', start + segment_length / 2, label)
		for index, (start, _, label, _, segment_length) in enumerate(starts) if label)
	sites = () if centromere is None else (
		topology.CentromericSite(f'{name}.cen', starts[centromere][0]),)
	source = topology.SourceMaterial(name, length, source_regions, genes, sites)
	model = topology.Chromatid(name, (topology.Span(source, name, 0, length),))
	palette = {(name, region_id): color for _, region_id, _, color, _ in starts}
	return model, palette


def _palette(model: topology.Chromatid,
	sources: dict[str, dict[str, str]]) -> dict[tuple[str, str], str]:
	"""Carry each source's authored region colors into a derived product."""
	return {(span.source.id, region.id): sources[span.source.id][region.id]
		for span in model.spans for region in span.source.regions}


def _gene_palette(model: topology.Chromatid,
	palette: dict[tuple[str, str], str]) -> dict[tuple[str, str], str]:
	"""Fill each allele card from the authored source region that carries it."""
	gene_colors = {}
	for source in {span.source.id: span.source for span in model.spans}.values():
		for gene in source.genes:
			region = next(region for region in source.regions
				if region.start <= gene.position <= region.stop)
			gene_colors[(source.id, gene.locus_id)] = palette[(source.id, region.id)]
	return gene_colors


def _derived_rods() -> dict[str, tuple[topology.Chromatid, dict[tuple[str, str], str]]]:
	"""Build every displayed rearrangement from the source rod it depicts."""
	def source(stem: str, index: int) -> tuple[topology.Chromatid, dict[str, dict[str, str]]]:
		name, regions, centromere, _thickness, _joins = MODELS[stem][index]
		model, palette = _model_from_regions(name, regions, centromere)
		return model, {name: {region_id: color for (source_id, region_id), color in palette.items()
			if source_id == name}}

	def finish(model: topology.Chromatid,
		sources: dict[str, dict[str, str]]) -> tuple[topology.Chromatid, dict[tuple[str, str], str]]:
		if len(topology.project_centromeres(model)) != 1:
			raise ValueError(f'{model.id} must display exactly one centromere')
		return model, _palette(model, sources)

	rods = {}
	before, colors = source('duplication_overview', 0)
	left, rest = topology.split(before, 1 / 8)
	bc, right = topology.split(rest, 2 / 7)
	after = topology.join(left, topology.copy(bc, 'duplication-copy'), bc, right)
	if tuple(gene.allele for gene in topology.project_genes(after)) != tuple('ABCBCDEFGH'):
		raise ValueError('Duplication must retain ABCBCDEFGH source order')
	rods['duplication-before'] = finish(before, colors)
	rods['duplication-after'] = finish(after, colors)

	before, colors = source('inversion_overview', 0)
	left, rest = topology.split(before, 1 / 8)
	bcd, right = topology.split(rest, 3 / 7)
	after = topology.join(left, topology.reverse(bcd), right)
	topology.validate_conservation((before,), (after,))
	if tuple(gene.allele for gene in topology.project_genes(after)) != tuple('ADCBEFGH'):
		raise ValueError('Inversion must retain ADCBEFGH source order')
	rods['inversion-before'] = finish(before, colors)
	rods['inversion-after'] = finish(after, colors)

	first, first_colors = source('translocation_overview', 0)
	second, second_colors = source('translocation_overview', 1)
	colors = first_colors | second_colors
	first_left, first_right = topology.split(first, 2 / 8)
	second_left, second_right = topology.split(second, 3 / 6)
	product_first = topology.join(second_left, first_right)
	product_second = topology.join(first_left, second_right)
	topology.validate_conservation((first, second), (product_first, product_second))
	if (tuple(gene.allele for gene in topology.project_genes(product_first)) != tuple('MNOCDEFGH')
		or tuple(gene.allele for gene in topology.project_genes(product_second)) != tuple('ABPQR')):
		raise ValueError('Reciprocal translocation must exchange the specified termini')
	rods['translocation-before-1'] = finish(first, colors)
	rods['translocation-before-2'] = finish(second, colors)
	rods['translocation-after-1'] = finish(product_first, colors)
	rods['translocation-after-2'] = finish(product_second, colors)

	intact, wild_colors = source('deletion_parent', 0)
	left, rest = topology.split(intact, 3 / 7)
	missing, right = topology.split(rest, 3 / 4)
	deleted = topology.join(left, right)
	topology.validate_conservation((intact,), (deleted, missing))
	if tuple(gene.allele for gene in topology.project_genes(deleted)) != ('a+', 'b+', 'f+'):
		raise ValueError('Deletion must retain the left arm and a+, b+, f+')
	rods['parent-intact'] = finish(intact, wild_colors)
	rods['parent-deleted'] = finish(deleted, wild_colors)

	tester = topology.homolog(intact, 'tester-source', alleles={
		f'locus-{index}': label + '-' for index, label in enumerate('abcdef', 1)})
	tester_colors = {'tester-source': next(iter(wild_colors.values()))}
	if tuple(gene.allele for gene in topology.project_genes(tester)) != tuple(label + '-' for label in 'abcdef'):
		raise ValueError('Tester must retain six recessive alleles')
	rods['tester-1'] = finish(topology.copy(tester, 'tester-1'), tester_colors)
	rods['tester-2'] = finish(topology.copy(tester, 'tester-2'), tester_colors)

	progeny_intact = topology.copy(intact, 'progeny-intact')
	progeny_deleted = topology.copy(deleted, 'progeny-deleted')
	rods.update({
		'progeny-wildtype-mutant': finish(topology.copy(tester, 'progeny-wild-tester'), tester_colors),
		'progeny-wildtype-intact': finish(progeny_intact, wild_colors),
		'progeny-deletion-mutant': finish(topology.copy(tester, 'progeny-deletion-tester'), tester_colors),
		'progeny-deletion-deleted': finish(progeny_deleted, wild_colors),
	})

	parent, parent_colors = source('deletion_testcross_outcomes', 0)
	left, rest = topology.split(parent, 3 / 7)
	missing, deleted = topology.split(rest, 3 / 4)
	deleted = topology.join(left, deleted)
	topology.validate_conservation((parent,), (deleted, missing))
	tester = topology.homolog(parent, 'outcome-tester', alleles={
		f'locus-{index}': label + '-' for index, label in enumerate('abcdef', 1)})
	tester_colors = {'outcome-tester': next(iter(parent_colors.values()))}
	for name, model, colors in (
		('chromosome-parent-intact', parent, parent_colors),
		('chromosome-parent-deleted', deleted, parent_colors),
		('chromosome-tester-upper', topology.copy(tester, 'outcome-tester-upper'), tester_colors),
		('chromosome-tester-lower', topology.copy(tester, 'outcome-tester-lower'), tester_colors),
		('chromosome-gamete-intact', topology.copy(parent, 'outcome-gamete-intact'), parent_colors),
		('chromosome-gamete-deleted', topology.copy(deleted, 'outcome-gamete-deleted'), parent_colors),
		('chromosome-gamete-tester', topology.copy(tester, 'outcome-gamete-tester'), tester_colors),
		('chromosome-offspring-wild-tester', topology.copy(tester, 'outcome-wild-tester'), tester_colors),
		('chromosome-offspring-wild-intact', topology.copy(parent, 'outcome-wild-intact'), parent_colors),
		('chromosome-offspring-uncovered-tester', topology.copy(tester, 'outcome-uncovered-tester'), tester_colors),
		('chromosome-offspring-uncovered-deleted', topology.copy(deleted, 'outcome-uncovered-deleted'), parent_colors),
	):
		rods[name] = finish(model, colors)
	return rods


def render_rods() -> None:
	"""Render source backdrops with the conserved chromatids they label."""
	rods = _derived_rods()
	for stem, models in MODELS.items():
		if stem == 'deletion_overview':
			continue  # lect12d_topology_recipes owns C47's conserved deletion scene.
		root = svg_tools._xml.read(BACKDROP_PATHS[stem])
		for name, _regions, _centromere, thickness, _joins in models:
			model, palette = rods[name]
			gene_palette = _gene_palette(model, palette)
			if stem.endswith('_overview'):
				gene_palette = dict.fromkeys(gene_palette, lect12d_topology_recipes.OVERVIEW_GENE_FILL)
			# Keep the source's exact rod length and anchor positions, while leaving
			# enough longitudinal space for locus cards between slim collars.
			body_width = thickness * .65
			part = chromosomes.render_path(name, model, f'M0 0 H{model.length}',
				width=body_width, palette=palette, gene_palette=gene_palette,
				marker_size=(16, body_width * 1.3))
			placeholder = root.find('.//' + NS + 'g[@data-chromosome="' + name + '"]')
			placeholder.append(svg_tools._xml.parse('<g xmlns="http://www.w3.org/2000/svg">'
				+ part.fragment + '</g>'))
			placeholder.attrib.pop('data-chromosome')
		write_svg(root, ASSETS / (stem + '.drawn.svg'))


CHROMOSOME_COMPLEMENTS_BACKDROP = BACKDROP_ROOT / 'chromosome_complements.drawn.svg'


def path_body(
	parent: lxml.etree._Element, name: str, regions: list[tuple[str, float]], path: str,
	thickness: float = 28, closed: bool = False, cut: bool = False,
	loci: tuple[tuple[str, complex], ...] = (),
) -> None:
	"""Paint an authored source path with the shared topology renderer."""
	if closed or loci:
		raise ValueError('Closed and locus-labelled paths are owned by the ring recipe')
	model, palette = _model_from_regions(name, [('', color, length) for color, length in regions], None)
	if cut:
		model = topology.Chromatid(model.id, model.spans, ('break', 'break'))
	part = chromosomes.render_path(name, model, path, width=thickness, palette=palette)
	parent.append(svg_tools._xml.parse('<g xmlns="http://www.w3.org/2000/svg">'+part.fragment+'</g>'))

def write_svg(root: lxml.etree._Element, path: Path) -> None:
	svg_tools.drawing.remove_canvas_background(root)
	body = lxml.etree.tostring(
		svg_tools.drawing.svg_root(root), encoding='unicode'
	).encode('ascii', 'xmlcharrefreplace').decode('ascii')
	path.write_text('<?xml version="1.0" encoding="UTF-8"?>\n'+body,encoding='ascii')

def write_scene(stem: str, root: lxml.etree._Element) -> None:
	write_svg(root, ASSETS / (stem+'.drawn.svg'))

def render_complements() -> None:
	root = svg_tools._xml.read(CHROMOSOME_COMPLEMENTS_BACKDROP)
	for complement in ['XX','XY']:
		group = root.find('.//' + NS + 'g[@id="complement-'+complement+'"]')
		bodies = lxml.etree.Element(NS+'g', {'id': 'shared-'+complement})
		group.insert(0,bodies)
		for x in [80,125]:
			path_body(bodies,complement+'-2-'+str(x),[('#54798D',1)],
				f'M{x} 126 C{x+24} 151 {x+46} 171 {x+48} 190 C{x+46} 210 {x+23} 233 {x} 258',21)
		for x in [270,315]:
			path_body(bodies,complement+'-3-'+str(x),[('#54798D',1)],
				f'M{x+48} 126 C{x+24} 151 {x+2} 171 {x} 190 C{x+2} 210 {x+25} 233 {x+48} 258',21)
		for x in [465,510]:
			path_body(bodies,complement+'-4-'+str(x),[('#54798D',1)],f'M{x} 204 L{x} 208',21)
		for i,x in enumerate([225,355]):
			if complement=='XY' and i==1:
				path_body(
					bodies, 'XY-Y', [('#417521', 1)],
					f'M{x} 499 C{x-3} 467 {x-3} 431 {x} 393 C{x+15} 393 '
					f'{x+29} 402 {x+40} 413', 25,
				)
			else:
				path_body(bodies,complement+'-X-'+str(i),[('#086898',1)],f'M{x} 393 C{x-3} 428 {x-3} 471 {x} 512',25)
	write_scene('chromosome_complements',root)



def text_at(
	root: lxml.etree._Element, x: float, y: float, text: str, size: float = 22,
	color: str = '#344651', anchor: str = 'start',
) -> lxml.etree._Element:
	el=lxml.etree.SubElement(root,NS+'text',{'x':str(x),'y':str(y),'font-size':str(size),
		'fill':color,'text-anchor':anchor,'font-family':'Atkinson Hyperlegible Next'})
	el.text=text
	return el

def scene(width: float, height: float, title: str, desc: str) -> lxml.etree._Element:
	root=lxml.etree.Element(NS+'svg',{'width':str(width),'height':str(height),
		'viewBox':f'0 0 {width} {height}','role':'img','aria-labelledby':'title desc'})
	lxml.etree.SubElement(root,NS+'title',{'id':'title'}).text=title
	lxml.etree.SubElement(root,NS+'desc',{'id':'desc'}).text=desc
	return root

def photo(root: lxml.etree._Element, payload: bytes, width: float, height: float) -> None:
	# Embed the original source bytes, including any panel covered by an overlay.
	encoded = base64.b64encode(payload).decode('ascii')
	lxml.etree.SubElement(root,NS+'image',{'href':'data:image/png;base64,'+encoded,
		'width':str(width),'height':str(height)})


def source_image(name: str) -> bytes:
	"""Read a retained teaching image locally or from its recorded original ODP member."""
	member = SOURCE_IMAGES[name]
	path = ASSETS / name
	if path.is_file():
		payload = path.read_bytes()
	else:
		try:
			with zipfile.ZipFile(SOURCE_ODP) as archive:
				payload = archive.read(member)
		except (FileNotFoundError, KeyError, zipfile.BadZipFile) as error:
			raise FileNotFoundError(
				f'Could not find retained {name}: expected local {path} or {member} in source {SOURCE_ODP}.'
			) from error
	if payload[:8] != b'\x89PNG\r\n\x1a\n':
		raise ValueError(f'{name} must be a PNG teaching image')
	return payload



def main() -> None:
	"""Regenerate all D assets; conserved-material scenes are written last."""
	polytene_image = source_image('image_015.png')
	chromosome5_image = source_image('image_006.png')
	render_rods()
	render_complements()
	# C47, C49-C52 have their own conservation-backed writer; C48's ring scene is separate.
	lect12d_topology_recipes.build(ASSETS, polytene_image)
	lect12d_ring_recipe.build(ASSETS / 'direct_repeat_loop.drawn.svg')
	# Keep the empirical chromosome 5 micrograph from the course source.
	root = scene(968, 628, 'Cri-du-chat chromosome 5 pair',
		'The original chromosome 5 micrograph and adjacent banded schematic are retained, '
		'including the deleted-region label and comparison line.')
	photo(root, chromosome5_image, 968, 628)
	write_svg(root, ASSETS / 'chromosome5_mixed.svg')


if __name__ == '__main__':
	main()
