"""Render the BIOL 301 amino-acid and peptide illustrations from the molecular catalog."""

import collections.abc
import math
from pathlib import Path
from xml.sax.saxutils import escape

from lxml import etree
from rdkit import Chem
import yaml

from biol301.chemistry.ferrum import CDML, molecule, molecule_cdml, panel, render

ROOT = Path(__file__).resolve().parents[2]
PROTEIN = ROOT / "LECT04/djot/assets/lect04e-protein"
DIFFRACTION = ROOT / "LECT22/djot/assets/lect22b-diff22"
PROCESSING = ROOT / "LECT25/djot/assets/lect25b-post-translation"
CATALOG = yaml.safe_load(Path(__file__).with_suffix(".yaml").read_text())
TEAL = "#9ce5d7"
GOLD = "#ffd375"
VIOLET = "#d6b9ff"
FONT = "Atkinson Hyperlegible Next, Atkinson Hyperlegible, sans-serif"


def label(x: float, y: float, words: str, size: float = 29) -> str:
	return (f'<text x="{x:g}" y="{y:g}" text-anchor="middle" font-family="{FONT}" '
		f'font-weight="600" font-size="{size:g}" fill="#20394a">{escape(words)}</text>')


def save(
	path: Path, title: str, description: str, width: int, height: int, parts: collections.abc.Iterable[str],
) -> None:
	svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" '
		f'role="img"><title>{escape(title)}</title><desc>{escape(description)}</desc>\n'
		+ "\n".join(parts) + "\n</svg>\n")
	path.write_text(svg, encoding="ascii", errors="xmlcharrefreplace")


def annotated(
	key: str,
	*,
	expanded: bool = False,
	direction: tuple[int, int] | None = None,
	atom_marks: collections.abc.Iterable[tuple[int, str]] = (),
	bond_marks: collections.abc.Iterable[tuple[int, int]] = (),
	sidechain: bool = False,
	font_size: int | None = None,
) -> str:
	if sidechain and key != "glycine-zwitterion":
		mol = Chem.MolFromSmiles(CATALOG[key]["smiles"])
		backbone = mol.GetSubstructMatch(Chem.MolFromSmarts("[N+]-[CX4]-C(=O)[O-]"))
		if not backbone:
			raise ValueError(key)
		side = set(range(mol.GetNumAtoms())) - set(backbone)
		bond_marks = [(b.GetBeginAtomIdx(), b.GetEndAtomIdx()) for b in mol.GetBonds()
			if b.GetBeginAtomIdx() in side or b.GetEndAtomIdx() in side]
	bonds = tuple((a, b, TEAL if sidechain else GOLD) for a, b in bond_marks)
	standard = None
	if font_size:
		standard = {"font_size": str(font_size), "line_width": "3", "bond_width": "7", "wedge_width": "12"}
	return molecule(key, expanded=expanded, direction=direction, atoms=tuple(atom_marks), bonds=bonds,
		standard=standard)


def gallery(
	path: Path, title: str, groups: collections.abc.Sequence[str], cols: int, footnote: str | None = None,
	*, font_size: int = 21,
) -> None:
	"""Use matched bond scales in the L04 side-chain comparisons."""
	rows = math.ceil(len(groups) / cols)
	is_course_gallery = path.parent == PROTEIN
	row_height = 206 if is_course_gallery else 225
	width = 900 if is_course_gallery else 1120
	height = row_height * rows + (46 if footnote else 8)
	cell_width = width / cols
	drawings = []
	for code in groups:
		key = "aa-" + code
		svg = annotated(key, sidechain=code != "gly", expanded=code == "gly",
			font_size=font_size if is_course_gallery else None)
		_, _, w, h = map(float, etree.fromstring(svg.encode()).get("viewBox").split())
		name = "Glycine" if code == "gly" else CATALOG[key]["name"].split(" (")[0]
		drawings.append((svg, w, h, name, code))
	scale = min(min((cell_width-18)/w, (row_height-52)/h) for _, w, h, _, _ in drawings)
	parts = []
	for i, (svg, w, h, name, code) in enumerate(drawings):
		row, col = divmod(i, cols)
		n_row = min(cols, len(drawings) - row*cols)
		cx = width/2 + (col - (n_row-1)/2)*cell_width
		cy = 82 + row*row_height
		parts.append(panel(svg, cx-w*scale/2, cy-h*scale/2, w*scale, h*scale))
		charge = {"asp": " (-)", "glu": " (-)", "his": " (+)", "arg": " (+)", "lys": " (+)"}.get(code, "")
		parts.append(label(cx, cy+100, name + " \u00b7 " + code.title() + charge, 29))
	if footnote:
		parts.append(label(width/2, height-10, footnote, 25))
	save(path, title, "Teal accents mark the side-chain bonds.", width, height, parts)


