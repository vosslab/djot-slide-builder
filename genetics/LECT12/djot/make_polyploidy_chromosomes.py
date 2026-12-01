#!/usr/bin/env python3
"""Regenerate LECT12B schematic chromosomes with the shared topology renderer.

Run with source source_me.sh && python3 genetics/LECT12/djot/make_polyploidy_chromosomes.py.
Source cell outlines, connectors and labels are fixed local composition data.
Counts and reveal states follow the source-correct ploidy notation.
"""

import json
import re
import subprocess
from pathlib import Path

import lxml.etree
import svg_tools._xml
import svg_tools.chromosome_topology as topology
import svg_tools.chromosomes
import svg_tools.drawing

NS = "{http://www.w3.org/2000/svg}"


REPO_ROOT = Path(subprocess.check_output(
	['git', 'rev-parse', '--show-toplevel'], text=True).strip())
BASE = REPO_ROOT / 'genetics/LECT12/djot'


def render_chromosome(spec: dict) -> str:
	"""Render one source-defined chromosome with traceable material and copy identity."""
	name, color = spec['name'] + '-v3', spec['color']
	model = spec.get('model')
	length = spec.get(
		'length',
		(model.first if isinstance(model, topology.SisterPair) else model).length if model else 1,
	)
	type_match = re.search(r'type-(\d+)', spec['name'])
	source_id = f'chrysanthemum-type-{type_match.group(1)}' if type_match else name
	model = model or topology.chromosome(
		source_id,
		length=length,
		centromere=spec.get('fraction'),
	)
	if 'model' not in spec and source_id != name:
		model = topology.copy(model, name)
	palette = {(source_id, 'body'): color}
	material = model.first if isinstance(model, topology.SisterPair) else model
	display_scale = spec.get('display_scale', length / material.length)
	palette.update({(span.source.id, 'body'): color for chromatid in
		((model.first, model.second) if isinstance(model, topology.SisterPair) else (model,))
		for span in chromatid.spans})
	if 'curve' in spec:
		part = svg_tools.chromosomes.render_path(name, model, spec['curve'],
			width=spec['thickness'], palette=palette, texture=False, shading=False)
	elif spec.get('sisters', False):
		width = spec['thickness'] / 2.2
		pair = model if isinstance(model, topology.SisterPair) else topology.replicate(model)
		start, end = _endpoints(length, width, spec.get('orientation', 'vertical'))
		part = svg_tools.chromosomes.render_sisters(name, pair, start=start, end=end,
			width=width, scale=display_scale, palette=palette, texture=False)
	else:
		start, end = _endpoints(length, spec['thickness'], spec.get('orientation', 'vertical'))
		part = svg_tools.chromosomes.render(name, model, points=(start, end),
			width=spec['thickness'], scale=display_scale, palette=palette, texture=False)
	result = (
		'<g data-chromosome="' + name + '" data-sisters="' +
		str(spec.get('sisters', False)).lower() + '" transform="' +
		spec.get('transform', '') + '">' + part.fragment + '</g>'
	)
	return result


def _endpoints(
	length: float,
	thickness: float,
	orientation: str,
) -> tuple[tuple[float, float], tuple[float, float]]:
	if orientation == 'horizontal':
		return (0, thickness/2), (length, thickness/2)
	return (thickness/2, 0), (thickness/2, length)


SOURCE_ARTWORK = Path(__file__).parent / 'source_artwork/lect12b'
NON_CHRYS_RECIPES = SOURCE_ARTWORK / 'non_chrys_recipes.json'

CHRYSANTHEMUM_TYPES = (
	('M-11 0 Q0 -7 11 0', '#B68C00'),
	('M-13 -4 Q8 -7 13 5', '#C06B35'),
	('M-14 6 Q12 -15 14 6', '#92734A'),
	('M-14 8 Q0 -18 14 8', '#398DB5'),
	('M-17 8 Q0 -23 17 8', '#A1467E'),
	('M-18 -5 C-10 -11 -3 -10 2 0 C7 10 13 10 18 5', '#2B896B'),
	('M-18 6 Q-8 -12 18 6', '#7E9C22'),
	('M-11 9 Q-21 -10 11 -8', '#C45462'),
	('M-18 0 L18 0', '#697AA6'),
)

