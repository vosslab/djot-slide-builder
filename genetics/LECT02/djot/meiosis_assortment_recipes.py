#!/usr/bin/env python3
"""Regenerate source-preserving shared-family chromosome figures.

Source facts are retained below; source illustrations are schematic, not measurements.
Nonchromosome labels, connectors, background and figure dimensions remain source-authored.
"""
import pathlib
import subprocess
import lxml.etree
import svg_tools._xml
import svg_tools.chromosomes as chromosomes
import svg_tools.parts as parts
import svg_tools.drawing

SOURCE_ARTWORK = pathlib.Path(__file__).parent / 'source_artwork'

FIGURES = [
	{
		'path': 'genetics/LECT02/djot/assets/lect02b-genes_dogma/meiosis_assortment_i.drawn.svg',
		'template': 'meiosis_assortment_1.svg.in',
		'chromosomes': [
			{'id': 'f1-R', 'x': 645.0, 'y': 113.0, 'length': 82.0, 'color': '#B42C3A', 'chromatids': 1},
			{'id': 'f1-Y', 'x': 645.0, 'y': 197.0, 'length': 55.0, 'color': '#B42C3A', 'chromatids': 1},
			{'id': 'f1-r', 'x': 755.0, 'y': 113.0, 'length': 82.0, 'color': '#137FA7', 'chromatids': 1},
			{'id': 'f1-y', 'x': 755.0, 'y': 197.0, 'length': 55.0, 'color': '#137FA7', 'chromatids': 1},
			{'id': 'mi-1-R', 'x': 195.0, 'y': 388.0, 'length': 82.0, 'color': '#B42C3A', 'chromatids': 2},
			{'id': 'mi-1-Y', 'x': 195.0, 'y': 472.0, 'length': 55.0, 'color': '#B42C3A', 'chromatids': 2},
			{'id': 'mi-1-r', 'x': 305.0, 'y': 388.0, 'length': 82.0, 'color': '#137FA7', 'chromatids': 2},
			{'id': 'mi-1-y', 'x': 305.0, 'y': 472.0, 'length': 55.0, 'color': '#137FA7', 'chromatids': 2},
			{'id': 'ai-1-R', 'x': 175.0, 'y': 643.0, 'length': 82.0, 'color': '#B42C3A', 'chromatids': 2},
			{'id': 'ai-1-Y', 'x': 175.0, 'y': 727.0, 'length': 55.0, 'color': '#B42C3A', 'chromatids': 2},
			{'id': 'ai-1-r', 'x': 325.0, 'y': 643.0, 'length': 82.0, 'color': '#137FA7', 'chromatids': 2},
			{'id': 'ai-1-y', 'x': 325.0, 'y': 727.0, 'length': 55.0, 'color': '#137FA7', 'chromatids': 2},
			{'id': 'mi-2-r', 'x': 1095.0, 'y': 388.0, 'length': 82.0, 'color': '#137FA7', 'chromatids': 2},
			{'id': 'mi-2-Y', 'x': 1095.0, 'y': 472.0, 'length': 55.0, 'color': '#B42C3A', 'chromatids': 2},
			{'id': 'mi-2-R', 'x': 1205.0, 'y': 388.0, 'length': 82.0, 'color': '#B42C3A', 'chromatids': 2},
			{'id': 'mi-2-y', 'x': 1205.0, 'y': 472.0, 'length': 55.0, 'color': '#137FA7', 'chromatids': 2},
			{'id': 'ai-2-r', 'x': 1075.0, 'y': 643.0, 'length': 82.0, 'color': '#137FA7', 'chromatids': 2},
			{'id': 'ai-2-Y', 'x': 1075.0, 'y': 727.0, 'length': 55.0, 'color': '#B42C3A', 'chromatids': 2},
			{'id': 'ai-2-R', 'x': 1225.0, 'y': 643.0, 'length': 82.0, 'color': '#B42C3A', 'chromatids': 2},
			{'id': 'ai-2-y', 'x': 1225.0, 'y': 727.0, 'length': 55.0, 'color': '#137FA7', 'chromatids': 2},
		],
	},
	{
		'path': 'genetics/LECT02/djot/assets/lect02b-genes_dogma/meiosis_assortment_ii.drawn.svg',
		'template': 'meiosis_assortment_2.svg.in',
		'chromosomes': [
			{'id': 'mii-1-0-R', 'x': 160.0, 'y': 190.0, 'length': 82.0, 'color': '#B42C3A', 'chromatids': 2},
			{'id': 'mii-1-0-Y', 'x': 230.0, 'y': 190.0, 'length': 55.0, 'color': '#B42C3A', 'chromatids': 2},
			{'id': 'gamete-1-0-0-R', 'x': 90.0, 'y': 440.0, 'length': 82.0, 'color': '#B42C3A', 'chromatids': 1},
			{'id': 'gamete-1-0-0-Y', 'x': 160.0, 'y': 440.0, 'length': 55.0, 'color': '#B42C3A', 'chromatids': 1},
			{'id': 'gamete-1-0-1-R', 'x': 230.0, 'y': 440.0, 'length': 82.0, 'color': '#B42C3A', 'chromatids': 1},
			{'id': 'gamete-1-0-1-Y', 'x': 300.0, 'y': 440.0, 'length': 55.0, 'color': '#B42C3A', 'chromatids': 1},
			{'id': 'mii-1-1-r', 'x': 470.0, 'y': 190.0, 'length': 82.0, 'color': '#137FA7', 'chromatids': 2},
			{'id': 'mii-1-1-y', 'x': 540.0, 'y': 190.0, 'length': 55.0, 'color': '#137FA7', 'chromatids': 2},
			{'id': 'gamete-1-1-0-r', 'x': 400.0, 'y': 440.0, 'length': 82.0, 'color': '#137FA7', 'chromatids': 1},
			{'id': 'gamete-1-1-0-y', 'x': 470.0, 'y': 440.0, 'length': 55.0, 'color': '#137FA7', 'chromatids': 1},
			{'id': 'gamete-1-1-1-r', 'x': 540.0, 'y': 440.0, 'length': 82.0, 'color': '#137FA7', 'chromatids': 1},
			{'id': 'gamete-1-1-1-y', 'x': 610.0, 'y': 440.0, 'length': 55.0, 'color': '#137FA7', 'chromatids': 1},
			{'id': 'mii-2-0-r', 'x': 860.0, 'y': 190.0, 'length': 82.0, 'color': '#137FA7', 'chromatids': 2},
			{'id': 'mii-2-0-Y', 'x': 930.0, 'y': 190.0, 'length': 55.0, 'color': '#B42C3A', 'chromatids': 2},
			{'id': 'gamete-2-0-0-r', 'x': 790.0, 'y': 440.0, 'length': 82.0, 'color': '#137FA7', 'chromatids': 1},
			{'id': 'gamete-2-0-0-Y', 'x': 860.0, 'y': 440.0, 'length': 55.0, 'color': '#B42C3A', 'chromatids': 1},
			{'id': 'gamete-2-0-1-r', 'x': 930.0, 'y': 440.0, 'length': 82.0, 'color': '#137FA7', 'chromatids': 1},
			{'id': 'gamete-2-0-1-Y', 'x': 1000.0, 'y': 440.0, 'length': 55.0, 'color': '#B42C3A', 'chromatids': 1},
			{'id': 'mii-2-1-R', 'x': 1170.0, 'y': 190.0, 'length': 82.0, 'color': '#B42C3A', 'chromatids': 2},
			{'id': 'mii-2-1-y', 'x': 1240.0, 'y': 190.0, 'length': 55.0, 'color': '#137FA7', 'chromatids': 2},
			{'id': 'gamete-2-1-0-R', 'x': 1100.0, 'y': 440.0, 'length': 82.0, 'color': '#B42C3A', 'chromatids': 1},
			{'id': 'gamete-2-1-0-y', 'x': 1170.0, 'y': 440.0, 'length': 55.0, 'color': '#137FA7', 'chromatids': 1},
			{'id': 'gamete-2-1-1-R', 'x': 1240.0, 'y': 440.0, 'length': 82.0, 'color': '#B42C3A', 'chromatids': 1},
			{'id': 'gamete-2-1-1-y', 'x': 1310.0, 'y': 440.0, 'length': 55.0, 'color': '#137FA7', 'chromatids': 1},
		],
	},
]


