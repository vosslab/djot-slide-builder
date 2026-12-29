"""Compose the Lecture 15 receptor chemistry figures from the course Ferrum catalog."""

import pathlib

import lxml.etree as etree
from rdkit import Chem

from biol301.chemistry import ferrum
from biol301.LECT15.chemistry.signaling import STANDARD, TEAL, label, line, metadata, save


def centered_structure(key: str, centered: tuple[int, ...]) -> str:
	"""Retain the selected centered double bonds of the original odorant cards."""
	doc = etree.fromstring(ferrum.molecule_cdml(key).encode())
	bonds = list(doc.iter(ferrum.CDML + 'bond'))
	for index in centered:
		if bonds[index].get('type') != 'n2':
			raise ValueError(f'Check the selected double bond {index} in {key}')
		bonds[index].set('center', 'yes')
	return ferrum.render(etree.tostring(doc, encoding='unicode'), skeletal=True)


def structure(key: str, x: int, y: int, width: int, height: int, *, highlight_rings: bool = False) -> str:
	bonds = ()
	if highlight_rings:
		graph = Chem.MolFromSmiles(ferrum._catalog()[key]['smiles'])
		bonds = tuple((b.GetBeginAtomIdx(), b.GetEndAtomIdx(), '91dfcf') for b in graph.GetBonds() if b.IsInRing())
	return ferrum.panel(ferrum.molecule(key, skeletal=True, standard=STANDARD, bonds=bonds), x, y, width, height)


def sources(*keys: str) -> str:
	return metadata([ferrum._catalog()[key] for key in keys])


def eicosanoids(directory: pathlib.Path) -> None:
	compounds = (
		('pge1', 'Prostaglandin E\u2081'), ('txa2', 'Thromboxane A\u2082'), ('pgi2', 'Prostacyclin'),
		('ltb4', 'Leukotriene B\u2084'), ('lte4', 'Leukotriene E\u2084'),
	)
	body = label(625, 33, 'Ring-containing eicosanoids', 33, TEAL) + label(625, 317, 'Open-chain leukotrienes', 33)
	body += line('M34 284 H1216', '#a1bdc1', 2)
	for index, (key, name) in enumerate(compounds):
		top_row = index < 3
		x, y, width = (index * 415, 47, 415) if top_row else ((index - 3) * 615, 335, 615)
		body += structure(key, x + 13, y, width - 26, 182 if top_row else 224, highlight_rings=top_row)
		body += label(x + width / 2, y + (219 if top_row else 255), name, 28)
	body += sources(*(key for key, _ in compounds))
	for destination in (directory, directory / 'recording'):
		save(destination / 'steroid-13-eicosanoids.drawn.svg', (1250, 610), 'Ring and open-chain eicosanoids',
			'The three upper compounds contain closed rings, highlighted in green. '
			'Two lower leukotrienes have open chains.', body)


