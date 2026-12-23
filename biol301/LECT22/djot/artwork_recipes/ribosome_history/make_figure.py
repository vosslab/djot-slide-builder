"""Compose the schematic crystal and measured-reflection plot for slide 63."""

import argparse
import base64
import pathlib


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument('input_dir', type=pathlib.Path, help='Directory containing the rendered diffraction plot')
	parser.add_argument('output_dir', type=pathlib.Path, help='Directory for the generated SVG')
	args = parser.parse_args()
	args.output_dir.mkdir(parents=True, exist_ok=True)
	data = base64.b64encode((args.input_dir / '22b-1ffk-measured-reflections.webp').read_bytes()).decode()
	svg = '''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
viewBox="0 0 800 850" role="img" aria-labelledby="title desc">
<title id="title">Crystal to diffraction data</title>
<desc id="desc">A schematic ribosome crystal is linked by an arrow to a plot of a reciprocal plane
from later 1FFK data. The crystal is illustrative; the plot is derived from deposited observations.</desc>
<g font-family="DejaVu Sans, sans-serif" text-anchor="middle" fill="#172c42">
<text x="400" y="45" font-size="30" font-weight="bold">Ribosome crystal</text>
<g stroke="#235b81" stroke-width="4" stroke-linejoin="round">
<path fill="#c5e1ea" d="M320 100 L395 65 L477 98 L477 205 L400 238 L320 205 Z"/>
<path fill="#e3f3f6" d="M320 100 L395 65 L477 98 L400 134 Z"/>
<path fill="#86b6cb" d="M400 134 L477 98 L477 205 L400 238 Z"/>
<path fill="none" d="M320 100 L400 134 L400 238"/>
</g>
<text x="400" y="272" font-size="22">schematic, not a photograph</text>
<path d="M400 289 L400 332" stroke="#235b81" stroke-width="5"/>
<path d="M388 324 L400 340 L412 324" fill="none" stroke="#235b81" stroke-width="5"/>
<text x="400" y="374" font-size="26" font-weight="bold">Later 1FFK diffraction data</text>
<image x="190" y="395" width="420" height="420" xlink:href="data:image/webp;base64,''' + data + '''"/>
<text x="400" y="844" font-size="20">One plotted reciprocal-space plane; bar = 0.05 A&#8315;¹</text>
</g></svg>'''
	(args.output_dir / '22b-crystal-diffraction.image.svg').write_text(svg, encoding='utf-8')


if __name__ == '__main__':
	main()
