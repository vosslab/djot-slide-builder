"""Render the BIOL 301 amino-acid and peptide illustrations from the molecular catalog."""

import collections.abc
import math
from pathlib import Path
from xml.sax.saxutils import escape

from lxml import etree
from rdkit import Chem
import yaml

from biol301.chemistry.ferrum import molecule, molecule_cdml, panel

ROOT = Path(__file__).resolve().parents[2]
PROTEIN = ROOT / "LECT04/djot/assets/lect04e-protein"
DIFFRACTION = ROOT / "LECT22/djot/assets/lect22b-diff22"
PROCESSING = ROOT / "LECT25/djot/assets/lect25b-post-translation"
CATALOG = yaml.safe_load(Path(__file__).with_suffix(".yaml").read_text())
NS = "{http://www.w3.org/2000/svg}"
TEAL = "#9ce5d7"
GOLD = "#ffd375"
VIOLET = "#d6b9ff"


def label(x: float, y: float, words: str, size: float = 29) -> str:
	return (f'<text x="{x:g}" y="{y:g}" text-anchor="middle" font-family="Arial,sans-serif" '
		f'font-weight="600" font-size="{size:g}" fill="#20394a">{escape(words)}</text>')


def save(
	path: Path, title: str, description: str, width: int, height: int, parts: collections.abc.Iterable[str],
) -> None:
	svg = (f'<svg xmlns="{NS[1:-1]}" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
		f'role="img"><title>{escape(title)}</title><desc>{escape(description)}</desc>\n'
		+ "\n".join(parts) + "\n</svg>\n")
	path.write_text(svg, encoding="ascii", errors="xmlcharrefreplace")


def annotated(
	key: str,
	*,
	expanded: bool = False,
	atom_marks: collections.abc.Iterable[tuple[int, str]] = (),
	bond_marks: collections.abc.Iterable[tuple[int, int]] = (),
	sidechain: bool = False,
) -> str:
	"""Place emphasis behind Ferrum's glyphs at the editable CDML atom coordinates."""
	svg = etree.fromstring(molecule(key, expanded=expanded).encode())
	cdml = etree.fromstring(molecule_cdml(key, expanded=expanded).encode())
	points = [(float(p.get("x")), float(p.get("y"))) for p in cdml.findall(".//{*}atom/{*}point")]
	underlay = etree.Element(NS + "g")
	if sidechain and key != "glycine-zwitterion":
		mol = Chem.MolFromSmiles(CATALOG[key]["smiles"])
		backbone = mol.GetSubstructMatch(Chem.MolFromSmarts("[N+]-[CX4]-C(=O)[O-]"))
		if not backbone:
			raise ValueError(key)
		side = set(range(mol.GetNumAtoms())) - set(backbone)
		bond_marks = [(b.GetBeginAtomIdx(), b.GetEndAtomIdx()) for b in mol.GetBonds()
			if b.GetBeginAtomIdx() in side or b.GetEndAtomIdx() in side]
	for a, b in bond_marks:
		x1, y1 = points[a]
		x2, y2 = points[b]
		etree.SubElement(underlay, NS + "line", x1=str(x1), y1=str(y1), x2=str(x2), y2=str(y2),
			stroke=TEAL if sidechain else GOLD, **{"stroke-width": "8", "stroke-linecap": "round"})
	for index, color in atom_marks:
		x, y = points[index]
		etree.SubElement(underlay, NS + "circle", cx=str(x), cy=str(y), r="10", fill=color)
	svg.insert(0, underlay)
	return etree.tostring(svg, encoding="unicode")


def gallery(
	path: Path, title: str, groups: collections.abc.Sequence[str], cols: int, footnote: str | None = None,
) -> None:
	"""Use a single bond scale across all amino acids in a comparison."""
	rows = math.ceil(len(groups) / cols)
	width, height = 1120, 225 * rows + (42 if footnote else 8)
	cell_width = width / cols
	drawings = []
	for code in groups:
		key = "glycine-zwitterion" if code == "gly" else "aa-" + code
		svg = annotated(key, sidechain=True)
		_, _, w, h = map(float, etree.fromstring(svg.encode()).get("viewBox").split())
		name = "Glycine" if code == "gly" else CATALOG[key]["name"].split(" (")[0]
		drawings.append((svg, w, h, name, code))
	scale = min(min((cell_width-26)/w, 155/h) for _, w, h, _, _ in drawings)
	parts = []
	for i, (svg, w, h, name, code) in enumerate(drawings):
		row, col = divmod(i, cols)
		n_row = min(cols, len(drawings) - row*cols)
		cx = width/2 + (col - (n_row-1)/2)*cell_width
		cy = 94 + row*225
		parts.append(panel(svg, cx-w*scale/2, cy-h*scale/2, w*scale, h*scale))
		charge = {"asp":" (-)", "glu":" (-)", "his":" (+)", "arg":" (+)", "lys":" (+)"}.get(code, "")
		parts.append(label(cx, cy+109, name + " * " + code.title() + charge, 26))
	if footnote:
		parts.append(label(width/2, height-8, footnote, 22))
	save(path, title, "Side-chain bonds are accented in teal. Glycine has H as its side chain.", width, height, parts)


