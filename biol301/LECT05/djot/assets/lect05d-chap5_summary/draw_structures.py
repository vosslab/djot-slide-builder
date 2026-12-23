"""Render source-backed course-original molecular figures with RDKit."""
import pathlib
import argparse

# PIP3 modules
import rdkit.Chem
import rdkit.Chem.Draw.rdMolDraw2D

HERE = pathlib.Path(__file__).resolve().parent
SIZES = {
    "hydrocortisone_acetate": (720, 520),
    "tripalmitin": (1200, 420),
    "linoleic_acid": (1100, 380),
    "propanoic_acid": (520, 340),
}

def parse_args() -> argparse.Namespace:
	"""Parse the required output directory."""
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument(
		"-o", "--output-dir", dest="output_dir", type=pathlib.Path, required=True,
		help="Directory for generated SVG files",
	)
	return parser.parse_args()


def draw_molecule(name: str, smiles: str, output_dir: pathlib.Path) -> None:
	"""Render one molecule as SVG in the selected output directory."""
	mol = rdkit.Chem.MolFromSmiles(smiles)
	if mol is None:
		raise ValueError(f"RDKit could not parse {name}")
	rdkit.Chem.rdDepictor.Compute2DCoords(mol)
	width, height = SIZES[name]
	drawer = rdkit.Chem.Draw.rdMolDraw2D.MolDraw2DSVG(width, height)
	opts = drawer.drawOptions()
	opts.clearBackground = False
	opts.padding = 0.08
	opts.fixedBondLength = 32
	opts.bondLineWidth = 2.0
	opts.minFontSize = 17
	opts.maxFontSize = 27
	opts.addStereoAnnotation = False
	opts.useBWAtomPalette()
	drawer.DrawMolecule(mol)
	drawer.FinishDrawing()
	output_path = output_dir / f"{name}.drawn.svg"
	output_path.write_text(drawer.GetDrawingText())


def draw_glucose_chair(output_dir: pathlib.Path) -> None:
	"""Write the course-original beta-D-glucose 4C1 chair projection."""
	# Axial hydrogen bonds alternate down and up; major substituents are equatorial.
	chair = (
r'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 820 500" role="img" aria-labelledby="title desc">
<title id="title">D-glucose chair projection</title>
<desc id="desc">Beta-D-glucose in the 4C1 chair conformation, with '''
		+ r'''axial hydrogens alternating and the hydroxyl and '''
		+ r'''hydroxymethyl groups equatorial.</desc>
<g fill="none" stroke="#111827" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
<path d="M465 135 L600 215 L525 305 L370 305 L295 215 L345 125 Z"/>
<path d="M525 305 L370 305" stroke-width="6"/>
<!-- axial hydrogens: down, up, down, up, down -->
<path d="M600 215 V295 M525 305 V225 M370 305 V385 M295 215 V135 M345 125 V205"/>
<!-- equatorial substituents: beta-D-glucose 4C1 -->
<path d="M600 215 L682 180 M525 305 L600 350 M370 305 L290 266 M295 215 L218 257 M345 125 L273 82"/>
</g>
<g fill="#111827" font-family="Atkinson Hyperlegible Next,Arial,sans-serif" font-size="31" text-anchor="middle">
<text x="465" y="145">O</text>
<text x="600" y="335">H</text>
<text x="525" y="218">H</text>
<text x="370" y="430">H</text>
<text x="295" y="128">H</text>
<text x="345" y="226">H</text>
<text x="716" y="185">OH</text>
<text x="627" y="365">OH</text>
<text x="264" y="270">OH</text>
<text x="185" y="270">OH</text>
<text x="245" y="78">CH&#x2082;OH</text>
</g>
</svg>
'''
	)
	output_path = output_dir / "glucose-chair.drawn.svg"
	output_path.write_text(chair)


def main() -> None:
	"""Render molecular figures into an explicit output directory."""
	args = parse_args()
	args.output_dir.mkdir(parents=True, exist_ok=True)
	for line in (HERE / "molecule_structures.smi").read_text().splitlines():
		line = line.strip()
		if not line or line.startswith("#"):
			continue
		name, smiles = line.split(maxsplit=1)
		draw_molecule(name, smiles, args.output_dir)
	draw_glucose_chair(args.output_dir)


if __name__ == "__main__":
	main()
