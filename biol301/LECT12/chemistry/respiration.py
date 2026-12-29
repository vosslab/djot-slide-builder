"""Generate verified BIOL 301 Lecture 12 structures with Ferrum's Rust CLI."""
from functools import cache
import json
from pathlib import Path
import subprocess
from xml.sax.saxutils import escape

from lxml import etree as E
from rdkit import Chem

from biol301.chemistry.ferrum import CDML, CLI, cropped, panel, render, smiles_cdml

WORK = Path('_temp/lect12-respiration-chemistry')
CARDS = Path(__file__).resolve().parents[1] / 'djot/assets/lect12b-respiration/tca_refresh'

# Reference records supply the exact protonation and stereo; direction is by source atom index.
CATALOG = {
	'pyruvate': ('CC(=O)C(=O)[O-]', 'https://www.ebi.ac.uk/chebi/CHEBI:15361', (3, 0)),
	'oxaloacetate': ('O=C([O-])CC(=O)C(=O)[O-]', 'https://www.ebi.ac.uk/chebi/CHEBI:16452', (1, 6)),
	'citrate': ('O=C([O-])CC(O)(CC(=O)[O-])C(=O)[O-]', 'https://www.ebi.ac.uk/chebi/CHEBI:16947', (1, 7)),
	'isocitrate': (
		'O=C([O-])C[C@H](C(=O)[O-])[C@@H](O)C(=O)[O-]', 'https://www.ebi.ac.uk/chebi/CHEBI:15562', (1, 10),
	),
	'ketoglutarate': ('O=C([O-])CCC(=O)C(=O)[O-]', 'https://www.ebi.ac.uk/chebi/CHEBI:16810', (1, 7)),
	'succinate': ('O=C([O-])CCC(=O)[O-]', 'https://www.ebi.ac.uk/chebi/CHEBI:30031', (1, 5)),
	'fumarate': (r'C(=C/C(=O)[O-])\C(=O)[O-]', 'https://pubchem.ncbi.nlm.nih.gov/compound/5460307', (5, 2)),
	'malate': ('C([C@@H](C(=O)[O-])O)C(=O)[O-]', 'https://pubchem.ncbi.nlm.nih.gov/compound/5459792', (8, 4)),
	'acetyl-coa': (
		'CC(=O)SCCNC(=O)CCNC(=O)[C@@H](C(C)(C)COP(=O)([O-])OP(=O)([O-])OC[C@@H]1'
		'[C@H]([C@H]([C@@H](O1)N2C=NC3=C(N=CN=C32)N)O)OP(=O)([O-])[O-])O',
		'https://pubchem.ncbi.nlm.nih.gov/compound/45266541', (1, 3),
	),
	'succinyl-coa': (
		'CC(C)(COP(=O)([O-])OP(=O)([O-])OC[C@H]1O[C@@H](n2cnc3c(N)ncnc32)[C@H](O)'
		'[C@@H]1OP(=O)([O-])[O-])[C@@H](O)C(=O)NCCC(=O)NCCSC(=O)CCC(=O)[O-]',
		'https://www.ebi.ac.uk/chebi/CHEBI:57292', None,
	),
}

def canonical(smiles: str) -> str:
	return Chem.MolToSmiles(Chem.MolFromSmiles(smiles), isomericSmiles=True)

def verify_interchange(path: Path, smiles: str) -> None:
	process = subprocess.run(
		[CLI, 'convert', str(path), '--to', 'smiles', '-o', '-'],
		text=True, capture_output=True, check=True,
	)
	converted = process.stdout.strip()
	if canonical(smiles) != canonical(converted):
		raise ValueError(f'Ferrum changed the input structure: {smiles} -> {converted}')