def steroid_overview(directory: pathlib.Path) -> None:
	compounds = (
		('testosterone', 'Androgen'), ('estradiol', 'Estrogen'),
		('cortisol', 'Glucocorticoid'), ('aldosterone', 'Mineralocorticoid'),
	)
	body = label(168, 51, 'Cholesterol', 33) + structure('cholesterol', 15, 71, 305, 272)
	body += label(168, 374, 'Common precursor', 22, weight=400)
	body += line('M357 95 V533', '#a7bec1', 2) + line('M307 218 H370', width=3, arrow=True)
	for index, (key, family) in enumerate(compounds):
		x, y = 384 + (index % 2) * 343, 27 + (index // 2) * 284
		body += label(x + 163, y + 28, family, 27, TEAL)
		body += structure(key, x + 4, y + 45, 315, 170)
		body += label(x + 163, y + 248, key.capitalize(), 30)
	body += line('M396 303 H1058', '#a7bec1', 2) + sources('cholesterol', *(key for key, _ in compounds))
	for destination in (directory, directory / 'recording'):
		save(destination / 'steroid-15-overview.drawn.svg', (1090, 600), 'Cholesterol-derived steroid hormones',
			'Cholesterol is the common precursor at the left. Four larger example structures show one androgen, '
			'one estrogen, one glucocorticoid and one mineralocorticoid.', body)


def pathway_box(x: int, y: int, height: int, color: str) -> str:
	return (f'<rect x="{x}" y="{y}" width="264" height="{height}" rx="10" fill="{color}" '
		'stroke="#8daab8" stroke-width="2"/>')


def steroid_pathway(directory: pathlib.Path) -> None:
	keys = ('cholesterol', 'pregnenolone', 'progesterone')
	body = ''
	for index, key in enumerate(keys):
		x = 330 * index
		body += structure(key, x + 39, 8, 230, 144) + label(x + 154, 196, key.capitalize(), 28)
	body += line('M264 163 H363', width=3, arrow=True) + label(315, 152, 'CYP11A1', 26)
	body += line('M597 163 H693', width=3, arrow=True) + label(645, 152, '3\u03b2-HSD', 26)
	body += line('M818 213 V279 H155 V303 M475 279 V303 M818 279 V303', width=3)
	for x in (155, 475, 818):
		body += line(f'M{x} 303 V323', width=3, arrow=True)
	body += label(475, 253, 'Selected multistep routes from progesterone', 27)
	for x, family, name in (
		(155, 'Androgen / estrogen', 'Androstenedione'), (475, 'Glucocorticoid', 'Cortisol'),
		(818, 'Mineralocorticoid', 'Aldosterone'),
	):
		body += pathway_box(x - 132, 335, 89, '#edf6f8')
		body += label(x, 367, family, 25, TEAL) + label(x, 402, name, 28)
	for y, enzyme, name in ((469, '17\u03b2-HSD', 'Testosterone'), (561, 'Aromatase', 'Estradiol')):
		body += line(f'M155 {y - 42} V{y - 14}', width=3, arrow=True)
		body += label(172, y - 14, enzyme, 26, TEAL, 'start')
		body += pathway_box(23, y, 48, '#eef5f7') + label(155, y + 33, name, 28)
	body += sources(*keys)
	for destination in (directory, directory / 'recording'):
		save(destination / 'steroid-18-pathways.drawn.svg', (995, 630), 'Selected steroid hormone routes from cholesterol',
			'Cholesterol is converted to pregnenolone by CYP11A1 and then to progesterone by 3 beta-HSD. '
			'Three selected multistep routes lead to androgen and estrogen, glucocorticoid and mineralocorticoid '
			'products.', body)


def aromatase(directory: pathlib.Path) -> None:
	body = label(490, 36, 'Cholesterol \u00b7 steroid precursor', 31) + structure('cholesterol', 264, 48, 452, 182)
	body += line('M37 245 H942', '#9bb8bf', 2) + label(490, 280, 'Aromatase converts androgens to estrogens', 30, TEAL)
	for y, left, right in ((294, 'androstenedione', 'estrone'), (515, 'testosterone', 'estradiol')):
		body += structure(left, 31, y, 348, 164) + structure(right, 601, y, 348, 164)
		body += label(205, y + 191, left.capitalize(), 31) + label(775, y + 191, right.capitalize(), 31)
		body += line(f'M382 {y + 93} H597', arrow=True) + label(490, y + 70, 'Aromatase', 24, TEAL)
	body += sources('cholesterol', 'androstenedione', 'estrone', 'testosterone', 'estradiol')
	save(directory / 'steroid-21-structures-aromatase.drawn.svg', (980, 730), 'Aromatase reaction pairs',
		'Cholesterol is shown once as the steroid precursor. Two separate rows align androstenedione with '
		'estrone and testosterone with estradiol. Aromatase catalyzes each conversion.', body)


def recording_trenbolone(directory: pathlib.Path) -> None:
	svg = ferrum.molecule('trenbolone-acetate', skeletal=True,
		standard={'line_width': '2.8', 'bond_width': '8.5', 'font_size': '20', 'wedge_width': '10'})
	panel = ferrum.panel(svg, 58, 40, 644, 335)
	(directory / 'recording/steroid-19-trenbolone-acetate.drawn.svg').write_text(
		'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="500" viewBox="0 0 760 500" '
		'role="img" aria-label="Skeletal structure of trenbolone acetate"><title>Trenbolone acetate structure</title>'
		'<desc>A four-ring steroid structure carries an acetate ester.</desc>'
		'<rect x="40" y="30" width="680" height="420" rx="16" fill="#f5f8fa" stroke="#96adbc" stroke-width="1.5"/>'
		f'{panel}<text x="380" y="425" text-anchor="middle" font-weight="700" font-size="34" '
		'font-family="Atkinson Hyperlegible Next, Atkinson Hyperlegible, sans-serif" fill="#20364b">'
		'Trenbolone acetate</text></svg>\n', encoding='ascii')