CHRYSANTHEMUM_LAYOUTS = {
	'assets/visual_renewal/chrysanthemum_72_90.drawn.svg': ((8, 40, 45), (10, 40, 433)),
	'assets/visual_renewal/chrysanthemum_54_72.drawn.svg': ((6, 40, 45), (8, 40, 361)),
	'assets/visual_renewal/chrysanthemum_18_36.drawn.svg': (
		(1, 50, 240),
		(2, 620, 100),
		(4, 620, 365),
	),
	'assets/visual_renewal/chrysanthemum_18.drawn.svg': ((1, 50, 240), (2, 620, 100)),
	'assets/visual_renewal/chrysanthemum_36_54.drawn.svg': ((4, 40, 45), (6, 40, 289)),
}
CHRYSANTHEMUM_MONOPLOID = 'assets/visual_renewal/chrysanthemum_monoploid.drawn.svg'


def source_artwork(relative: str) -> lxml.etree._Element:
	"""Read a fixed lecture backdrop; BASE is reserved for generated output."""
	path = SOURCE_ARTWORK / Path(relative).name
	return svg_tools._xml.parse(path.read_text())


def load_non_chrys_recipes() -> tuple[tuple[str, list[dict]], ...]:
	"""Read non-repeating C50 and comparison diagram slot data."""
	data = json.loads(NON_CHRYS_RECIPES.read_text())
	return tuple((recipe['relative'], recipe['specs']) for recipe in data)


def chrysanthemum_specs(sets: int, x: int, y: int) -> tuple[dict, ...]:
	"""Derive complete nine-type rows from one source type table."""
	return tuple(
		{
			'name': f'set-{sets}-{x}-{y}-{copy}-type-{kind}',
			'curve': curve,
			'color': color,
			'thickness': 8,
			'transform': f'translate({x + 15 + (kind - 1) * 50},{y + copy * 36})',
		}
		for copy in range(sets)
		for kind, (curve, color) in enumerate(CHRYSANTHEMUM_TYPES, 1)
	)


def add_chrysanthemum_rows(root: lxml.etree._Element, relative: str) -> None:
	"""Place derived rows inside their authored cell backdrops."""
	if relative == CHRYSANTHEMUM_MONOPLOID:
		for kind, (curve, color) in enumerate(CHRYSANTHEMUM_TYPES, 1):
			spec = {
				'name': f'type-{kind}',
				'curve': curve,
				'color': color,
				'thickness': 8,
				'transform': f'translate(130,{55 + (kind - 1) * 52}) scale(1.5)',
			}
			root.append(svg_tools._xml.parse(render_chromosome(spec)))
		return
	for sets, x, y in CHRYSANTHEMUM_LAYOUTS[relative]:
		cell_id = f'cell-{sets}-{x}-{y}'
		cell = root.find(f".//{NS}g[@id='{cell_id}']")
		if cell is None:
			raise ValueError(f'missing Chrysanthemum cell {cell_id}')
		for spec in chrysanthemum_specs(sets, x, y):
			cell.append(svg_tools._xml.parse(render_chromosome(spec)))