def build(root: lxml.etree._Element, item: dict) -> None:
	for fact in item['chromosomes']:
		model = chromosomes.Chromosome((chromosomes.Segment('',fact['color']),)*2,
			(chromosomes.Centromere(1),))
		thickness = 11.5
		part = chromosomes.chromosome_part(fact['id']+'-body', model, length=fact['length'],
			thickness=thickness, orientation='vertical', sisters=fact['chromatids']==2, texture=False, labels=False)
		part = parts.transform(part, fact['x']-thickness*(1.1 if fact['chromatids']==2 else .5), fact['y']-fact['length']/2)
		group = next(e for e in root.iter() if e.get('id') == fact['id'])
		group.insert(0, svg_tools._xml.parse(part.fragment))


def main(output_root: pathlib.Path) -> None:
	for item in FIGURES:
		root = svg_tools._xml.read(SOURCE_ARTWORK / item['template'])
		build(root, item)
		for element in root.iter():
			if not element.tag.startswith('{'):
				element.tag = '{http://www.w3.org/2000/svg}' + element.tag

		path = output_root / item['path']
		path.parent.mkdir(parents=True, exist_ok=True)
		path.write_text(lxml.etree.tostring(svg_tools.drawing.svg_root(root), encoding='unicode'), encoding='utf-8')


if __name__ == '__main__':
	import sys
	root = pathlib.Path(subprocess.check_output(
		['git', 'rev-parse', '--show-toplevel'], text=True).strip())
	main(pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root)
