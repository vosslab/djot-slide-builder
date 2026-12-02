#!/usr/bin/env python3
"""Draw the two participating nonsister chromatids for the inversion lecture."""

import argparse
import collections
import pathlib

import svg_tools.drawing as drawing


ASSETS = pathlib.Path(__file__).resolve().parent / 'assets/inversion_chromosomes'
INK = '#213547'
BLUE = '#24578F'
ORANGE = '#A64A19'
CENTROMERE = '#61428B'
GUIDE = '#657B91'
EXCHANGE = '#A31B46'


def label(x: int, y: int, text: str, size: int = 28, *, anchor: str = 'middle') -> str:
	"""Use the lecture's editable SVG lettering."""
	return drawing.text(x, y, text, size=size, color=INK, anchor=anchor)


def stroke(path: str, color: str, width: int = 18) -> str:
	"""Paint a smooth chromatid or a short guide."""
	return (f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{width}" '
		'stroke-linecap="round" stroke-linejoin="round"/>')


def circle(x: int, y: int, radius: int, fill: str, outline: str) -> str:
	"""Add a visible locus or spindle pole."""
	return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" stroke="{outline}" stroke-width="3"/>'


def site(x: int, y: int, name: str, color: str) -> str:
	"""Mark a gene with a letter or a centromere with a diamond."""
	if name == '*':
		return (f'<path d="M {x} {y-17} l 17 17 -17 17 -17 -17 Z" '
			f'fill="{CENTROMERE}" stroke="white" stroke-width="3"/>')
	return circle(x, y, 17, 'white', color) + label(x, y + 8, name, 24)


def guide(path: str) -> str:
	"""Show alignment without implying a DNA connection."""
	return f'<path d="{path}" fill="none" stroke="{GUIDE}" stroke-width="3" stroke-dasharray="6 6"/>'


def exchange(x: int, y: int) -> str:
	"""Mark the interval in which the two nonsisters exchange DNA."""
	return stroke(f'M {x-9} {y-9} l 18 18 M {x+9} {y-9} l -18 18', EXCHANGE, 4)


def write_pairing(path: pathlib.Path, *, pericentric: bool = False, crossover: bool = True) -> None:
	"""Line up the same four loci, with the centromeres inside or outside the loop."""
	centromere_x = 600 if pericentric else 203
	blue_curve = 'M 90 340 H 237 C 382 340 252 233 292 166 C 318 113 371 100 450 100 '
	blue_curve += 'H 750 C 829 100 882 113 908 166 C 948 233 818 340 963 340 H 1110'
	upstroke = 'C 386 402 617 285 720 226'
	orange_curve = 'M 90 402 H 210 ' + upstroke
	orange_curve += (' C 804 177 799 152 750 152 H 450 C 401 152 396 177 480 226 '
		'C 583 285 814 402 990 402 H 1110')
	loci = ((135, 340, 402, 'A'), (450, 100, 152, 'B'), (750, 100, 152, 'C'), (1065, 340, 402, 'D'))
	body = ''.join(guide(f'M {x} {upper} V {lower}') for x, upper, lower, _name in loci)
	upper, lower = (100, 152) if pericentric else (340, 402)
	body += guide(f'M {centromere_x} {upper} V {lower}')
	body += stroke(blue_curve, BLUE) + stroke(orange_curve, ORANGE)
	# Paint a local overpass so the projected loop crossing reads as one continuous chromatid.
	body += ('<defs><clipPath id="loop-overpass"><rect x="546" y="263" width="108" height="71"/>'
		'</clipPath></defs><g clip-path="url(#loop-overpass)">')
	upstroke = 'M 210 402 ' + upstroke
	body += stroke(upstroke, 'white', 27) + stroke(upstroke, ORANGE) + '</g>'
	for x, top_y, bottom_y, name in loci:
		body += site(x, top_y, name, BLUE) + site(x, bottom_y, name, ORANGE)
	body += site(centromere_x, upper, '*', BLUE) + site(centromere_x, lower, '*', ORANGE)
	if crossover:
		body += exchange(524, 126) + stroke('M 472 56 L 507 75 L 521 106', EXCHANGE, 3)
		body += label(460, 46, 'Crossover site')
	body += stroke('M 143 462 h 43', BLUE, 10) + label(201, 471, 'Standard order', anchor='start')
	body += stroke('M 493 462 h 43', ORANGE, 10) + label(551, 471, 'Inverted order', anchor='start')
	body += site(900, 462, '*', BLUE) + label(926, 471, 'Centromere', anchor='start')
	position = 'inside' if pericentric else 'outside'
	drawing.write_svg(path, 1200, 492, 'Pairing at matching loci in prophase I',
		f'One chromatid from each homolog is shown. A and D line up on the flanks. B and C line up '
		f'in the loop. Both centromeres are {position} the inverted interval. '
		+ ('The crossover site lies between B and C.' if crossover else 'The loop is shown without an exchange.'),
		body)


def write_separated(path: pathlib.Path) -> None:
	"""Show the original gene orders after segregation without an exchange."""
	body = ''
	for y, color, order, caption in ((105, BLUE, 'A*BCD', 'Standard order'),
			(240, ORANGE, 'A*CBD', 'Inverted order')):
		body += label(110, y - 38, caption, 34, anchor='start')
		body += stroke(f'M 110 {y} H 1090', color, 24)
		for x, name in zip((177, 307, 507, 723, 1023), order, strict=True):
			body += site(x, y, name, color)
	drawing.write_svg(path, 1200, 302, 'Original gene orders after segregation',
		'The standard chromatid retains A, B, C, D. The inverted chromatid retains A, C, B, D. '
		'Both retain one centromere before the inverted interval.', body)