def main(*, exclude: tuple[str, ...] = ()) -> None:
	for relative in (*CHRYSANTHEMUM_LAYOUTS, CHRYSANTHEMUM_MONOPLOID):
		if relative in exclude:
			continue
		root = source_artwork(relative)
		add_chrysanthemum_rows(root, relative)
		svg_tools.drawing.remove_canvas_background(root)
		data = lxml.etree.tostring(
			svg_tools.drawing.svg_root(root),
			encoding="ascii",
			xml_declaration=True,
		)
		(BASE / relative).write_bytes(data)
	for relative, specs in load_non_chrys_recipes():
		if relative in exclude:
			continue
		root = source_artwork(relative)
		models = _figure_models(relative)
		for element in root.iter():
			if "data-recipe-slot" in element.attrib:
				index = int(element.attrib.pop("data-recipe-slot"))
				spec = specs[index] if models is None else {
					**specs[index],
					'model': models[index],
				}
				element.append(svg_tools._xml.parse(render_chromosome(spec)))
		svg_tools.drawing.remove_canvas_background(root)
		data = lxml.etree.tostring(
			svg_tools.drawing.svg_root(root),
			encoding="ascii",
			xml_declaration=True,
		)
		(BASE / relative).write_bytes(data)
		if relative == 'assets/visual_renewal/ploidy_sets.drawn.svg':
			root.set('height', '760')
			root.set('viewBox', '0 0 780 760')
			for element in root:
				if element.get('id') in ('sets-3', 'sets-4'):
					element.set('transform', 'translate(0 80)')
				if element.tag == NS + 'text':
					name = {'N': 'A', '2N': 'AA', '3N': 'AAA', '4N': 'AAAA'}[element.text]
					element.text = name + ' (' + element.text + ')'
					element.set('font-size', '64')
					element.set('y', '350' if element.get('y') == '325' else '735')
			output = BASE / 'assets/visual_renewal/ploidy_sets_nomenclature.drawn.svg'
			data = lxml.etree.tostring(
				svg_tools.drawing.svg_root(root),
				encoding='ascii',
				xml_declaration=True,
			)
			output.write_bytes(data)


# Source raster scenes retain the original canvas, cell positions, branch states,
# chromosome counts and replication states. Schematic body counts intentionally
# remain source-faithful where adjacent native labels count chromosome material.
BLUE = '#8970AD'
GREEN = '#55AE6E'
INK = '#344651'


def body(name: str, x: float, y: float, length: float, color: str, *,
	sisters: bool = False, angle: float = 0, horizontal: bool = False,
	fraction: float = .5, model: topology.Chromatid | topology.SisterPair | None = None) -> str:
	thickness = length*.36 if sisters else length*.14
	transform = (
		f'translate({x} {y}) rotate({angle}) '
		f'translate({-length/2 if horizontal else -thickness/2} '
		f'{-thickness/2 if horizontal else -length/2})'
	)
	spec = dict(
		name=name,
		color=color,
		length=length,
		thickness=thickness,
		fraction=fraction,
		sisters=sisters,
		orientation='horizontal' if horizontal else 'vertical',
		model=model,
		transform=transform,
	)
	return render_chromosome(spec)


def cell(name: str, x: float, y: float, rx: float, ry: float, contents: str) -> str:
	outline = (
		f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#F5D59A" '
		f'stroke="{INK}" stroke-width="2.5"/>'
	)
	base = (
		f'<path d="M{x-rx*.88} {y+ry*.28} Q{x} {y+ry*1.12} {x+rx*.88} {y+ry*.28} '
		f'Q{x+rx*.64} {y+ry*.99} {x} {y+ry*.97} '
		f'Q{x-rx*.64} {y+ry*.99} {x-rx*.88} {y+ry*.28}Z" fill="#E9C58A"/>'
	)
	return f'<g id="{name}">{outline}{base}{contents}</g>'


def arrow(path: str) -> str:
	return f'<path d="{path}" fill="none" stroke="{INK}" stroke-width="3" marker-end="url(#process-arrow)"/>'


def label(x: float, y: float, text: str, size: float = 36, anchor: str = 'middle',
	bold: bool = False) -> str:
	return (
		f'<text x="{x}" y="{y}" text-anchor="{anchor}" '
		f'font-family="Atkinson Hyperlegible Next" font-size="{size}" fill="{INK}" '
		f'font-weight="{700 if bold else 400}">{text}</text>'
	)


