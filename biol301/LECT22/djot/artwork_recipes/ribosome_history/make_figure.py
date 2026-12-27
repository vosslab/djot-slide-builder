"""Draw the schematic crystal for the ribosome history slide."""

import argparse
import pathlib


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument('output_dir', type=pathlib.Path, help='Directory for the generated SVG')
	args = parser.parse_args()
	args.output_dir.mkdir(parents=True, exist_ok=True)
	svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="298 51 200 202" role="img" aria-labelledby="title desc">
<title id="title">Schematic ribosome crystal</title>
<desc id="desc">Three shaded faces depict a faceted crystal.</desc>
<g stroke="#235b81" stroke-width="4" stroke-linejoin="round">
<path fill="#c5e1ea" d="M320 100 L395 65 L477 98 L477 205 L400 238 L320 205 Z"/>
<path fill="#e3f3f6" d="M320 100 L395 65 L477 98 L400 134 Z"/>
<path fill="#86b6cb" d="M400 134 L477 98 L477 205 L400 238 Z"/>
<path fill="none" d="M320 100 L400 134 L400 238"/>
</g>
</svg>
'''
	(args.output_dir / '22b-ribosome-crystal.drawn.svg').write_text(svg, encoding='utf-8')


if __name__ == '__main__':
	main()