def recombinant(arms: tuple[str, str], colors: tuple[str, str], start: int, end: int, y: int) -> str:
	"""Draw a continuous product, attaching each centromere to its homolog's pole."""
	first, second = arms
	positions = [round(start + 35 + index * (end - start - 70) / (len(first + second) - 1))
		for index in range(len(first + second))]
	seam = (positions[len(first) - 1] + positions[len(first)]) // 2
	fibers = ''
	markers = ''
	for index, name in enumerate(first + second):
		x = positions[index]
		color = colors[0] if index < len(first) else colors[1]
		if name == '*':
			pole_x = 90 if color == BLUE else 1110
			fibers += stroke(f'M {pole_x} 205 L {x} {y}', GUIDE, 4)
		markers += site(x, y, name, color)
	return (fibers + stroke(f'M {start} {y} H {seam}', colors[0])
		+ stroke(f'M {seam} {y} H {end}', colors[1])
		+ stroke(f'M {seam} {y-6} v 12', 'white', 3) + markers)


def write_spindle(path: pathlib.Path, *, pericentric: bool) -> None:
	"""Trace the products of an exchange at B-C to the two metaphase I poles."""
	standard = ('AB', '*CD') if pericentric else ('A*B', 'CD')
	inverted = ('AC*', 'BD') if pericentric else ('A*C', 'BD')
	# The matching B-C interval pairs antiparallel. Exchange joins matching sides in that pose.
	first = (standard[0], inverted[0][::-1])
	second = (inverted[1][::-1], standard[1])
	assert collections.Counter(''.join(first + second)) == collections.Counter(''.join(standard + inverted))
	assert tuple(''.join(arms).count('*') for arms in (first, second)) == ((1, 1) if pericentric else (2, 0))
	plate = 'M 600 55 V 343' if pericentric else 'M 600 55 V 67 M 600 98 V 343'
	body = guide(plate) + label(600, 36, 'Metaphase plate')
	for x in (90, 1110):
		body += circle(x, 205, 10, GUIDE, INK) + label(x, 241, 'Pole', 25)
	if pericentric:
		body += recombinant(first, (BLUE, ORANGE), 525, 945, 126)
		body += recombinant(second, (ORANGE, BLUE), 255, 675, 278)
		body += label(735, 87, '1 centromere') + label(465, 323, '1 centromere')
		detail = 'Each recombinant has one centromere, attached toward its own pole.'
	else:
		body += recombinant(first, (BLUE, ORANGE), 247, 953, 126)
		body += recombinant(second, (ORANGE, BLUE), 161, 552, 278)
		body += label(600, 87, 'Dicentric: 2 centromeres') + label(356, 323, 'Acentric: 0 centromeres')
		detail = 'One recombinant has two centromeres attached toward opposite poles; the other has none.'
	name = 'Pericentric' if pericentric else 'Paracentric'
	drawing.write_svg(path, 1200, 365, f'{name} crossover products at metaphase I',
		'Only the two recombinant chromatids are drawn. ' + detail, body)


def write_exercise(path: pathlib.Path, *, second: bool = False) -> None:
	"""Align B, C, and D while keeping the differently ordered flanks visibly separate."""
	body = ''.join(guide(f'M {x} 116 V 223') for x in (330, 545, 760))
	body += label(545, 42, 'Matching loci in the inverted interval', 32)
	body += stroke('M 105 116 H 1040', BLUE) + stroke('M 156 223 H 1095', ORANGE)
	for x, name in zip((222, 330, 545, 760, 924), 'ABCDE', strict=True):
		body += site(x, 116, name, BLUE)
	for x, name in zip((201, 330, 545, 760, 947), 'ebcda', strict=True):
		body += site(x, 223, name, ORANGE)
	body += site(138, 116, '*', BLUE) + site(1062, 223, '*', ORANGE)
	body += exchange(438, 170) + label(438, 207, 'First', 24)
	if second:
		body += exchange(653, 170) + label(653, 207, 'Second', 24)
	drawing.write_svg(path, 1200, 267, 'Two nonsister chromatids in the crossover exercise',
		'B pairs with b, C with c, and D with d. The first exchange is between B and C. '
		+ ('The second is between C and D.' if second else 'The two centromeres are on opposite flanks.'), body)


def main() -> None:
	"""Generate the lecture figures or write them to a temporary review folder."""
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument('--output-dir', type=pathlib.Path, default=ASSETS)
	args = parser.parse_args()
	out = args.output_dir
	out.mkdir(parents=True, exist_ok=True)
	write_pairing(out / 'paracentric_alignment.drawn.svg')
	write_pairing(out / 'pericentric_alignment.drawn.svg', pericentric=True)
	write_pairing(out / 'pairing_without_crossover.drawn.svg', crossover=False)
	write_separated(out / 'separation_without_crossover.drawn.svg')
	write_spindle(out / 'paracentric_spindle.drawn.svg', pericentric=False)
	write_spindle(out / 'pericentric_spindle.drawn.svg', pericentric=True)
	write_exercise(out / 'aligned_single_crossover.drawn.svg')
	write_exercise(out / 'aligned_double_crossover.drawn.svg', second=True)


if __name__ == '__main__':
	main()