def scene(relative: str, width: float, height: float, title: str, description: str,
	content: str) -> None:
	text = (
		f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
		f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">'
		f'<title id="title">{title}</title><desc id="desc">{description}</desc>'
		'<defs><marker id="process-arrow" markerWidth="12" markerHeight="12" '
		f'refX="10" refY="6" orient="auto" markerUnits="userSpaceOnUse">'
		f'<path d="M1 1 L11 6 L1 11Z" fill="{INK}"/></marker></defs>'
		f'<rect width="{width}" height="{height}" fill="white"/>{content}</svg>'
	)
	root = svg_tools._xml.parse(text)
	svg_tools.drawing.remove_canvas_background(root)
	output = BASE / 'assets/lect12b-polyploidy' / relative
	data = lxml.etree.tostring(
		svg_tools.drawing.svg_root(root),
		encoding='ascii',
		xml_declaration=True,
	)
	output.write_bytes(data)


def three_types(name: str, x: float, y: float, scale: float = 1, copies: int = 1,
	sisters: bool = False, models: tuple | None = None) -> str:
	result = ''
	if copies == 2:
		placements = [(-32,-60,94,65),(-40,-13,94,65),(57,-20,66,-40),(47,23,66,-40),(-36,75,42,-45),(5,70,42,-45)]
		return ''.join(body(f'{name}-{kind}',x+dx*scale,y+dy*scale,length*scale,BLUE,sisters=sisters,angle=angle,
			model=models[kind] if models else None) for kind,(dx,dy,length,angle) in enumerate(placements))
	for copy in range(copies):
		for kind, (dx,dy,length,angle) in enumerate([(-28,-35,94,48),(48,0,66,-40),(-25,58,42,-45)]):
			index = copy * 3 + kind
			result += body(
				f'{name}-{copy}-{kind}', x + (dx + copy * 38) * scale,
				y + (dy + copy * 13) * scale, length * scale, BLUE,
				sisters=sisters, angle=angle, model=models[index] if models else None,
			)
	return result


def chromosome_group(name: str, x: float, y: float, models: tuple, *, color: str,
	sisters: bool, scale: float = 1) -> str:
	"""Draw a compact, counted complement of three distinguishable chromosome types."""
	rows = 2 if len(models) <= 6 else 4
	spacing_x, spacing_y = 54, 62 if rows == 2 else 42
	positions = tuple(((column - 1) * spacing_x, (row - (rows - 1) / 2) * spacing_y)
		for row in range(rows) for column in range(3))
	lengths = (72, 53, 36)
	if len(models) > len(positions):
		raise ValueError(f'{name} cannot display {len(models)} chromosomes')
	return ''.join(body(f'{name}-{index + 1}', x + dx*scale, y + dy*scale,
		lengths[index % len(lengths)]*scale, color, sisters=sisters, model=model,
		angle=(-28, 12, 36)[index % 3])
		for index, ((dx, dy), model) in enumerate(zip(positions, models)))


def hybrid_grid(name: str, x: float, y: float, models: tuple, colors: tuple[str, ...], *,
	sisters: bool, scale: float, columns: int) -> str:
	"""Draw a countable hybrid complement with source-ordered horizontal rods."""
	if len(models) != len(colors):
		raise ValueError('each hybrid model needs a source-genome color')
	rows = (len(models) + columns - 1) // columns
	spacing_x = {1: 0, 2: 60, 3: 42}[columns]
	spacing_y = 25 if rows >= 4 else 42 if rows > 1 else 0
	placements = tuple(((column - (columns - 1) / 2) * spacing_x,
		(row - (rows - 1) / 2) * spacing_y)
		for row in range(rows) for column in range(columns))
	return ''.join(body(f'{name}-{index + 1}', x + dx, y + dy,
		(model.first if isinstance(model, topology.SisterPair) else model).length * scale,
		color, sisters=sisters, horizontal=True, angle=0, model=model)
		for index, ((dx, dy), model, color) in enumerate(zip(placements, models, colors)))


