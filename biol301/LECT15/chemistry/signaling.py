"""Rebuild the cAMP and phosphoinositide figures for Lecture 15."""

import html
import os
import pathlib
import subprocess
import sys
import tempfile

import lxml.etree as etree
import yaml

from biol301.chemistry import ferrum
from biol301.LECT13.chemistry import light


COURSE = pathlib.Path(__file__).resolve().parents[2]
SIGNALING = COURSE / 'LECT15/djot/assets/lect15d-cell_comm_3-transduction'
STANDARD = {'line_width': '3.1', 'font_size': '21', 'bond_width': '8', 'wedge_width': '12'}
NAVY = '#17324d'
TEAL = '#247369'
GOLD = '#954a12'
ARROW = (
	'<marker id="arrow" markerWidth="12" markerHeight="10" refX="10" refY="5" '
	'orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0 L12 5 L0 10 L3 5Z" fill="#17324d"/></marker>'
)
LIPIDS = (
	'<pattern id="lipids" width="20" height="41" patternUnits="userSpaceOnUse">'
	'<path d="M7 8 V16 l-2 3 M12 8 V16 l2 3 M7 33 V25 l-2 -3 M12 33 V25 l2 -3" '
	'fill="none" stroke="#5f8f9b" stroke-width="1.4"/>'
	'<circle cx="9.5" cy="5" r="3.8" fill="#b0d4de" stroke="#4b8296" stroke-width="1.2"/>'
	'<circle cx="9.5" cy="36" r="3.8" fill="#b0d4de" stroke="#4b8296" stroke-width="1.2"/></pattern>'
)


def label(
	x: float, y: float, text: str, size: int, color: str = NAVY, anchor: str = 'middle', *, weight: int = 700,
) -> str:
	return (
		f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" text-anchor="{anchor}" '
		f'font-weight="{weight}">{html.escape(text)}</text>'
	)


def line(
	d: str, color: str = NAVY, width: float = 4, *, arrow: bool = False, dash: str = '',
) -> str:
	marker = 'marker-end="url(#arrow)"' if arrow else ''
	dashes = f'stroke-dasharray="{dash}"' if dash else ''
	extra = ' '.join(part for part in (marker, dashes) if part)
	return (
		f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" '
		f'stroke-linecap="round" stroke-linejoin="round" {extra}/>'
	)


def metadata(records: list[dict[str, str]]) -> str:
	version = subprocess.check_output([ferrum.CLI, '--version'], text=True).strip().removeprefix('ferrum ')
	identities = ' | '.join(
		html.escape(f'{entry["name"]}: {entry["source"]}, isomeric SMILES {entry["smiles"]}')
		for entry in records
	)
	return f'<metadata>Ferrum Chemical Forge {html.escape(version)}. {identities}.</metadata>'


def save(
	path: pathlib.Path, size: tuple[int, int], title: str, description: str, body: str, definitions: str = '',
) -> None:
	width, height = size
	path.write_text(
		f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
		f'width="{width}" height="{height}" role="img" aria-labelledby="title description">\n'
		f'<title id="title">{html.escape(title)}</title>'
		f'<desc id="description">{html.escape(description)}</desc>\n'
		f'<defs>{ARROW}{definitions}</defs>\n'
		'<g font-family="Atkinson Hyperlegible Next, Atkinson Hyperlegible, sans-serif">\n'
		f'{body}\n</g></svg>\n',
		encoding='ascii', errors='xmlcharrefreplace',
	)


def cyclic_amp() -> None:
	key = 'cyclic-amp'
	structure = ferrum.molecule(key, standard=STANDARD)
	panel = ferrum.panel(structure, 32, 49, 1025, 444)
	transform = etree.fromstring(panel.encode()).attrib['transform']
	translation, scale_text = transform.removeprefix('translate(').removesuffix(')').split(') scale(')
	dx, dy = map(float, translation.split())
	scale = float(scale_text)
	# Ferrum preserves SMILES order. Ribose 5-prime and 3-prime carbons are at indices 0 and 2.
	positions = light.atom_positions(key)
	x5, y5 = dx + scale * positions[0][0], dy + scale * positions[0][1]
	x3, y3 = dx + scale * positions[2][0], dy + scale * positions[2][1]
	body = panel
	body += line(f'M{x5 + 1} {y5 - 13} L{x5 + 36} {y5 - 41}', TEAL, 3)
	body += label(x5 + 54, y5 - 44, '5\u2032', 35, TEAL)
	body += line(f'M{x3 + 10} {y3 + 22} L{x3 + 48} {y3 + 59}', TEAL, 3)
	body += label(x3 + 61, y3 + 88, '3\u2032', 35, TEAL)
	body += label(550, 548, '3\u2032,5\u2032-cyclic phosphate', 36)
	body += metadata([ferrum._catalog()[key]])
	save(
		SIGNALING / 'camp-structure.drawn.svg', (1100, 570), 'Adenosine 3\u2032,5\u2032-cyclic monophosphate',
		'The Ferrum structure retains the whole nucleotide. Two leaders point to the ribose 3-prime and '
		'5-prime carbon positions bridged by the cyclic phosphate.', body,
	)