def coa_entity(name: str, smiles: str) -> str:
	graph = Chem.MolFromSmiles(smiles)
	# Split the only S-C(=O) bond in the reference graph; gather the complete CoA side.
	sulfur = next(a for a in graph.GetAtoms() if a.GetSymbol() == 'S')
	acyl = next(n for n in sulfur.GetNeighbors()
				if any(b.GetBondType() == Chem.BondType.DOUBLE for b in n.GetBonds()))
	coa_start = next(n.GetIdx() for n in sulfur.GetNeighbors() if n.GetIdx() != acyl.GetIdx())
	detached = Chem.RWMol(graph)
	detached.RemoveBond(sulfur.GetIdx(), acyl.GetIdx())
	coa_indices = next(indices for indices in Chem.GetMolFrags(detached) if coa_start in indices)
	if graph.GetNumAtoms() - len(coa_indices) != (3 if name == 'acetyl-coa' else 7):
		raise ValueError(f'Unexpected acyl group in {name}')
	root = E.fromstring(smiles_cdml(smiles, direction=(acyl.GetIdx(), sulfur.GetIdx())).encode())
	mol = root.find(CDML + 'molecule')
	atoms = mol.findall(CDML + 'atom')
	atom_ids = [f'{mol.get("id")}/{a.get("id")}' for a in atoms]
	points = [a.find(CDML + 'point') for a in atoms]
	for coord in ('x', 'y'):
		shift = 125 - min(float(p.get(coord)) for p in points)
		for point in points:
			point.set(coord, str(float(point.get(coord)) + shift))
	cdml = E.tostring(root, encoding='unicode')
	cdml_path = WORK / f'{name}.cdml'
	cdml_path.write_text(cdml)
	verify_interchange(cdml_path, smiles)
	doc = {
		'schema': 'ferrum-reaction-v2',
		'initial': {'cdml_file': cdml_path.name},
		'canvas': {'width': 1600, 'height': 1250, 'background': '#ffffff'},
		'entities': [{
			'label': 'SCoA',
			'anchor': atom_ids[sulfur.GetIdx()],
			'members': [atom_ids[index] for index in coa_indices if index != sulfur.GetIdx()],
		}],
		'steps': [],
	}
	recipe = WORK / f'{name}.json'
	recipe.write_text(json.dumps(doc, indent=2))
	return reaction_svg(doc)

def reaction_svg(doc: dict) -> str:
	source = ['-', '--base-dir', str(WORK)]
	payload = json.dumps(doc)
	subprocess.run([CLI, 'reaction', 'validate', *source], input=payload, text=True, check=True, stdout=subprocess.PIPE)
	output = subprocess.run(
		[CLI, 'reaction', 'render', *source, '--at-ms', '0', '--to', 'svg', '-o', '-'],
		input=payload, check=True, text=True, stdout=subprocess.PIPE,
	).stdout
	svg = E.fromstring(output.encode())
	# Remove only the separate presentation canvas. Leave the entire molecular group intact.
	layer = svg[0]
	if len(layer) != 1 or layer[0].get('fill') != '#ffffff':
		raise ValueError('Ferrum reaction SVG is missing its separate canvas layer')
	svg.remove(layer)
	return cropped(svg)

def fumarate_svg(cdml_path: Path, root: E._Element, feature: str | None) -> str:
	# The reaction frame depicts E geometry directly while preserving both CDML carrier marks.
	mol = root.find(CDML + 'molecule')
	left, right = [f"{mol.get('id')}/{a.get('id')}" for a in mol.findall(CDML + 'atom')[:2]]
	return reaction_svg({
		'schema': 'ferrum-reaction-v2', 'initial': {'cdml_file': cdml_path.name},
		'canvas': {'width': 600, 'height': 400, 'background': '#ffffff'},
		'highlights': [{'kind': 'bond', 'bond': {'a': left, 'b': right}, 'color': '#90ddca'}]
			if feature == 'double' else [],
		'steps': [],
	})

@cache
def structure(name: str, feature: str | None = None) -> str:
	WORK.mkdir(exist_ok=True, parents=True)
	smiles, _, direction = CATALOG[name]
	if name.endswith('-coa'):
		svg = E.fromstring(coa_entity(name, smiles).encode())
	else:
		highlights = {
			('citrate', 'hydroxyl'): (5, '#90ddca'),
			('isocitrate', 'hydroxyl'): (9, '#90ddca'),
			('malate', 'hydroxyl'): (5, '#90ddca'),
			('oxaloacetate', 'carbonyl'): (5, '#90ddca'),
			('ketoglutarate', 'carbonyl'): (6, '#90ddca'),
		}
		bond_highlights = {
			('succinate', 'single'): (3, 4, '#90ddca'),
		}
		marked = highlights.get((name, feature))
		marked_bond = bond_highlights.get((name, feature))
		cdml = smiles_cdml(smiles, expanded=True, direction=direction)
		cdml_path = WORK / f'{name}.cdml'
		cdml_path.write_text(cdml)
		verify_interchange(cdml_path, smiles)
		root = E.fromstring(cdml.encode())
		if name == 'fumarate':
			svg = E.fromstring(fumarate_svg(cdml_path, root, feature).encode())
		else:
			size, width = ('20', '1.9') if name == 'malate' else ('16', '1.7')
			root.insert(0, E.Element(CDML + 'standard', font_size=size, line_width=width))
			svg = E.fromstring(render(
				E.tostring(root, encoding='unicode'),
				atoms=(marked,) if marked else (), bonds=(marked_bond,) if marked_bond else (),
			).encode())
	mark = '-' + feature if feature else ''
	(WORK / f'{name}{mark}.svg').write_text(E.tostring(svg, encoding='unicode'))
	return E.tostring(svg, encoding='unicode')

