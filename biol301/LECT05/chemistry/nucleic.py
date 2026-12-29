"""Generate Lecture 05C nucleobase figures with Ferrum 26.12.0.

Run from the repository root with python3 -m biol301.LECT05.chemistry.nucleic.
"""

import collections.abc
import pathlib
import xml.sax.saxutils

from lxml import etree

from biol301.chemistry import ferrum


BIOL301 = pathlib.Path(__file__).resolve().parents[2]
LECT05 = BIOL301 / "LECT05/djot/assets/lect05c-nucleic"
LECT24 = BIOL301 / "LECT24/djot/assets/lect24b-prok_gene_expression"
SVG = "{http://www.w3.org/2000/svg}"
STANDARD = {"line_width": "2.5px", "font_size": "20", "bond_width": "7"}
GOLD, TEAL = "#ffd580", "#86e0ca"

type Card = tuple[str, str, str, tuple[int, ...]]
PURINES = (
	("adenine", "Adenine (A)", "Purine: two rings", ()),
	("guanine", "Guanine (G)", "Purine: two rings", ()),
)
PYRIMIDINES = (
	("cytosine", "Cytosine (C)", "Pyrimidine: one ring", ()),
	("thymine", "Thymine (T)", "Pyrimidine: one ring", ()),
	("uracil", "Uracil (U)", "Pyrimidine: one ring", ()),
)
MODIFICATIONS = (
	(
		("n6-methyladenine", "N\u2076-Methyladenine", "N6: CH\u2083", (0,)),
		("5-methylcytosine", "5-Methylcytosine", "C5: CH\u2083", (0,)),
	),
	(
		("n2-methylguanine", "N\u00b2-Methylguanine", "N2: CH\u2083", (0,)),
		("5-hydroxymethylcytosine", "5-Hydroxymethylcytosine", "C5: CH\u2082OH", (0, 1)),
	),
)


def label(x: float, y: float, words: str, size: int, weight: int) -> str:
	"""Write a centered label using the course's diagram font."""
	content = xml.sax.saxutils.escape(words)
	result = (
		f'<text x="{x}" y="{y}" text-anchor="middle" fill="#20354A" '
		f'font-family="Atkinson Hyperlegible Next, Arial, sans-serif" '
		f'font-size="{size}" font-weight="{weight}">{content}</text>'
	)
	return result


def save(name: str, title: str, description: str, width: int, height: int, body: list[str],
	*, directory: pathlib.Path = LECT05) -> None:
	"""Save an accessible figure with a transparent canvas."""
	content = "\n".join(body)
	path = directory / f"{name}.drawn.svg"
	path.write_text(
		f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
		f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">\n'
		f'<title id="title">{title}</title>\n<desc id="description">{description}</desc>\n'
		f'{content}\n</svg>\n', encoding='ascii', errors='xmlcharrefreplace',
	)


def diagram(key: str, atom_indexes: tuple[int, ...]) -> etree._Element:
	marks = tuple((index, "#ECB6D1") for index in atom_indexes)
	return etree.fromstring(ferrum.molecule(key, skeletal=not atom_indexes, standard=STANDARD, atoms=marks))


def matched_panels(roots: list[etree._Element]) -> collections.abc.Iterator[str]:
	"""Pad each molecule at native scale so bond lengths match across panels."""
	boxes = [tuple(map(float, root.attrib["viewBox"].split())) for root in roots]
	max_width = max(box[2] for box in boxes) + 4
	max_height = max(box[3] for box in boxes) + 4
	for root, (x, y, w, h) in zip(roots, boxes, strict=True):
		left = x + (w - max_width) / 2
		top = y + (h - max_height) / 2
		root.attrib["viewBox"] = f"{left} {top} {max_width} {max_height}"
		yield etree.tostring(root, encoding="unicode")


def grid(name: str, title: str, description: str, rows: tuple[tuple[Card, ...], ...],
	*, cell: int = 240, caption: str = "") -> None:
	"""Arrange one family per row and keep bond lengths constant."""
	roots = [diagram(key, sites) for row in rows for key, _, _, sites in row]
	panels = matched_panels(roots)
	columns = max(map(len, rows))
	row_height = 219
	width = columns * cell
	body = []
	for index, row in enumerate(rows):
		for column, (_, name_label, family, _) in enumerate(row):
			center = width / 2 + cell * (column - (len(row) - 1) / 2)
			top = row_height * index
			body.append(ferrum.panel(next(panels), center - (cell-12)/2, top + 4, cell-12, 153))
			body.append(label(center, top + 182, name_label, 26, 700))
			if family:
				body.append(label(center, top + 208, family, 22, 400))
	height = row_height * len(rows)
	if caption:
		body.append(label(width / 2, height + 24, caption, 22, 400))
		height += 35
	save(name, title, description, width, height, body)


