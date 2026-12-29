"""Draw the sulfur comparison and the three unlabeled L-amino acids in 02E."""

import pathlib

import lxml.etree

from biol301.chemistry import ferrum

ASSETS = pathlib.Path(__file__).resolve().parents[1] / "djot/assets/lect02e-ch3-amino_acids"

# wwPDB CCD MET, CYS, ASN and ASP with a common NH3+ / COO- backbone.
# Keep the same atom order across the three side-chain choices.
STRUCTURES = {
	"methionine": (
		"CSCC[C@H]([NH3+])C(=O)[O-]", (0, 6), 1, "Methionine structure",
		"An amino acid with a protonated amino group and carboxylate; the sulfur in its side chain is highlighted.",
	),
	"cysteine": (
		"SC[C@H]([NH3+])C(=O)[O-]", (0, 4), 0, "Cysteine structure",
		"An amino acid with a protonated amino group and carboxylate; its side-chain SH group is highlighted.",
	),
	"asparagine": (
		"NC(=O)C[C@H]([NH3+])C(=O)[O-]", (1, 6), 0, "Amino acid with a terminal C(=O)NH\u2082 side chain",
		"The backbone has NH\u2083\u207a and COO\u207b groups. The highlighted nitrogen is on the side-chain "
		"C(=O)NH\u2082 group.",
	),
	"aspartic-acid": (
		"OC(=O)C[C@H]([NH3+])C(=O)[O-]", (1, 6), 0, "Amino acid with a terminal C(=O)OH side chain",
		"The backbone has NH\u2083\u207a and COO\u207b groups. The highlighted OH is on the side-chain C(=O)OH group.",
	),
	"aspartate": (
		"[O-]C(=O)C[C@H]([NH3+])C(=O)[O-]", (1, 6), 0, "Amino acid with a terminal C(=O)O\u207b side chain",
		"The backbone has NH\u2083\u207a and COO\u207b groups. The highlight marks the negatively charged oxygen of the "
		"side-chain C(=O)O\u207b group.",
	),
}


def main() -> None:
	drawings = {}
	for name, (smiles, direction, index, title, description) in STRUCTURES.items():
		cdml = ferrum.smiles_cdml(smiles, expanded=True, direction=direction)
		svg = ferrum.render(cdml, atoms=((index, "#ffd580"),))
		root = lxml.etree.fromstring(svg.encode())
		root.set("role", "img")
		namespace = lxml.etree.QName(root).namespace
		for i, (tag, text) in enumerate((("title", title), ("desc", description))):
			node = lxml.etree.Element(f"{{{namespace}}}{tag}")
			node.text = text
			root.insert(i, node)
		drawings[name] = root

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