# The archive cards give the large structures space. The live fitted cards also carry the cycle map.
REACTION_DETAILS = {
	2: ('Isomerization', ('citrate', 'hydroxyl', 'Citrate \xb7 6C'), ('isocitrate', 'hydroxyl', 'Isocitrate \xb7 6C'),
		'Water leaves citrate, then adds to cis-aconitate.',
		'The hydroxyl moves to the neighboring carbon.'),
	4: ('Oxidative decarboxylation', ('ketoglutarate', None, '\u03b1-Ketoglutarate \xb7 5C'),
		('succinyl-coa', None, 'Succinyl-CoA \xb7 4C'), 'CoA and NAD\u207a enter. CO\u2082 and NADH leave.',
		'SCoA marks the sulfur linking CoA to the four-carbon acyl group.'),
	5: ('Substrate-level phosphorylation', ('succinyl-coa', None, 'Succinyl-CoA \xb7 4C'),
		('succinate', None, 'Succinate \xb7 4C'), 'GDP and P\u1d62 enter. GTP and free CoA leave.',
		'SCoA marks the thioester. The ADP-specific enzyme makes ATP.'),
	7: ('Hydration', ('fumarate', 'double', 'Fumarate \xb7 4C'), ('malate', 'hydroxyl', 'L-Malate \xb7 4C'),
		'Water adds across the double bond.', 'One carbon gains a hydroxyl and the other gains hydrogen.'),
	8: ('Oxidation', ('malate', 'hydroxyl', 'L-Malate \xb7 4C'), ('oxaloacetate', 'carbonyl', 'Oxaloacetate \xb7 4C'),
		'NAD\u207a accepts a hydride. H\u207a enters solution.', 'Oxidation of the hydroxyl regenerates the carbonyl.'),
}


def reaction_details() -> None:
	def label(x: int, y: int, text: str, size: int, color: str = '#193b51') -> str:
		return (f'<text x="{x}" y="{y}" text-anchor="middle" fill="{color}" font-weight="600" '
			f'font-size="{size}">{escape(text)}</text>')

	for step, (title, left, right, note, change) in REACTION_DETAILS.items():
		body = [label(300, 24, f'Citric acid cycle \xb7 Step {step}', 19),
			label(300, 55, title, 26), label(300, 173, '\u2192', 32, '#007561')]
		for x, (key, feature, name) in zip((136, 464), (left, right), strict=True):
			body.append(panel(structure(key, feature), x-128, 75, 256, 178))
			body.append(label(x, 281, name, 20))
		body.extend((label(300, 322, note, 17, '#007561'), label(300, 351, change, 17)))
		desc = f'{left[2]} becomes {right[2]}. {note} {change}'
		credit = 'Ferrum Chemical Forge 26.12.0. ' + ' | '.join(
			f'{key}: {CATALOG[key][0]} {CATALOG[key][1]}' for key in (left[0], right[0]))
		svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="600" height="365" viewBox="0 0 600 365" '
			'role="img" aria-labelledby="title desc" font-family="Atkinson Hyperlegible Next, sans-serif">\n'
			f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>\n'
			f'<metadata>{escape(credit)}</metadata>\n' + '\n'.join(body) + '\n</svg>\n')
		(CARDS / f'step-{step}.drawn.svg').write_text(svg, encoding='utf-8')


def main() -> None:
	for name in CATALOG:
		structure(name)


if __name__ == '__main__':
	main()
