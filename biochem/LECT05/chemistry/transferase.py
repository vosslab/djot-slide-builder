"""Show both carbon skeletons and the amino nitrogen in EC 2.6.1.44."""

import pathlib

import lxml.etree

from biol301.chemistry import ferrum

ASSETS = pathlib.Path(__file__).resolve().parents[1] / "djot/assets/lect05b-enzymes"

# https://enzyme.expasy.org/EC/2.6.1.44 in the lecture's left-to-right order.
STRUCTURES = (
	("Glycine", "[NH3+]CC(=O)[O-]", (0, 2), 0),
	("Pyruvate", "CC(=O)C(=O)[O-]", (0, 3), None),
	("Glyoxylate", "O=CC(=O)[O-]", (0, 2), None),
	("L-Alanine", "C[C@H]([NH3+])C(=O)[O-]", (0, 3), 2),
)


def main() -> None:
	parts = [
		'<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="372" viewBox="0 0 1440 372" role="img">',
		'<title>Glycine and pyruvate interconvert with glyoxylate and L-alanine</title>',
		'<desc>A reversible reaction shows glycine plus pyruvate forming glyoxylate plus L-alanine; '
		'the amino group is highlighted on glycine and alanine.</desc>',
		'<g font-family="Atkinson Hyperlegible Next, Arial, sans-serif" '
		'text-anchor="middle" font-weight="bold" fill="#18374b">',
		'<text x="320" y="170" font-size="58">+</text>',
		'<text x="1120" y="170" font-size="58">+</text>',
		'<path d="M666 132h108l-18 -14 M774 168H666l18 14" fill="none" stroke="#126872" stroke-width="6"/>',
	]
	for x, (name, smiles, direction, nitrogen) in zip((146, 494, 946, 1294), STRUCTURES, strict=True):
		cdml = ferrum.smiles_cdml(smiles, expanded=True, direction=direction)
		root = lxml.etree.fromstring(cdml.encode())
		root.insert(0, lxml.etree.Element(ferrum.CDML + "standard", font_size="15", line_width="1.45"))
		atoms = () if nitrogen is None else ((nitrogen, "#ffd580"),)
		svg = ferrum.render(lxml.etree.tostring(root, encoding="unicode"), atoms=atoms)
		parts.append(ferrum.panel(svg, x - 142, 8, 284, 275))
		parts.append(f'<text x="{x}" y="349" font-size="42">{name}</text>')
	parts.append('</g></svg>')
	(ASSETS / "amino-transfer.drawn.svg").write_text("\n".join(parts), encoding="utf-8")


if __name__ == "__main__":
	main()