def membrane_inset() -> str:
	body = '<rect x="18" y="40" width="1014" height="41" rx="5" fill="#eaf5f6" stroke="none" stroke-width="0"/>'
	body += (
		'<g transform="translate(18 40)"><rect x="0" y="0" width="1014" height="41" rx="0" '
		'fill="url(#lipids)" stroke="none" stroke-width="0"/></g>'
	)
	for x in (260, 669):
		body += (
			f'<rect x="{x - 23}" y="41" width="46" height="39" rx="2" '
			'fill="#edf6f7" stroke="none" stroke-width="0"/>'
		)
		body += line(f'M{x - 9} 76 v-12 l-5 -6 v-16 M{x + 9} 76 v-14 l5 -6 v-14', TEAL, 4)
		body += f'<circle cx="{x}" cy="80" r="10" fill="#c9eee7" stroke="{TEAL}" stroke-width="3"/>'
	for x, y, connector in (
		(260, 99, line('M260 91 V94', GOLD, 3)),
		(802, 118, line('M775 96 Q789 99 795 105', GOLD, 2.8, arrow=True, dash='5 3')),
	):
		body += f'<ellipse cx="{x}" cy="{y}" rx="17" ry="12" fill="#ffda92" stroke="{GOLD}" stroke-width="3" />'
		body += connector
	body += label(399, 112, 'PLC', 26)
	body += line('M311 102 H368', arrow=True) + line('M431 102 H605', arrow=True)
	body += label(21, 115, 'Cytosol', 23, anchor='start')
	body += label(259, 159, 'PIP\u2082 in membrane', 27, TEAL)
	body += label(669, 159, 'DAG stays', 27, TEAL)
	body += label(883, 158, 'IP\u2083 leaves', 27, GOLD)
	body += line('M25 181 H1025', '#a1bdc1', 2)
	return body


def phosphoinositides(output: pathlib.Path) -> None:
	"""Keep corresponding atoms in Ferrum's matched parent and product geometries."""
	example = ferrum.FERRUM / 'examples/structures/phosphoinositide'
	source = yaml.safe_load((example / 'source.yaml').read_text())['structures']
	catalog = ferrum._catalog()
	placements = (
		('pip2_18_0_20_4', 'pip2-18-0-20-4', (24, 36, 41), (12, 199, 693, 262)),
		('dag_18_0_20_4', 'dag-18-0-20-4', (), (12, 489, 673, 233)),
		('ip3_145', 'inositol-145-trisphosphate', (7, 13, 18), (716, 476, 312, 247)),
	)
	for name, key, _, _ in placements:
		if catalog[key]['smiles'] != source[name]['smiles']:
			raise ValueError(f"Check Ferrum's matched molecule against the catalog for {key}")
	subprocess.run(
		[sys.executable, str(example / 'generate_matched_views.py'), '--output-dir', str(output)],
		env={**os.environ, 'PYTHONPATH': str(ferrum.FERRUM / 'build/runtime/python')}, check=True,
	)
	body = membrane_inset()
	for name, key, marks, panel in placements:
		root = etree.parse(str(output / f'{name}.cdml')).getroot()
		atoms = list(root.iter(ferrum.CDML + 'atom'))
		if any(atoms[i].get('name') != 'P' for i in marks):
			raise ValueError(f'Check the matched phosphorus atom indices for {key}')
		standard = root.find(ferrum.CDML + 'standard')
		if standard is None:
			standard = etree.Element(ferrum.CDML + 'standard')
			root.insert(0, standard)
		standard.attrib.update(STANDARD)
		structure = ferrum.render(
			etree.tostring(root, encoding='unicode'), skeletal=True, atoms=tuple((i, 'ffd079') for i in marks),
		)
		body += ferrum.panel(structure, *panel)
	body += label(866, 304, 'PIP\u2082', 35, TEAL)
	body += label(866, 347, 'Phosphates in gold', 25, GOLD)
	body += line('M865 361 V427', arrow=True)
	body += label(867, 461, 'DAG + IP\u2083', 34)
	body += label(340, 752, 'DAG', 31, TEAL) + label(869, 752, 'IP\u2083', 31, GOLD)
	body += metadata([catalog[key] for _, key, _, _ in placements])
	save(
		SIGNALING / 'pip2-cleavage.drawn.svg', (1050, 774), 'Phospholipase C cleavage of PIP\u2082',
		'The upper membrane schematic traces PIP\u2082 cleavage. DAG retains both acyl tails in the leaflet, '
		'and IP\u2083 enters the cytosol. Ferrum line structures below show the matched chemistry and highlight '
		'phosphorus atoms.', body, LIPIDS,
	)


def main() -> None:
	scratch = COURSE.parent / '_temp'
	scratch.mkdir(exist_ok=True)
	with tempfile.TemporaryDirectory(dir=scratch) as directory:
		phosphoinositides(pathlib.Path(directory))
	cyclic_amp()


if __name__ == '__main__':
	main()