def diffraction_sidechains() -> None:
	"""Compare four side-chain shapes at the same projected bond scale."""
	examples = [
		("aa-gly", "Glycine \u00b7 H"),
		("aa-ala", "Alanine \u00b7 methyl"),
		("aa-val", "Valine \u00b7 branched"),
		("aa-trp", "Tryptophan \u00b7 fused rings"),
	]
	drawings = []
	for key, caption in examples:
		svg = annotated(key, sidechain=key != "aa-gly", font_size=21)
		_, _, width, height = map(float, etree.fromstring(svg.encode()).get("viewBox").split())
		drawings.append((svg, width, height, caption))
	scale = min(min(380 / width, 184 / height) for _, width, height, _ in drawings)
	parts = []
	for i, (svg, width, height, caption) in enumerate(drawings):
		row, col = divmod(i, 2)
		cx, cy = 215 + col * 410, 105 + row * 238
		w, h = width * scale, height * scale
		parts.extend([panel(svg, cx - w / 2, cy - h / 2, w, h), label(cx, cy + 119, caption, 29)])
	save(DIFFRACTION / "diff22-sidechains-ferrum.drawn.svg", "Side chains have different shapes",
		"Teal accents mark the side-chain bonds. Glycine has H as its side chain.", 840, 477, parts)


def alpha_focus() -> None:
	"""Let Ferrum draw four bonds and use its R pseudoatom for the variable attachment."""
	cdml = etree.fromstring(molecule_cdml("alanine-alpha-h", expanded=True).encode())
	sidechain = cdml.findall(f".//{CDML}atom")[0]
	sidechain.attrib.update({"name": "R", "hydrogens": "off", "show": "yes"})
	sidechain.attrib.pop("explicit_hydrogens")
	svg = render(etree.tostring(cdml, encoding="unicode"), atoms=((1, GOLD),))
	save(PROTEIN/"alpha-carbon-focus.drawn.svg", "The alpha carbon in an amino acid",
		"The marked alpha carbon bonds to an amino group, a carboxyl group, hydrogen, and a variable R group.",
		650, 374, [panel(svg, 15, 8, 620, 302), label(325, 349, "R = variable side chain", 30)])


def alanine() -> None:
	svg = annotated("alanine-alpha-h", expanded=True, atom_marks=[(1, GOLD)], bond_marks=[])
	save(PROTEIN/"alanine-alpha-carbon.drawn.svg", "Four groups around the alpha carbon",
		"The central carbon of L-alanine is marked in gold. Its side chain is methyl.", 660, 410,
		[panel(svg, 95, 7, 470, 326), label(330, 385, "Alanine side chain (R) = CH\u2083", 30)])


def peptides() -> None:
	glycine = annotated("glycine-condensation", direction=(1, 4), expanded=True, atom_marks=[(6, TEAL), (7, TEAL)])
	alanine = annotated("alanine-condensation", direction=(1, 4), expanded=True, atom_marks=[(0, TEAL)])
	parts = [
		panel(glycine, 113, 6, 224, 153), label(437, 97, "+", 38), panel(alanine, 514, 5, 320, 157),
		label(225, 191, "Glycine"), label(674, 191, "Alanine"),
		label(450, 240, "\u2193   OH + H form water", 29),
		panel(annotated("peptide-ga", direction=(1, 10), expanded=True, bond_marks=[(4,6)]), 35, 265, 576, 170),
		label(630, 365, "+", 38), panel(annotated("water", atom_marks=[(0,TEAL),(1,TEAL),(2,TEAL)]), 721, 314, 98, 54),
		label(320, 477, "Gly-Ala  \u00b7  peptide bond in gold"), label(770,477,"Water")]
	save(PROTEIN/"gly-ala-condensation.drawn.svg", "Condensation of glycine and alanine",
		"Glycine and alanine yield glycylalanine and water. Gold marks the new amide bond.", 900, 505, parts)
	svg = annotated("peptide-asv", direction=(15, 16), expanded=True,
		bond_marks=[(4,5),(10,11)], atom_marks=[(15,TEAL),(16,VIOLET)])
	save(PROTEIN/"asv-peptide.drawn.svg", "Ala-Ser-Val", "Gold marks the two peptide bonds. "
		"Teal marks the amino nitrogen and violet the terminal carboxyl carbon.", 820, 425,
		[panel(svg, 48, 8, 725, 315), label(410,367,"Ala-Ser-Val   \u00b7   read from teal N to violet C"),
		label(410,406,"Two peptide bonds in gold",24)])
	direction = (0, 31)
	svg = annotated("peptide-gpsqp", direction=direction, bond_marks=[(2,4),(9,11),(15,17),(24,26)],
		atom_marks=[(0,TEAL),(31,VIOLET)], strong=True)
	svg_root = etree.fromstring(svg.encode())
	coords = etree.fromstring(molecule_cdml("peptide-gpsqp", direction=direction).encode())
	points = list(coords.iter(CDML + "point"))
	ns = "{http://www.w3.org/2000/svg}"
	left, top, width, height = map(float, svg_root.get("viewBox").split())
	for index, name, dx, tip_x, tip_y, color in (
		(0, "N-terminus", -42, -10, -19, "#176568"), (31, "C-terminus", 46, 16, -9, "#5d4183"),
	):
		x, y = (float(points[index].get(axis)) for axis in ("x", "y"))
		tx, ty = x + dx, top - 12
		etree.SubElement(svg_root, ns+"path", d=f"M{tx} {ty+5}L{x+tip_x} {y+tip_y}",
			fill="none", stroke=color, attrib={"stroke-width": "1.6"})
		txt = etree.fromstring(label(tx, ty, name, 18).encode())
		txt.set("fill", color)
		svg_root.append(txt)
	svg_root.set("viewBox", f"{left-12} {top-35} {width+40} {height+35}")
	save(PROTEIN/"gpsqp-peptide.drawn.svg", "Gly-Pro-Ser-Gln-Pro",
		"Gold marks the four peptide bonds. Teal marks the amino nitrogen and violet the terminal carboxyl carbon.",
		760, 505, [panel(etree.tostring(svg_root, encoding="unicode"), 14, 9, 732, 432),
			label(380, 481, "Gly-Pro-Ser-Gln-Pro", 34)])



