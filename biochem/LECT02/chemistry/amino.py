"""Draw the sulfur comparison and the three unlabeled L-amino acids in 02E."""

import pathlib

import lxml.etree

from biol301.chemistry import ferrum

ASSETS = pathlib.Path(__file__).resolve().parents[1] / "djot/assets/lect02e-ch3-amino_acids"

# wwPDB CCD MET, CYS, ASN and ASP with a common NH3+ / COO- backbone.
# Keep the same atom order across the three side-chain choices.
STRUCTURES = {
	"methionine": ("CSCC[C@H]([NH3+])C(=O)[O-]", (0, 6), 1),
	"cysteine": ("SC[C@H]([NH3+])C(=O)[O-]", (0, 4), 0),
	"asparagine": ("NC(=O)C[C@H]([NH3+])C(=O)[O-]", (1, 6), 0),
	"aspartic-acid": ("OC(=O)C[C@H]([NH3+])C(=O)[O-]", (1, 6), 0),
	"aspartate": ("[O-]C(=O)C[C@H]([NH3+])C(=O)[O-]", (1, 6), 0),
}


def main() -> None:
	drawings = {}
	for name, (smiles, direction, index) in STRUCTURES.items():
		cdml = ferrum.smiles_cdml(smiles, expanded=True, direction=direction)
		svg = ferrum.render(cdml, atoms=((index, "#ffd580"),))
		drawings[name] = lxml.etree.fromstring(svg.encode())

	# Equal canvases keep the bond scale and caption baselines matched in the two panels.
	pair = (drawings["methionine"], drawings["cysteine"])
	width = max(float(svg.attrib["width"]) for svg in pair)
	height = max(float(svg.attrib["height"]) for svg in pair)
	for svg in pair:
		x, y, w, h = map(float, svg.attrib["viewBox"].split())
		svg.set("viewBox", f"{x + (w-width)/2} {y + (h-height)/2} {width} {height}")
		svg.set("width", str(width))
		svg.set("height", str(height))
	for name, svg in drawings.items():
		(ASSETS / f"{name}.drawn.svg").write_bytes(lxml.etree.tostring(svg))


if __name__ == "__main__":
	main()
