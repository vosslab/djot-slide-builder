"""Rebuild Ferrum structures in BIOL 301 photosynthesis and signaling figures."""

import os
import pathlib
import subprocess
import sys
import tempfile

import lxml.etree as etree
import PIL.Image
import yaml

from biol301.chemistry import ferrum


COURSE = pathlib.Path(__file__).resolve().parents[2]
PIGMENTS = COURSE / 'LECT13/djot/assets/lect13c-photo2-light'
ELECTRON_FLOW = COURSE / 'LECT14/djot/assets/lect14b-photo4-electron_flow'
CALVIN = COURSE / 'LECT14/djot/assets/lect14d-photo6-dark_reactions'
SIGNALING = COURSE / 'LECT15/djot/assets/lect15d-cell_comm_3-transduction'
SVG = '{http://www.w3.org/2000/svg}'


def atom_positions(key: str, *, expanded: bool = False) -> list[tuple[float, float]]:
	"""Read layout positions in Ferrum's verified SMILES atom order."""
	root = etree.fromstring(ferrum.molecule_cdml(key, expanded=expanded).encode())
	points = root.findall(f'.//{ferrum.CDML}point')
	return [(float(point.attrib['x']), float(point.attrib['y'])) for point in points]


def highlighted(
	key: str, indices: tuple[int, ...], fill: str, *, expanded: bool = False, numbers: bool = False,
) -> str:
	"""Use native highlights. Add carbon numbers only for the Calvin cycle comparison."""
	marks = tuple((i, fill) for i in indices)
	svg = ferrum.molecule(key, expanded=expanded, atoms=marks)
	if not numbers:
		return svg
	positions = atom_positions(key, expanded=expanded)
	root = etree.fromstring(svg.encode())
	for number, index in enumerate(indices, 1):
		x, y = positions[index]
		dx = 14 if number == 1 else -3
		label = etree.SubElement(
			root, f'{SVG}text', x=str(x + dx), y=str(y + 17),
			**{'text-anchor': 'middle', 'font-size': '10', 'font-weight': '700', 'fill': '#003366'},
		)
		label.text = f'C{number}'
	return etree.tostring(root, encoding='unicode')


def replace_group(tree: etree._ElementTree, group_id: str, markup: str) -> None:
	group = tree.xpath('//*[@id=$group_id]', group_id=group_id)[0]
	group[:] = list(etree.fromstring(f'<g xmlns="{SVG[1:-1]}">{markup}</g>'.encode()))


def figure(width: int, height: int, title: str, content: str) -> str:
	markup = (
		f'<svg xmlns="{SVG[1:-1]}" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
		'role="img" aria-labelledby="title" font-family="Atkinson Hyperlegible Next, sans-serif">'
		f'<title id="title">{title}</title>{content}</svg>\n'
	)
	return markup


def pigment_spectra() -> None:
	"""Prepare the OpenStax evidence and Ferrum structure as separate slide objects."""
	source = PIGMENTS / 'openstax-8-14-absorption-spectra.jpg'
	credit = (
		'OpenStax Biology 2e, Fig. 8.14, Rao, Ryan, Tag, Fletcher and Hawkins, Texas A&M. '
		'Cropped from the original figure. CC BY-NC-SA 4.0. Access for free at openstax.org.'
	)
	with PIL.Image.open(source) as original:
		plot = original.crop((584, 12, 1170, 859))
		plot.save(PIGMENTS / 'openstax-8-14-spectra-panel.jpg', quality=95, subsampling=0, comment=credit.encode())

	structure = ferrum.molecule('beta-carotene', skeletal=True)
	content = (
		'<metadata>Drawn with Ferrum from PubChem CID 5280489.</metadata>'
		'<circle cx="24" cy="24" r="21" fill="black"/>'
		'<text x="24" y="35" text-anchor="middle" font-size="31" font-weight="700" fill="white">C</text>'
		'<text x="58" y="35" font-size="34" font-weight="700">&#946;-Carotene</text>'
		+ ferrum.panel(structure, 0, 52, 700, 120)
	)
	title = 'Panel C. All-trans-beta-carotene, PubChem CID 5280489'
	(PIGMENTS / 'beta-carotene.drawn.svg').write_text(
		figure(700, 172, title, content), encoding='ascii', errors='xmlcharrefreplace',
	)


def nucleotides() -> None:
	camp = ferrum.panel(ferrum.molecule('cyclic-amp'), 25, 14, 1050, 484)
	camp += '<text x="550" y="548" text-anchor="middle" font-size="38">3&#8242;,5&#8242;-cyclic phosphate</text>'
	camp_title = 'Adenosine 3-prime,5-prime-cyclic monophosphate, PubChem CID 6076'
	(SIGNALING / 'camp-structure.drawn.svg').write_text(
		figure(1100, 570, camp_title, camp), encoding='ascii', errors='xmlcharrefreplace',
	)

	fragment = highlighted('adenosine-2-5-bisphosphate', (22,), '#FFECC4')
	fragment = ferrum.panel(fragment, 16, 12, 868, 481)
	fragment += '<text x="450" y="539" text-anchor="middle" font-size="35">2&#8242;-phosphate highlighted</text>'
	nadp_title = 'Adenosine 2-prime,5-prime-bisphosphate fragment, PubChem CID 440141'
	(ELECTRON_FLOW / 'nadp-adenosine-fragment.drawn.svg').write_text(
		figure(900, 560, nadp_title, fragment), encoding='ascii', errors='xmlcharrefreplace',
	)


