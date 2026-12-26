"""Build the chapter summary's Ferrum molecules and oxygen-tracing exercise."""

import pathlib
import subprocess

from lxml import etree

from biol301.chemistry import ferrum


ASSETS = pathlib.Path(__file__).resolve().parents[1] / 'djot/assets/lect05d-chap5_summary'


def text(x: float, y: float, words: str, size: int, color: str = '#213547') -> str:
	return (f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Arial,sans-serif" '
		f'font-size="{size}" fill="{color}">{words}</text>')


def save(name: str, title: str, width: int, height: int, parts: list[str]) -> None:
	content = '\n'.join(parts)
	(ASSETS / f'{name}.drawn.svg').write_text(
		f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
		f'viewBox="0 0 {width} {height}" role="img"><title>{title}</title>\n{content}\n</svg>\n',
		encoding='ascii', errors='xmlcharrefreplace',
	)


def tripalmitin() -> str:
	"""Use larger native glyphs and strokes for the broad, three-chain panel."""
	cli = str(ferrum.FERRUM / 'build/bin/ferrum')
	root = etree.fromstring(ferrum.molecule_cdml('tripalmitin', skeletal=True).encode())
	root.find(ferrum.CDML + 'standard').set('line_width', '3px')
	for atom in root.iter(ferrum.CDML + 'atom'):
		if atom.get('name') == 'O':
			atom.find(ferrum.CDML + 'font').set('size', '19')
	cdml = etree.tostring(root)
	subprocess.run([cli, 'validate', '-'], input=cdml, check=True, stdout=subprocess.PIPE)
	output = subprocess.run([cli, 'render', '-', '--to', 'svg', '-o', '-'], input=cdml,
		check=True, stdout=subprocess.PIPE)
	svg = etree.fromstring(output.stdout)
	left, top, width, height = ferrum._bounds(svg)
	svg.set('viewBox', f'{left} {top} {width} {height}')
	svg.set('width', str(width))
	svg.set('height', str(height))
	return etree.tostring(svg, encoding='unicode')


def mark_oxygen(key: str, index: int) -> str:
	"""Overlay a star beside the native oxygen label and expand the crop around it."""
	document = etree.fromstring(ferrum.molecule_cdml(key, expanded=True).encode())
	oxygen = document.findall(f'.//{ferrum.CDML}atom')[index]
	if oxygen.get('name') != 'O':
		raise ValueError(f'Invalid tracked oxygen index for {key}: {index}')
	point = oxygen.find(ferrum.CDML + 'point')
	x, y = float(point.get('x')), float(point.get('y')) - 11
	svg = etree.fromstring(ferrum.molecule(key, expanded=True).encode())
	left, top, width, height = map(float, svg.get('viewBox').split())
	star = text(x, y, '\u2605', 13, '#00775f')
	svg.append(etree.fromstring(star.encode()))
	left_edge = min(left, x - 9)
	top_edge = min(top, y - 12)
	svg.set('viewBox', f'{left_edge} {top_edge} {left + width - left_edge} {top + height - top_edge}')
	return etree.tostring(svg, encoding='unicode')


def ester_transfer() -> None:
	"""Keep the oxygen marked from glycerol's terminal OH to the ester linkage."""
	save('trace-ester-oxygen-ferrum', 'Track a glycerol oxygen into an ester', 1220, 220, [
		ferrum.panel(mark_oxygen('glycerol', 5), 15, 18, 226, 142),
		text(128, 197, 'Glycerol', 24),
		text(272, 107, '+', 36),
		ferrum.panel(ferrum.molecule('propanoic-acid', expanded=True), 297, 18, 198, 142),
		text(396, 197, 'Propanoic acid', 24),
		text(535, 107, '\u2192', 44),
		ferrum.panel(mark_oxygen('glyceryl-1-monopropionate', 4), 574, 18, 408, 142),
		text(778, 197, 'Monoacylglycerol', 24),
		text(1014, 107, '+', 36),
		ferrum.panel(ferrum.molecule('water', expanded=True), 1050, 18, 140, 142),
		text(1120, 197, 'Water', 24),
	])


def haworth_card() -> None:
	"""Place the existing Ferrum Haworth drawing in the lettered 04D question card."""
	haworth = (ASSETS / 'glucose-haworth.drawn.svg').read_text(encoding='utf-8')
	save('glucose-haworth-card-c', 'Structure C', 430, 316, [
		ferrum.panel(haworth, 112, 12, 300, 291),
		'<circle cx="48" cy="48" r="31" fill="#17324d"/>',
		text(48, 62, 'C', 42, 'white'),
	])


def main() -> None:
	"""Render the independent quiz choices and the shared quiz card."""
	for key, svg in [
		('hydrocortisone-acetate', ferrum.molecule('hydrocortisone-acetate', skeletal=True)),
		('tripalmitin', tripalmitin()),
		('linoleic-acid', ferrum.molecule('linoleic-acid', skeletal=True)),
	]:
		(ASSETS / f'{key}-ferrum.drawn.svg').write_text(svg, encoding='ascii', errors='xmlcharrefreplace')
	save('propanoic-acid-ferrum', 'Structure G', 360, 210, [
		ferrum.panel(ferrum.molecule('propanoic-acid', skeletal=True), 65, 31, 230, 148),
	])
	ester_transfer()
	haworth_card()


if __name__ == '__main__':
	main()
