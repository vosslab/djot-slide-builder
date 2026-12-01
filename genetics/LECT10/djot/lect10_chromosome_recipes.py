#!/usr/bin/env python3
"""Regenerate the twelve LECT10 count SVGs from source-anchored models.

Run from repository root with the repository Python path configured.
"""
import json
import pathlib
import sys
import svg_tools.chromosomes

TEMPLATE_DIR = pathlib.Path(__file__).with_name('assets') / 'lect10_recipe_templates'


def read_template(name: str) -> str:
	"""Read one editable SVG source template."""
	return (TEMPLATE_DIR / f'{name}.svg.in').read_text(encoding='utf-8')


def read_models() -> dict[str, list]:
	"""Read source-anchored chromosome geometry beside the editable templates."""
	return json.loads((TEMPLATE_DIR / 'models.json').read_text(encoding='utf-8'))


def main(destination: pathlib.Path) -> None:
	destination.mkdir(parents=True, exist_ok=True)
	for name, records in read_models().items():
		template = read_template(name)
		if name == 'ploidy_chromosome_multiplicity':
			for ident, color, length, center, x, y in records:
				copy = int(ident.rsplit('-', 1)[1])
				ploidy = int(ident.split('-', 2)[1])
				thickness = 17
				x += (copy-(ploidy+1)/2)
				cap = min(.61*thickness*.5, length*.08)
				collar = min(.61*thickness*.48, length*.06)
				fraction = (center-cap-collar/2)/(length-2*cap-collar)
				model = svg_tools.chromosomes.Chromosome((
					svg_tools.chromosomes.Segment('', color, fraction),
					svg_tools.chromosomes.Segment('', color, 1-fraction)),
					(svg_tools.chromosomes.Centromere(1),))
				part = svg_tools.chromosomes.chromosome_part(
					ident, model, length=length, thickness=thickness,
					orientation='vertical', texture=False, labels=False)
				template = template.replace('@@' + ident + '@@',
					'<g transform="translate(%s %s)">%s</g>' % (x-11, y, part.fragment))
		elif name.startswith('trisomic_'):
			for kind, ident, geometry, segments, detail in records:
				if kind == 'curve':
					model = svg_tools.chromosomes.Chromosome(tuple(
						svg_tools.chromosomes.Segment('', color, span)
						for color, span in segments))
					part = svg_tools.chromosomes.chromosome_path_part(
						ident, model, geometry, thickness=detail, labels=False)
					replacement = part.fragment
				elif kind == 'marker':
					x, y, angle = geometry
					part = svg_tools.chromosomes.centromere_part(
						ident.removesuffix('-centromere'), thickness=detail)
					fragment = part.fragment.split('?>', 1)[-1]
					replacement = (
						'<g transform="translate(%s %s) rotate(%s)">%s</g>'
						% (x, y, angle, fragment)
					)
				else:
					model = svg_tools.chromosomes.Chromosome(tuple(
						svg_tools.chromosomes.Segment('', color, span)
						for color, span in segments),
						(svg_tools.chromosomes.Centromere(detail),))
					part = svg_tools.chromosomes.chromosome_part(
						ident, model, length=144, thickness=10,
						texture=False, labels=False)
					replacement = '<g transform="%s translate(-72 -5)">%s</g>' % (geometry, part.fragment)
				template = template.replace('@@' + ident + '@@', replacement)
		elif name == 'down_syndrome_forms':
			for ident, segments, centromere, length, thickness, center in records:
				model = svg_tools.chromosomes.Chromosome(tuple(
					svg_tools.chromosomes.Segment('', color, span)
					for color, span in segments),
					(() if centromere is None else (svg_tools.chromosomes.Centromere(centromere),)))
				part = svg_tools.chromosomes.chromosome_part(
					ident, model, length=length, thickness=thickness,
					orientation='vertical', texture=False, labels=False)
				template = template.replace('@@' + ident + '@@', part.fragment)
		elif name.startswith('nondisjunction_'):
			for ident, color, length, thickness, paired in records:
				model = svg_tools.chromosomes.Chromosome((
					svg_tools.chromosomes.Segment('', color),
					svg_tools.chromosomes.Segment('', color)),
					(svg_tools.chromosomes.Centromere(1),))
				part = svg_tools.chromosomes.chromosome_part(
					ident, model, length=length, thickness=thickness/(2.2 if paired else 1),
					orientation='vertical', texture=False, labels=False, sisters=paired)
				template = template.replace('@@' + ident + '@@', part.fragment)
		elif name == 'meiosis_ii_nondisjunction_lineage':
			for ident, transform, length, thickness, paired in records:
				model = svg_tools.chromosomes.Chromosome((
					svg_tools.chromosomes.Segment('', '#aa96db', length/2),
					svg_tools.chromosomes.Segment('', '#aa96db', length/2)),
					(svg_tools.chromosomes.Centromere(1),))
				if not paired and not ident.startswith('product-'):
					bend = (5 if 'short' in ident else 8) * (1 if ident.endswith('left') else -1)
					half = length/2
					centerline = 'M %s %s Q %s %s 0 0 Q %s %s %s %s' % (
						bend, -half, bend, -half/2, bend, half/2, bend, half)
					part = svg_tools.chromosomes.chromosome_path_part(
						ident, model, centerline, thickness=thickness, labels=False)
					inner = part.fragment
				else:
					part = svg_tools.chromosomes.chromosome_part(
						ident, model, length=length, thickness=thickness/(2.2 if paired else 1),
						orientation='vertical', texture=False, labels=False, sisters=paired)
					inner = '<g transform="translate(%s %s)">%s</g>' % (-thickness/2, -length/2, part.fragment)
				template = template.replace('@@' + ident + '@@',
					'<g transform="%s">%s</g>' % (transform, inner))
		else:
			model = svg_tools.chromosomes.Chromosome((svg_tools.chromosomes.Segment('', '#24578F'),))
			parts = [
				svg_tools.chromosomes.chromosome_path_part(
					name + '-sister-' + str(i+1), model, path, thickness=23, labels=False).fragment
				for i, path in enumerate(records)
			]
			template = template.replace('@@chromatids@@', '<g id="sister-chromatids">' + ''.join(parts) + '</g>')
		repaired = {'nondisjunction_meiosis_i', 'nondisjunction_meiosis_ii', 'nondisjunction_gametes'}
		folder = 'lect10_repaired_figures' if name in repaired else 'lect10d-chromo_aneuploid'
		output = destination / 'assets' / folder / (name + '.drawn.svg')
		output.parent.mkdir(parents=True, exist_ok=True)
		output.write_text(template, encoding='utf-8')

if __name__ == '__main__':
	main(pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent)