def isopeptide() -> None:
	old = etree.parse(PROCESSING / "mod25-ubiquitin-linkage.drawn.svg")
	context = old.xpath('//*[@id="distal-and-proximal-ubiquitin"]')[0]
	ns = "{http://www.w3.org/2000/svg}"
	shapes = context.findall(ns + "g")
	anchors = context.findall(ns + "circle")
	if ([shape.attrib["id"] for shape in shapes] != ["donor-ubiquitin", "acceptor-ubiquitin"]
		or len(anchors) != 2 or float(anchors[0].attrib["cx"]) <= float(anchors[1].attrib["cx"])):
		raise ValueError("Expected archived ubiquitin groups and attachment points in Gly76, Lys48 order.")
	# Reposition whole ubiquitin shapes around the attachment points from the archived figure.
	sites = ((161, 79, -64), (435, 67, 220))
	inset = ['<g id="distal-and-proximal-ubiquitin">']
	for shape, anchor, (x, y, angle) in zip(shapes, anchors, sites, strict=True):
		cx, cy = (float(anchor.attrib[axis]) for axis in ("cx", "cy"))
		placement = f"translate({x} {y}) rotate({angle}) scale(1.13) translate({-cx:g} {-cy:g})"
		silhouette = etree.tostring(shape, encoding="unicode")
		inset.append(f'<g transform="{placement}">{silhouette}</g>')
	inset.append('<path d="M161 79 C247 94 346 93 435 67" fill="none" stroke="#344651" '
		'stroke-width="4" stroke-linecap="round"/>')
	inset.append('<path d="M226 52 L207 57 168.31 75.5 M365 51 L390 53 427.27 64.59" '
		'fill="none" stroke="#344651" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>')
	for x, y, _ in sites:
		inset.append(f'<circle cx="{x}" cy="{y}" r="4.8" fill="{GOLD}" stroke="#344651" stroke-width="1.8"/>')
	inset.extend((label(226, 39, "Gly76", 32), label(365, 39, "Lys48", 32), "</g>"))
	svg = molecule("gly76-lys48-model", skeletal=True, bonds=((5, 7, GOLD),),
		standard={"font_size": "28", "line_width": "4.3", "bond_width": "8", "wedge_width": "10"})
	save(PROCESSING / "gly76-lys48-linkage.drawn.svg", "Lys48-linked diubiquitin",
		"The gold bond joins the terminal carbonyl carbon of Gly76 to the side-chain nitrogen of Lys48. "
		"Acetyl and methylamide caps stand in for the rest of each protein.", 590, 378,
		["".join(inset),
			panel(svg, 18, 119, 554, 219), label(295, 366, "Gly76\u2013Lys48 isopeptide bond", 27)])


def main() -> None:
	alanine()
	alpha_focus()
	for category, codes, count, footnote in [
		("nonpolar", "gly ala val leu ile met pro phe trp",3, "Glycine has H as its side chain."),
		("polar", "ser thr cys asn gln tyr",3, None),
		("charged", "asp glu lys arg his",3, "Histidine is shown protonated. Its side-chain charge depends on pH.")]:
		gallery(PROTEIN/f"amino-{category}.drawn.svg", category.title() + " side chains",
			codes.split(), count, footnote, font_size=25 if category == "nonpolar" else 21)
	peptides()


if __name__ == "__main__":
	main()