def reduction() -> None:
	path = CALVIN / 'calvin-reduction-carbon-bonds.drawn.svg'
	tree = etree.parse(str(path))
	for key, group_id, y in (
		('3-phosphoglycerate', 'pga-structure', 49),
		('g3p-aldehyde-h', 'g3p-structure', 243),
	):
		structure = highlighted(key, (2, 1, 0), '#CCE6FF', expanded=True, numbers=True)
		replace_group(tree, group_id, ferrum.panel(structure, 420, y, 690, 166))
	tree.write(str(path), encoding='ascii')


def routes() -> None:
	path = CALVIN / 'photosynthesis-atom-routes.drawn.svg'
	tree = etree.parse(str(path))
	water = highlighted('water', (1,), '#CEEBFD')
	oxygen = highlighted('oxygen', (0, 1), '#CEEBFD')
	carbon_dioxide = highlighted('carbon-dioxide', (0,), '#E6FFCC', expanded=True)
	replace_group(tree, 'water-structures', ''.join(
		ferrum.panel(water, x, 82, 108, 61) for x in (35, 150)
	))
	replace_group(tree, 'oxygen-structure', ferrum.panel(oxygen, 1134, 98, 155, 48))
	replace_group(tree, 'carbon-dioxide-structures', ''.join(
		ferrum.panel(carbon_dioxide, 73, y, 146, 32) for y in (364, 403, 442)
	))
	tree.write(str(path), encoding='ascii')


def chlorophyll(output: pathlib.Path) -> None:
	"""Ferrum's coordination example places Mg and draws the four dashed Mg-N contacts."""
	subprocess.run(["cargo", "run", "--release", "--locked", "-p", "ferrum-api", "--example",
		"coordination_chlorophyll", "--", str(ferrum.FERRUM / "build/runtime/python/.dylibs/libferrum_chem.dylib"),
		str(output)], cwd=ferrum.FERRUM / "packages/ferrum-rust", check=True)
	rows = []
	for index, (species, group) in enumerate((("a", "CH&#8323;"), ("b", "CHO"))):
		svg = ferrum.cropped(etree.parse(output / f"chlorophyll_{species}.svg").getroot())
		if species == "a":
			(PIGMENTS / "chlorophyll-a.drawn.svg").write_text(svg)
		y = index * 350
		rows.append(ferrum.panel(svg, 24, y + 54, 562, 286))
		rows.append(f'<text x="10" y="{y+35}" fill="#17374b" font-size="29" font-weight="bold">'
			f'{species.upper()}   Chlorophyll {species}   &#183;   {group}</text>')
	(PIGMENTS / "chlorophyll-ab.drawn.svg").write_text(
		figure(612, 700, "Chlorophyll a and b with coordinated magnesium", "".join(rows)))


def phosphoinositides(output: pathlib.Path) -> None:
	"""Keep every shared atom in Ferrum's matched parent and product geometries."""
	example = ferrum.FERRUM / "examples/structures/phosphoinositide"
	source = yaml.safe_load((example / "source.yaml").read_text())["structures"]
	catalog = yaml.safe_load(pathlib.Path(__file__).with_suffix(".yaml").read_text())
	subprocess.run([sys.executable, str(example / "generate_matched_views.py"), "--output-dir", str(output)],
		env={**os.environ, "PYTHONPATH": str(ferrum.FERRUM / "build/runtime/python")}, check=True)
	parts = []
	for name, key, title, x, width, marks in (
		("pip2_18_0_20_4", "pip2-18-0-20-4", "PIP&#8322;", 0, 480, (24, 36, 41)),
		("dag_18_0_20_4", "dag-18-0-20-4", "DAG", 596, 480, ()),
		("ip3_145", "inositol-145-trisphosphate", "IP&#8323;", 1135, 254, (7, 13, 18)),
	):
		if catalog[key]["smiles"] != source[name]["smiles"]:
			raise ValueError(f"Check Ferrum's matched molecule against the catalog for {key}")
		doc = (output / f"{name}.cdml").read_text()
		svg = ferrum.render(doc, skeletal=True, atoms=tuple((i, "ffd079") for i in marks))
		parts.append(ferrum.panel(svg, x+4, 64, width-8, 500))
		parts.append(f'<text x="{x+width/2}" y="44">{title}</text>')
	parts.extend(['<text x="536" y="273">PLC</text><text x="536" y="332" font-size="72">&#8594;</text>',
		'<text x="1104" y="318" font-size="55">+</text>',
		'<text x="830" y="620">Stays in the membrane</text><text x="1260" y="620">Enters cytosol</text>'])
	content = '<g fill="#17374b" text-anchor="middle" font-size="33">' + "".join(parts) + '</g>'
	(SIGNALING / "pip2-cleavage.drawn.svg").write_text(
		figure(1410, 638, "Phospholipase C cleaves PIP2. Gold marks the phosphorus atoms.", content))


def main() -> None:
	scratch = COURSE.parent / "_temp"
	scratch.mkdir(exist_ok=True)
	with tempfile.TemporaryDirectory(dir=scratch) as directory:
		phosphoinositides(pathlib.Path(directory))
		chlorophyll(pathlib.Path(directory))
	reduction()
	routes()
	nucleotides()
	pigment_spectra()


if __name__ == '__main__':
	main()