def autopolyploid_grid(name: str, x: float, y: float, models: tuple, *, sisters: bool,
	scale: float, columns: int) -> str:
	"""Center a C42 complement as separated horizontal rods inside its cell."""
	rows = (len(models) + columns - 1) // columns
	spacing_x = 76 if columns == 2 else 56
	spacing_y = 48 if rows <= 3 else 35
	lengths = (72, 53, 36)
	return ''.join(body(
		f'{name}-{index + 1}',
		x + (column - (columns - 1) / 2) * spacing_x,
		y + (row - (rows - 1) / 2) * spacing_y,
		lengths[index % 3] * scale, BLUE, sisters=sisters, horizontal=True,
		angle=0, model=model)
		for index, model in enumerate(models)
		for row, column in (divmod(index, columns),))


def _c41_models() -> tuple:
	"""Return the exact C41 models in source-layout slot order."""
	c41_types = tuple(topology.chromosome(f'c41-type-{index}', length=length)
		for index, length in enumerate((61, 76, 43), 1))
	c41_parent = tuple(model for pair in ((model, topology.homolog(model, f'{model.id}-homolog'))
		for model in c41_types) for model in pair)
	c41_replicated = tuple(chromatid for model in c41_parent
		for pair in (topology.replicate(model),) for chromatid in (pair.first, pair.second))
	c41_gamete_a, c41_gamete_b = c41_replicated[::2], c41_replicated[1::2]
	c41_zygote = c41_gamete_a + c41_gamete_b
	if (len(c41_parent), len(c41_gamete_a), len(c41_gamete_b), len(c41_zygote)) != (6, 6, 6, 12):
		raise ValueError('C41 must show parent/gamete/zygote counts of 6/6/6/12')
	topology.validate_conservation(c41_replicated, c41_zygote)
	# The native layout intentionally orders its upper gamete by type 2 then type 1.
	upper = c41_gamete_a[2:4] + c41_gamete_a[0:2] + c41_gamete_a[4:6]
	lower = c41_gamete_b[0:2] + c41_gamete_b[2:4] + c41_gamete_b[4:6]
	zygote = upper[:2] + lower[2:4] + upper[2:4] + lower[:2] + upper[4:] + lower[4:]
	return c41_parent + upper + lower + zygote

def _c43_models() -> tuple:
	"""Return C43 source and product models while preserving A/B identity."""
	a_source = tuple(topology.chromosome(f'c43-a-{kind}', length=length, centromere=.5)
		for kind, length in (('long', 112), ('short', 72)))
	b_source = tuple(topology.chromosome(f'c43-b-{kind}', length=length, centromere=.5)
		for kind, length in (('long', 112), ('short', 72)))
	a_diploid = tuple(model for pair in ((model, topology.homolog(model, f'{model.id}-homolog'))
		for model in a_source) for model in pair)
	b_diploid = tuple(model for pair in ((model, topology.homolog(model, f'{model.id}-homolog'))
		for model in b_source) for model in pair)
	a_pairs = tuple(topology.replicate(model) for model in a_diploid)
	b_pairs = tuple(topology.replicate(model) for model in b_diploid)
	a_product = tuple(pair.first for pair in a_pairs) + tuple(pair.second for pair in a_pairs)
	b_product = tuple(pair.first for pair in b_pairs) + tuple(pair.second for pair in b_pairs)
	if (len(a_diploid), len(b_diploid), len(a_product), len(b_product)) != (4, 4, 8, 8):
		raise ValueError('C43 must retain two complete, distinguishable diploid genomes')
	topology.validate_conservation(
		tuple(chromatid for pair in a_pairs + b_pairs for chromatid in (pair.first, pair.second)),
		a_product + b_product)
	return a_diploid + a_diploid + b_diploid + a_product + a_diploid + b_diploid


def _figure_models(relative: str) -> tuple[topology.Chromatid, ...] | None:
	"""Supply conserved topology objects to the C41/C43 source-layout slots."""
	if relative == 'assets/lect12b-polyploidy/unreduced_gamete_tetraploidy.drawn.svg':
		return _c41_models()
	if relative == 'assets/lect12b-polyploidy/auto_allopolyploid_comparison.drawn.svg':
		return _c43_models()
	return None