def modified_base_comparison(title: str, description: str) -> None:
	"""Put the two cytosine C5 bonds in the same orientation for comparison."""
	cards = (MODIFICATIONS[0][0], MODIFICATIONS[1][0], MODIFICATIONS[0][1], MODIFICATIONS[1][1])
	c5_directions = {"5-methylcytosine": (0, 1), "5-hydroxymethylcytosine": (1, 2)}
	roots = []
	for key, _, _, sites in cards:
		doc = etree.fromstring(ferrum.molecule_cdml(key, direction=c5_directions.get(key)).encode())
		doc.insert(0, etree.Element(ferrum.CDML + "standard", font_size="23", line_width="2.5"))
		for index, atom in enumerate(doc.iter(ferrum.CDML + "atom")):
			if atom.get("name") == "C":
				atom.set("show", "yes" if index in sites else "no")
				if index in sites:
					atom.set("hydrogens", "on")
			if index in sites:
				etree.SubElement(atom, ferrum.CDML + "font", size="31")
		marks = tuple((index, "#ECB6D1") for index in sites)
		roots.append(etree.fromstring(ferrum.render(etree.tostring(doc, encoding="unicode"), atoms=marks).encode()))
	# Both oriented cytosines have the same carbonyl at right and amino group at bottom.
	x, y, w, h = map(float, roots[2].get("viewBox").split())
	_, _, w_hm, h_hm = map(float, roots[3].get("viewBox").split())
	roots[2].set("viewBox", f"{x+w-w_hm} {y+h-h_hm} {w_hm} {h_hm}")
	body = []
	for i, (panel, (_, name, _, _)) in enumerate(zip(matched_panels(roots), cards, strict=True)):
		x, y = 346 * (i % 2), 189 * (i // 2)
		body.extend((ferrum.panel(panel, x+5, y+3, 336, 159), label(x+173, y+185, name, 27, 700)))
	save("modified-bases-ferrum", title, description, 692, 386, body)


def archived_base_families() -> None:
	"""Keep the earlier name-only, element-colored base comparisons."""
	colors = {"N": "#164d86", "O": "#a12b32"}
	for family, cards, title, description in (
		("purines", PURINES, "Two purine bases",
			"Adenine and guanine each have a five-membered ring fused to a six-membered ring."),
		("pyrimidines", PYRIMIDINES, "Three pyrimidine bases",
			"Cytosine, thymine and uracil each have one six-membered ring. "
			"Thymine has a methyl group where uracil has hydrogen."),
	):
		roots = []
		for key, _, _, _ in cards:
			doc = etree.fromstring(ferrum.molecule_cdml(key).encode())
			doc.insert(0, etree.Element(ferrum.CDML + "standard", **STANDARD))
			for atom in doc.iter(ferrum.CDML + "atom"):
				if color := colors.get(atom.get("name")):
					etree.SubElement(atom, ferrum.CDML + "font", color=color)
			art = ferrum.render(etree.tostring(doc, encoding="unicode"), skeletal=True)
			roots.append(etree.fromstring(art.encode()))
		body = ["<metadata>BIOL 301 course artwork. Ferrum 26.12.0. "
			"Verified structures and sources in LECT05/chemistry/nucleic.yaml. "
			"Historical filenames from the RDKit edition.</metadata>"]
		for i, (art, card) in enumerate(zip(matched_panels(roots), cards, strict=True)):
			body.append(ferrum.panel(art, i * 215 + 5, 5, 205, 158))
			body.append(label(i * 215 + 107.5, 192, card[1], 26, 700))
		for suffix in ("-rdkit", "-rdkit-repaired"):
			save(family + suffix, title, description + " Nitrogen is blue and oxygen is red.",
				215 * len(cards), 203, body)


def nucleotide_components() -> None:
	"""Keep the three color-coded nucleotide components in the comparison prompt."""
	groups = (
		((15, 16, 17, 18), "#FFECCC"),
		((0, 1, 2, 3, 4, 13, 14, 19), "#CCFFF5"),
		((5, 6, 7, 8, 9, 10, 11, 12), "#CEEBFD"),
	)
	marks = tuple((index, color) for indexes, color in groups for index in indexes)
	svg = ferrum.molecule("dcmp", standard=STANDARD, atoms=marks)
	for name in ("nucleotide-components-ferrum", "nucleotide-components"):
		save(name, "A nucleotide with one phosphate",
			"2-Deoxycytidine 5-prime monophosphate. Gold marks phosphate, green marks "
			"deoxyribose and blue marks cytosine.", 780, 399,
			[ferrum.panel(svg, 14, 14, 752, 371)])


def named_layout(key: str, direction: tuple[int, int]) -> etree._Element:
	doc = etree.fromstring(ferrum.molecule_cdml(key, direction=direction).encode())
	doc.insert(0, etree.Element(ferrum.CDML + "standard", **STANDARD))
	return doc


def matched_nucleosides() -> None:
	"""Compare the same projection on either side of the 2-prime substitution."""
	doc = named_layout("adenosine-matched", (11, 14))
	ribose = etree.fromstring(ferrum.render(etree.tostring(doc, encoding="unicode"), skeletal=True,
		atoms=((17, TEAL), (18, TEAL)), bonds=((17, 18, TEAL),)).encode())

	# Transfer Ferrum's coordinates and wedge styles between the matching sugar graphs.
	deoxy_doc = named_layout("deoxyadenosine-matched", (11, 14))
	cdml = ferrum.CDML
	for original, matched in zip(list(doc.iter(cdml + "atom"))[:-1],
		deoxy_doc.iter(cdml + "atom"), strict=True):
		if original.get("name") != matched.get("name"):
			raise ValueError("The nucleoside atom orders differ")
		matched.find(cdml + "point").attrib.update(original.find(cdml + "point").attrib)
	ribose_bonds = {(b.get("start"), b.get("end")): b.get("type") for b in doc.iter(cdml + "bond")}
	for bond in deoxy_doc.iter(cdml + "bond"):
		bond.set("type", ribose_bonds[bond.get("start"), bond.get("end")])
	for original, matched in zip(list(doc.iter(cdml + "tetrahedralDirectedBond"))[:-1],
		deoxy_doc.iter(cdml + "tetrahedralDirectedBond"), strict=True):
		if (original.get("start"), original.get("end")) != (matched.get("start"), matched.get("end")):
			raise ValueError("The shared stereocenters use different wedge bonds")
		matched.set("presentation", original.get("presentation"))
	deoxy = etree.fromstring(ferrum.render(etree.tostring(deoxy_doc, encoding="unicode"), skeletal=True,
		atoms=((17, TEAL),)).encode())
	deoxy.set("viewBox", ribose.get("viewBox"))
	panels = [(ribose, "Ribose", "2\u2032\u2013OH"), (deoxy, "2-Deoxyribose", "2\u2032\u2013H")]
	for reverse, name in enumerate(("dna-rna-sugars", "dna-rna-sugars-reversed")):
		ordered = panels if reverse else list(reversed(panels))
		body = []
		for x, (svg, sugar, substituent) in zip((200, 600), ordered, strict=True):
			body.extend([
				label(x, 34, sugar, 29, 700),
				ferrum.panel(etree.tostring(svg, encoding="unicode"), x-190, 53, 380, 210),
				label(x, 297, substituent, 28, 700),
			])
		body.append(label(400, 330, "Adenine attaches to C1\u2032 in both molecules", 22, 400))
		for suffix in ("", "-correct"):
			save(name + suffix, "Compare ribose and 2-deoxyribose",
				"The matched adenosine and 2-deoxyadenosine structures highlight C2-prime. "
				"Ribose carries hydroxyl. Deoxyribose carries hydrogen in its place.", 800, 343, body)


def annotated_layout(svg: str, labels: list[tuple[int, int, str, int]], frame: tuple[int, int, int, int]) -> str:
	"""Add diagram labels to native coordinates while retaining the Ferrum geometry."""
	root = etree.fromstring(svg.encode())
	for x, y, words, size in labels:
		root.append(etree.fromstring(label(x, y, words, size, 700).encode()))
	root.set("viewBox", " ".join(map(str, frame)))
	return etree.tostring(root, encoding="unicode")


def bridge_detail() -> None:
	"""Show the A C3-prime to G C5-prime bridge as a complete molecule."""
	bridge = ferrum.molecule("rna-ag", direction=(32, 9), skeletal=True, standard=STANDARD,
		atoms=((12, TEAL), (13, TEAL), (16, TEAL)),
		bonds=tuple((a, b, TEAL) for a, b in ((17, 16), (16, 13), (13, 12), (12, 11))))
	art = annotated_layout(bridge, [(114, 72, "3\u2032", 21), (260, 147, "5\u2032", 21),
		(10, 307, "A", 24), (465, 200, "G", 24)], (-36, -55, 550, 400))
	save("phosphodiester-linkage", "3-prime to 5-prime phosphodiester linkage",
		"The green path follows carbon 3-prime of the adenosine sugar through oxygen, phosphorus "
		"and oxygen to carbon 5-prime of the guanosine sugar.", 710, 560,
		[ferrum.panel(art, 7, 3, 696, 506),
			label(355, 533, "C3\u2032\u2013O\u2013P\u2013O\u2013C5\u2032", 28, 700)])


def rna_traces() -> None:
	"""Show the complete strand and then its first phosphodiester bond."""
	strand = ferrum.molecule("rna-agc", skeletal=True, direction=(55, 10),
		standard={"font_size": "24", "line_width": "2.8", "bond_width": "7"},
		atoms=tuple((i, TEAL) for i in (9, 13, 32, 36)) + tuple((i, GOLD) for i in (10, 33, 55, 60)),
		bonds=tuple((a, b, TEAL) for a, b in ((9, 10), (10, 13), (32, 33), (33, 36))))
	art = annotated_layout(strand, [(102, -326, "Adenine", 27), (412, -326, "Guanine", 27),
		(353, 254, "Cytosine", 27), (120, 73, "End phosphate", 22)], (29, -355, 482, 663))
	save("rna-three-unit-trace", "Three linked RNA nucleotides",
		"Adenine, guanine and cytosine in 5-prime to 3-prime order. Green marks the bridge oxygens. "
		"Gold marks each phosphorus and the free terminal hydroxyl.", 555, 730,
		[ferrum.panel(art, 5, 4, 545, 688), label(277, 719, "A \u2192 G \u2192 C", 27, 700)])
	bridge = ferrum.molecule("rna-ag", skeletal=True, standard={"font_size": "22", "line_width": "2.6"},
		atoms=((35, GOLD), (40, GOLD), (16, TEAL), (13, TEAL), (12, TEAL)),
		bonds=((17, 16, TEAL), (16, 13, TEAL), (13, 12, TEAL), (12, 11, TEAL)))
	root = etree.fromstring(bridge.encode())
	# Positions are offsets from the five sugar carbons in the native layout.
	atoms = etree.fromstring(ferrum.molecule_cdml("rna-ag").encode()).findall(".//{*}atom/{*}point")
	for n, (index, dx, dy) in enumerate(((20, -15, 17), (18, 1, 22), (17, 6, -13),
		(32, -19, 5), (33, 10, -8)), 1):
		x, y = (float(atoms[index].get(axis)) for axis in ("x", "y"))
		root.append(etree.fromstring(label(x+dx, y+dy, f"{n}\u2032", 17, 700).encode()))
	save("rna-phosphodiester-trace", "Trace the A-G linkage",
		"Gold marks the terminal phosphate and free hydroxyl. Green marks the O-P-O bridge.", 840, 520,
		[ferrum.panel(etree.tostring(root, encoding="unicode"), 5, 5, 830, 510)])


def atp_reference() -> None:
	"""Mark the three ATP phosphates in order from the ribose attachment."""
	svg = ferrum.molecule("atp", skeletal=True, direction=(6, 14),
		standard={"line_width": "2.5", "font_size": "23", "bond_width": "7"},
		atoms=((16, "#a7d9de"), (20, "#f8c77d"), (24, "#cdace1")))
	art = annotated_layout(svg, [(374, 97, "Ribose", 17), (659, 32, "\u03b3  Gamma", 20),
		(659, 99, "\u03b2  Beta", 20), (659, 153, "\u03b1  Alpha", 20)], (154, -18, 558, 243))
	save("atp-ferrum", "Adenosine triphosphate",
		"The alpha, beta and gamma phosphates are marked in order from the ribose attachment.",
		558, 243, [ferrum.panel(art, 0, 0, 558, 243)])


def x_gal() -> None:
	"""Draw the beta-D-galactoside with the source stereochemistry."""
	svg = ferrum.molecule("x-gal", skeletal=True,
		standard={"line_width": "2px", "font_size": "16", "bond_width": "6"})
	save("regul24-xgal-ferrum", "X-gal", "Beta-D-galactose is connected through oxygen "
		"to a bromo- and chloro-substituted indole.", 760, 452,
		[ferrum.panel(svg, 12, 12, 736, 428)], directory=LECT24)


def lecture_figures() -> None:
	"""Generate the Lecture 05C molecular illustrations."""
	archived_base_families()
	for suffix in ("-ferrum", "-rdkit", "-rdkit-repaired", ""):
		grid("five-bases" + suffix, "Five nitrogenous bases",
			"The purines adenine and guanine have two fused rings. The pyrimidines "
			"cytosine, thymine and uracil have one ring.", (PURINES, PYRIMIDINES),
			caption="DNA uses thymine (T). RNA uses uracil (U)." if not suffix else "")
	grid("purines-ferrum", "Two purines",
		"Adenine and guanine each have two fused rings.", (PURINES,))
	grid("pyrimidines-ferrum", "Three pyrimidines",
		"Cytosine, thymine and uracil each have one ring.", (PYRIMIDINES,))
	description = ("Magenta marks the N6 and N2 methyl groups of adenine and guanine, "
		"and the C5 methyl and hydroxymethyl groups of cytosine.")
	modified_base_comparison("Four modified bases", description)
	grid("modified-bases", "Four modified bases", description, MODIFICATIONS, cell=350)
	nucleotide_components()
	matched_nucleosides()
	bridge_detail()
	rna_traces()
	atp_reference()


def transcription_inhibitors(directory: pathlib.Path) -> None:
	"""Draw the two 19C inhibitors at a legible weight with a clear perimeter."""
	compounds = (
		("alpha-amanitin", "Alpha-amanitin", 9543442),
		("rifampicin", "Rifampicin", 135398735),
	)
	for key, name, cid in compounds:
		if key == "alpha-amanitin":
			# The deposited 2D geometry opens the aromatic side chain inside the peptide ring.
			doc = etree.parse(pathlib.Path(__file__).with_name("alpha-amanitin-pubchem-2d.cdml")).getroot()
			standard = {"font_size": "15", "line_width": "1.8"}
		else:
			doc = etree.fromstring(ferrum.molecule_cdml(key, direction=(0, 58)).encode())
			standard = {"font_size": "22", "line_width": "2.8"}
		doc.insert(0, etree.Element(ferrum.CDML + "standard", **standard))
		for atom in doc.iter(ferrum.CDML + "atom"):
			if color := {"N": "#244f79", "O": "#842c33"}.get(atom.get("name")):
				etree.SubElement(atom, ferrum.CDML + "font", color=color)
		root = etree.fromstring(ferrum.render(etree.tostring(doc, encoding="unicode"), skeletal=True).encode())
		x, y, width, height = map(float, root.attrib["viewBox"].split())
		margin = 6
		root.set("viewBox", f"{x-margin} {y-margin} {width+2*margin} {height+2*margin}")
		root.set("width", str(width+2*margin))
		root.set("height", str(height+2*margin))
		root.set("role", "img")
		root.set("aria-labelledby", "compound-title compound-description")
		root.insert(0, etree.Element(SVG + "title", id="compound-title"))
		root[0].text = f"{name} chemical structure"
		root.insert(1, etree.Element(SVG + "desc", id="compound-description"))
		root[1].text = f"Ferrum skeletal drawing from PubChem CID {cid} isomeric SMILES."
		root.insert(2, etree.Element(SVG + "metadata"))
		root[2].text = f"PubChem CID {cid}. IsoSMILES in the BIOL 301 nucleic acid catalog. Ferrum 26.12.0."
		if key == "alpha-amanitin":
			root[2].text += " Skeletal projection uses the deposited PubChem 2D coordinates."
		(directory / f"{key}.drawn.svg").write_bytes(etree.tostring(root))


def main() -> None:
	"""Generate the Lecture 05C, 19C, and 24B structures."""
	lecture_figures()
	x_gal()
	transcription_inhibitors(BIOL301 / "LECT19/djot/assets/lect19c-rna_transcription")



if __name__ == "__main__":
	main()