def alanine() -> None:
	svg = annotated("alanine-alpha-h", expanded=True, atom_marks=[(1, GOLD)], bond_marks=[])
	save(PROTEIN/"alanine-alpha-carbon.drawn.svg", "Four groups around the alpha carbon",
		"The central carbon of L-alanine is marked in gold. Its side chain is methyl.", 660, 410,
		[panel(svg, 95, 7, 470, 326), label(330, 385, "Alanine side chain (R) = CH\u2083", 30)])


def peptides() -> None:
	parts = [
		panel(annotated("glycine-condensation", expanded=True, atom_marks=[(6, TEAL), (7, TEAL)]), 60, 10, 330, 145),
		label(437, 97, "+", 38),
		panel(annotated("alanine-condensation", expanded=True, atom_marks=[(0, TEAL)]), 514, 10, 320, 145),
		label(225, 184, "Glycine"), label(674, 184, "Alanine"),
		label(450, 240, "\u2193   OH + H form water", 29),
		panel(annotated("peptide-ga", expanded=True, bond_marks=[(4,6)]), 35, 265, 576, 170),
		label(630, 365, "+", 38), panel(annotated("water", atom_marks=[(0,TEAL),(1,TEAL),(2,TEAL)]), 703, 306, 134, 70),
		label(320, 477, "Gly-Ala  *  peptide bond in gold"), label(770,477,"Water")]
	save(PROTEIN/"gly-ala-condensation.drawn.svg", "Condensation of glycine and alanine",
		"Glycine and alanine yield glycylalanine and water. Gold marks the new amide bond.", 900, 505, parts)
	svg = annotated("peptide-asv", bond_marks=[(4,5),(10,11)], atom_marks=[(15,TEAL),(16,VIOLET)])
	save(PROTEIN/"asv-peptide.drawn.svg", "Ala-Ser-Val", "Gold marks the two peptide bonds. "
		"Teal marks the amino nitrogen and violet the terminal carboxyl carbon.", 820, 425,
		[panel(svg, 48, 8, 725, 315), label(410,367,"Ala-Ser-Val   *   read from teal N to violet C"),
		label(410,406,"Two peptide bonds in gold",24)])
	svg = annotated("peptide-gpsqp", bond_marks=[(2,4),(9,11),(15,17),(24,26)], atom_marks=[(0,TEAL),(31,VIOLET)])
	save(PROTEIN/"gpsqp-peptide.drawn.svg","Gly-Pro-Ser-Gln-Pro","Gold marks the four peptide bonds. "
		"Teal marks the amino nitrogen and violet the terminal carboxyl carbon.", 860, 555,
		[panel(svg,70,5,720,465),label(430,513,"Gly-Pro-Ser-Gln-Pro   *   read from teal N to violet C", 28) ])


def isopeptide() -> None:
	# Preserve the original paired ubiquitin silhouettes and residue labels.
	old = etree.parse(PROCESSING/"mod25-ubiquitin-linkage.drawn.svg")
	context = old.xpath('//*[@id="distal-and-proximal-ubiquitin"]')[0]
	svg = annotated("gly76-lys48-model", bond_marks=[(5,7)])
	save(PROCESSING/"gly76-lys48-linkage.drawn.svg","Lys48-linked diubiquitin",
		"The gold bond joins the terminal carbonyl carbon of Gly76 to the side-chain nitrogen of Lys48. "
		"Acetyl and methylamide caps stand in for the rest of each protein.", 454, 420,
		['<g transform="translate(89 0)">'+etree.tostring(context,encoding="unicode")+'</g>',
		panel(svg, 9, 232, 436, 141), label(227,402,"Gly76-Lys48 isopeptide bond",22)])


def main() -> None:
	alanine()
	for category, codes, count, footnote in [
		("nonpolar", "gly ala val leu ile met pro phe trp",3, "Glycine has H as its side chain."),
		("polar", "ser thr cys asn gln tyr",3, None),
		("charged", "asp glu lys arg his",3, "Histidine shown protonated; its side-chain charge depends on pH.")]:
		gallery(PROTEIN/f"amino-{category}.drawn.svg",category.title() + " side chains",codes.split(),count,footnote)
	gallery(DIFFRACTION/"diff22-sidechains-ferrum.drawn.svg", "Side chains have different shapes",
		["gly","ala","val","trp"],2,"Compare H, methyl, a branched chain, and fused five- and six-membered rings.")
	peptides()
	isopeptide()


if __name__ == "__main__":
	main()