def _diploid_models(prefix: str, lengths: tuple[int, ...]) -> tuple:
	types = tuple(topology.chromosome(f'{prefix}-{index}', length=length, centromere=.5)
		for index, length in enumerate(lengths, 1))
	return types + tuple(topology.homolog(model, f'{model.id}-homolog') for model in types)


def _autopolyploid_stages() -> tuple:
	"""Build C42 source, replicated, meiotic, and zygote states once."""
	parent = _diploid_models('autopoly-type', (72, 53, 36))
	doubled = parent + tuple(topology.copy(model, f'{model.id}-doubled') for model in parent)
	gamete_a, gamete_b = parent, doubled[6:]
	zygote = gamete_a + gamete_b
	if tuple(map(len, (parent, doubled, gamete_a, gamete_b, zygote))) != (6, 12, 6, 6, 12):
		raise ValueError('C42 must show 6/12/6/6/12 chromosomes')
	topology.validate_conservation(doubled, zygote)
	return (tuple(map(topology.replicate, parent)), tuple(map(topology.replicate, doubled)),
		gamete_a, gamete_b, zygote)


def _hybridization_stages() -> tuple:
	"""Build the A/B parents, gametes, hybrid, and doubled hybrid from one lineage."""
	a_parent = _diploid_models('hybrid-a', (72, 53, 36))
	b_parent = _diploid_models('hybrid-b', (72, 45))
	a_gamete, b_gamete = a_parent[:3], b_parent[:2]
	hybrid = a_gamete + b_gamete
	doubled = hybrid + tuple(topology.copy(model, f'{model.id}-doubled') for model in hybrid)
	if tuple(map(len, (a_parent, b_parent, a_gamete, b_gamete, hybrid, doubled))) != (6, 4, 3, 2, 5, 10):
		raise ValueError('hybridization must show 6/4, 3/2, 5, and 10 chromosomes')
	return (tuple(map(topology.replicate, a_parent)), tuple(map(topology.replicate, b_parent)),
		a_gamete, b_gamete, hybrid, tuple(map(topology.replicate, doubled)))


def hybrid_scene(stage: int) -> None:
	a_parent, b_parent, a_gamete, b_gamete, hybrid, doubled = _hybridization_stages()
	content = ''.join((
		label(120, 65, 'Species A', 34),
		label(120, 105, '2<tspan font-style="italic">n</tspan> = 6', 34),
		label(745, 65, 'Species B', 34),
		label(745, 105, '2<tspan font-style="italic">n</tspan> = 4', 34),
	))
	content += ''.join((
		label(140, 338, 'Normal gamete', 32),
		label(140, 377, '<tspan font-style="italic">n</tspan> = 3', 32),
		label(730, 338, 'Normal gamete', 32),
		label(730, 377, '<tspan font-style="italic">n</tspan> = 2', 32),
	))
	a_parent_grid = hybrid_grid(
		'a-parent', 295, 88, a_parent, (BLUE,) * 6,
		sisters=True, scale=.48, columns=2,
	)
	content += cell('species-a', 295, 88, 80, 80, a_parent_grid)
	b = hybrid_grid('b-parent',570,88,b_parent,(GREEN,) * 4,sisters=True,scale=.48,columns=2)
	content += cell('species-b',570,88,80,80,b)
	content += arrow('M298 170 Q305 240 329 296')+arrow('M563 170 Q560 245 539 296')
	a_grid = hybrid_grid(
		'a-gamete', 346, 352, a_gamete, (BLUE,) * 3,
		sisters=False, scale=.42, columns=1,
	)
	b_grid = hybrid_grid(
		'b-gamete', 512, 352, b_gamete, (GREEN,) * 2,
		sisters=False, scale=.48, columns=1,
	)
	content += cell('a-gamete', 346, 352, 51, 51, a_grid)
	content += cell('b-gamete', 512, 352, 51, 51, b_grid)
	if stage >= 23:
		content += label(686,590,'Sterile hybrid with',32)+label(686,630,'5 chromosomes',32)
		content += arrow('M363 402 L411 522')+arrow('M498 403 L450 522')
		chrom = hybrid_grid(
			'sterile-hybrid', 430, 606, hybrid, (BLUE, BLUE, BLUE, GREEN, GREEN),
			sisters=False, scale=.55, columns=3,
		)
		content += cell('sterile-hybrid',430,606,80,80,chrom)
	if stage >= 24:
		content += ''.join((
			label(690, 744, 'Mitotic or meiotic error', 30),
			label(690, 780, 'doubles the chromosome', 30),
			label(690, 816, 'number.', 30),
		))
		content += ''.join((
			label(690, 913, 'New species:', 30),
			label(690, 949, 'viable, fertile hybrid', 30),
			label(690, 985, '(allopolyploid)', 30),
			label(690, 1021, '2<tspan font-style="italic">n</tspan> = 10', 30),
		))
		content += arrow('M430 689 L430 872')
		display_doubled = tuple(item for pair in zip(doubled[:5], doubled[5:]) for item in pair)
		chrom = hybrid_grid('doubled-hybrid',430,958,display_doubled,
			(BLUE,) * 6 + (GREEN,) * 4,sisters=True,scale=.42,columns=2)
		content += cell('fertile-hybrid',430,958,80,80,chrom)
	description = (
		'Source reveal preserved. Species A contains six replicated purple chromosomes and '
		'species B contains four replicated green chromosomes. Their gametes contain three '
		'and two single chromosomes.'
	)
	if stage >= 23:
		description += ' The sterile hybrid contains five single chromosomes.'
	if stage >= 24:
		description += ' The final allopolyploid contains ten replicated chromosomes.'
	scene(
		f'hybridization_{stage}.drawn.svg', 915, 1056,
		'Hybridization between species', description, content,
	)


def autopolyploid_division() -> None:
	parent, doubled, gamete_a, gamete_b, zygote = _autopolyploid_stages()
	content = ''.join((
		label(320, 70, 'Cell division error', 29),
		label(138, 319, '2<tspan font-style="italic">n</tspan> = 6', 32),
		label(510, 319, 'Tetraploid cell', 30),
		label(510, 356, '4<tspan font-style="italic">n</tspan>', 32),
	))
	content += ''.join((
		label(180, 435, 'Meiosis', 36),
		label(150, 668, '2<tspan font-style="italic">n</tspan>', 30),
		label(150, 889, '2<tspan font-style="italic">n</tspan>', 30),
	))
	content += ''.join((
		label(460, 460, 'Gametes produced', 32),
		label(460, 500, 'by tetraploids', 32),
		label(510, 854, 'New species', 30),
		label(510, 890, '(4<tspan font-style="italic">n</tspan>)', 30),
		label(330, 1015, 'Autopolyploid speciation', 32),
	))
	content += cell('parent',138,168,117,117,autopolyploid_grid('parent',138,168,parent,sisters=True,scale=.65,columns=2))
	doubled_grid = autopolyploid_grid(
		'doubled', 510, 168, doubled, sisters=True, scale=.42, columns=3,
	)
	content += cell('doubled', 510, 168, 117, 117, doubled_grid)
	content += arrow('M260 168 L382 168')+arrow('M422 351 L211 503')
	for name, y, models in (('gamete-a', 566, gamete_a), ('gamete-b', 787, gamete_b)):
		grid = autopolyploid_grid(name, 150, y, models, sisters=False, scale=.55, columns=2)
		content += cell(name, 150, y, 75, 75, grid)
	content += (
		'<path d="M223 600 L280 669 L223 751" fill="none" '
		'stroke="#344651" stroke-width="3"/>' + arrow('M280 669 L383 669')
	)
	content += cell('zygote',510,679,117,117,autopolyploid_grid('zygote',510,679,zygote,sisters=False,scale=.46,columns=3))
	description = (
		'Six replicated chromosomes become twelve after the division error. The tetraploid '
		'produces two gametes with six chromosomes each, which unite in an unreplicated '
		'zygote with twelve.'
	)
	scene('autopolyploid_division.drawn.svg', 659, 1056, 'Autopolyploid division error', description, content)


def genome(name: str, x: float, y: float, color_long: str, color_short: str,
	rows: int) -> str:
	pairs = ((-105, 215, color_long, .5), (135, 150, color_short, .68))
	return ''.join(
		body(f'{name}-{row}-{kind}', x + dx, y + row * 48, length, color,
			horizontal=True, fraction=fraction)
		for row in range(rows)
		for kind, (dx, length, color, fraction) in enumerate(pairs)
	)


def auto_single() -> None:
	content = label(314,48,'Autopolyploidy',48,bold=True)+label(314,113,'Species A (diploid)',40)
	content += cell('a-parent',314,340,262,196,genome('a-parent',314,309,'#2d719e','#b95040',2))
	content += ''.join((
		arrow('M314 584 L314 890'),
		label(365, 751, 'Sexual or asexual', 38, 'start'),
		label(365, 807, 'polyploidization', 38, 'start'),
	))
	content += cell('a-tetraploid',314,1175,292,225,genome('a-tetraploid',314,1097,'#2d719e','#b95040',4))
	content += ''.join((
		'<path d="M573 1201 L632 1229" stroke="#344651" stroke-width="2"/>',
		label(653, 1253, 'Two complete', 37, 'start'),
		label(653, 1307, 'diploid A genomes', 37, 'start'),
	))
	content += label(314,1475,'New autotetraploid species',44)
	description = (
		'Four single chromosomes in the diploid A parent and eight in the new autotetraploid. '
		'Two long blue and two short red per diploid A genome. Original text and count retained.'
	)
	scene('autopolyploid_single.drawn.svg', 1049, 1485, 'Autopolyploidy', description, content)


def allo_single() -> None:
	content = ''.join((
		label(670, 48, 'Allopolyploidy', 48, bold=True),
		label(280, 113, 'Species A (diploid)', 40),
		label(880, 113, 'Species B (diploid)', 40),
	))
	content += cell('a-parent',280,340,260,196,genome('a-parent',280,309,'#2d719e','#b95040',2))
	content += cell('b-parent',880,340,260,196,genome('b-parent',880,309,'#7ba9ca','#d88c7c',2))
	content += (
		'<path d="M288 584 V632 Q288 649 310 649 H570 Q592 649 592 677 '
		'Q592 649 614 649 H870 Q893 649 893 632 V584" fill="none" '
		'stroke="#344651" stroke-width="3"/>' + arrow('M592 677 V890')
	)
	content += ''.join((
		label(648, 750, 'Hybridization accompanied by', 38, 'start'),
		label(648, 806, 'sexual or asexual polyploidization', 38, 'start'),
	))
	chrom = genome('a-result',592,1098,'#2d719e','#b95040',2)+genome('b-result',592,1194,'#7ba9ca','#d88c7c',2)
	content += cell('allotetraploid',592,1175,292,225,chrom)
	content += ''.join((
		'<path d="M865 1204 L932 1235" stroke="#344651" stroke-width="2"/>',
		label(943, 1253, 'Complete diploid', 36, 'start'),
		label(943, 1308, 'A genome plus', 36, 'start'),
		label(943, 1363, 'complete diploid', 36, 'start'),
		label(943, 1418, 'B genome', 36, 'start'),
	))
	content += label(592,1475,'New allotetraploid species',44)
	description = (
		'Each parent contains two long and two short single chromosomes. Dark blue and red '
		'retain A identity; pale blue and red retain B identity. The new allotetraploid '
		'contains eight chromosomes, a complete diploid A genome plus a complete diploid B genome.'
	)
	scene('allopolyploid_single.drawn.svg', 1346, 1485, 'Allopolyploidy', description, content)


def make_raster_replacements() -> None:
	autopolyploid_division()
	for stage in (22,23,24): hybrid_scene(stage)
	auto_single()
	allo_single()


if __name__ == '__main__':
	main()
	make_raster_replacements()
