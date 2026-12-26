"""Build editable CDML and cropped Ferrum SVGs for BIOL 301 figure recipes."""

import functools
import os
import pathlib
import subprocess
import sys

import lxml.etree as etree
import numpy
import yaml
from fontTools.pens.boundsPen import ControlBoundsPen
from fontTools.svgLib.path import parse_path
from rdkit import Chem


DIRECTORY = pathlib.Path(__file__).resolve().parent
FERRUM = pathlib.Path(os.environ.get("FERRUM_ROOT", pathlib.Path.home() / "nsh/RUST/ferrum-chemical-forge"))
sys.path.insert(0, str(FERRUM / "build/runtime/python"))
try:
	import ferrum_chem as ferrum
except ImportError as error:
	raise ImportError(
		f"Install the Ferrum 26.12 native build for this Python or set FERRUM_ROOT. Checked {FERRUM}."
	) from error
finally:
	sys.path.pop(0)
CDML = "{urn:ferrum:cdml}"


@functools.cache
def _catalog() -> dict[str, dict[str, str]]:
	entries = {}
	for path in sorted(DIRECTORY.parent.glob("LECT*/chemistry/*.yaml")):
		batch = yaml.safe_load(path.read_text())
		duplicates = entries.keys() & batch.keys()
		if duplicates:
			raise ValueError(f"Duplicate molecule keys in {path}: {sorted(duplicates)}")
		entries.update(batch)
	return entries


def _restore_aromatic_stereo(molecule: etree._Element, native: ferrum.SmilesMoleculeV1) -> None:
	"""Carry Ferrum's pre-kekulization stereo records across its aromatic writer."""
	atoms = molecule.findall(f"{CDML}atom")
	bonds = molecule.findall(f"{CDML}bond")
	centers = [(i, a) for i, a in enumerate(native.atoms)
		if a.chirality != ferrum.SmilesAtomChiralityV1.unspecified]
	if len(centers) == len(molecule.findall(f"{CDML}stereoSemantics/{CDML}tetrahedral")):
		return
	if molecule.find(f"{CDML}stereoSemantics") is not None or any(
		b.stereo != ferrum.SmilesBondStereoV1.none for b in native.bonds):
		raise ValueError("Partial or mixed native stereochemistry needs independent qualification")
	# Only transfer between the same indexed atoms, edges and XY depiction.
	# Ferrum places its y-up chemistry coordinates into y-down CDML.
	src = numpy.array([(p.x, -p.y) for p in native.coordinates])
	dst = numpy.array([(float(p.get("x")), float(p.get("y"))) for p in molecule.iter(f"{CDML}point")])
	src = src - src.mean(axis=0)
	dst = dst - dst.mean(axis=0)
	scale = numpy.sum(src * dst) / numpy.sum(src * src)
	if scale <= 0 or not numpy.allclose(src * scale, dst, rtol=0, atol=1e-7):
		raise ValueError("Native stereo and document coordinates differ")
	semantics = etree.SubElement(molecule, CDML + "stereoSemantics")
	depictions = etree.SubElement(molecule, CDML + "stereoDepictions")
	neighbors = [[] for atom in atoms]
	for i, (bond, original) in enumerate(zip(bonds, native.bonds, strict=True)):
		a, b = original.start, original.end
		start, end = atoms[a].attrib["id"], atoms[b].attrib["id"]
		if {start, end} != {bond.get("start"), bond.get("end")}:
			raise ValueError("Native stereo and document bond endpoints differ")
		neighbors[a].append(b)
		neighbors[b].append(a)
		if original.direction == ferrum.SmilesBondDirectionV1.begin_wedge:
			style = "w1"
		elif original.direction == ferrum.SmilesBondDirectionV1.begin_dash:
			style = "h1"
		else:
			continue
		bond.attrib.update({"start": start, "end": end, "type": style})
		etree.SubElement(depictions, CDML + "tetrahedralDirectedBond", bondIndex=str(i),
			start=str(a), end=str(b), presentation=style)
	for i, atom in centers:
		ligands = [str(j) for j in sorted(neighbors[i])]
		if atom.explicit_hydrogens == 1:
			ligands.append("H")
		if len(ligands) != 4:
			raise ValueError("Native tetrahedral center requires four ligands")
		parity = "clockwise" if atom.chirality == ferrum.SmilesAtomChiralityV1.tetrahedral_cw else "counterClockwise"
		etree.SubElement(semantics, CDML + "tetrahedral", center=str(i), ligands=",".join(ligands), parity=parity)


@functools.cache
def molecule_cdml(key: str, *, expanded: bool = False, skeletal: bool = False) -> str:
	"""Return native editable CDML with the catalog's stereo and protonation."""
	smiles = _catalog()[key]["smiles"]
	# Ferrum coalesces ordinary [H] into its neighbor before layout. Protium
	# keeps an explicitly requested bond during placement; restore its label below.
	layout_smiles = smiles.replace("[H]", "[1H]")
	if "[1H]" in smiles and "[H]" in smiles:
		raise ValueError(f"{key}: mixed protium and unlabeled hydrogen requires separate isotope tracking")
	graph = Chem.MolFromSmiles(layout_smiles)
	session = ferrum.DocumentSession.load('<cdml xmlns="urn:ferrum:cdml"/>')
	placement = ferrum.validate_insertion_placement_v1(40, 200, 150)
	prepared = ferrum.prepare_smiles_molecule_v1(layout_smiles, placement)
	operation = ferrum.DocumentOperationV1.insert_molecule_v1(prepared)
	result = session.apply_document_operation_v1(0, operation)
	root = etree.fromstring(result.observation.snapshot.cdml.encode())
	if "@" in layout_smiles and any(atom.GetIsAromatic() for atom in graph.GetAtoms()):
		_restore_aromatic_stereo(root.find(CDML + "molecule"), ferrum.parse_smiles(layout_smiles))
	# Native hashed wedge strokes rely on the document font size. Preserve
	# the ordinary presentation for tetrahedral compounds.
	skeletal = skeletal and not expanded and not any(
		bond.get("type") in ("h1", "w1") for bond in root.iter(CDML + "bond"))
	if skeletal:
		root.insert(0, etree.Element(CDML + "standard", font_size="0.001"))
	atoms = root.findall(f".//{CDML}atom")
	for atom, reference in zip(atoms, graph.GetAtoms(), strict=True):
		element = atom.get("name")
		if element != reference.GetSymbol():
			raise ValueError(f"{key}: native placement changed atom order")
		atom.set("show", "yes")
		atom.set("hydrogens", "on" if element != "C" or expanded else "off")
		if skeletal:
			marked = reference.GetFormalCharge() or reference.GetIsotope()
			explicit_h = any(neighbor.GetSymbol() == "H" for neighbor in reference.GetNeighbors())
			unmarked_carbon = element == "C" and reference.GetDegree() and not marked and not explicit_h
			etree.SubElement(atom, CDML + "font", size="0.001" if unmarked_carbon else "12")
		count = reference.GetTotalNumHs()
		if count:
			atom.set("explicit_hydrogens", str(count))
		if element == "H" and atom.get("isotope") == "1" and "[H]" in smiles:
			del atom.attrib["isotope"]
	return etree.tostring(root, encoding="unicode")


def _bounds(svg: etree._Element) -> tuple[float, float, float, float]:
	"""Measure the translated native glyph outlines and strokes in document units."""
	boxes = []
	for node in svg.xpath('//*[local-name()="path" or local-name()="line"]'):
		if etree.QName(node).localname == "path":
			pen = ControlBoundsPen(None)
			parse_path(node.attrib["d"], pen)
			x0, y0, x1, y1 = pen.bounds
		else:
			x0, x1 = sorted(float(node.attrib[name]) for name in ("x1", "x2"))
			y0, y1 = sorted(float(node.attrib[name]) for name in ("y1", "y2"))
		for ancestor in (node, *node.iterancestors()):
			transform = ancestor.get("transform")
			if transform:
				if not transform.startswith("translate("):
					raise ValueError(f"Unsupported Ferrum transform {transform}")
				dx, dy = map(float, transform[10:-1].replace(",", " ").split())
				x0, x1 = x0 + dx, x1 + dx
				y0, y1 = y0 + dy, y1 + dy
		boxes.append((x0, y0, x1, y1))
	left, top, right, bottom = zip(*boxes, strict=True)
	# Small clearance around ink includes the native stroke and wedge endpoints.
	return min(left) - 2, min(top) - 2, max(right) - min(left) + 4, max(bottom) - min(top) + 4


@functools.cache
def molecule(key: str, *, expanded: bool = False, skeletal: bool = False) -> str:
	"""Validate the CDML and return a tightly bounded standalone SVG."""
	cdml = molecule_cdml(key, expanded=expanded, skeletal=skeletal)
	cli = str(FERRUM / "build/bin/ferrum")
	subprocess.run([cli, "validate", "-"], input=cdml, text=True, check=True, stdout=subprocess.PIPE)
	render = subprocess.run([cli, "render", "-", "--to", "svg", "-o", "-"], input=cdml,
		text=True, check=True, stdout=subprocess.PIPE)
	svg = etree.fromstring(render.stdout.encode())
	left, top, width, height = _bounds(svg)
	svg.set("viewBox", f"{left} {top} {width} {height}")
	svg.set("width", str(width))
	svg.set("height", str(height))
	return etree.tostring(svg, encoding="unicode")


def panel(svg: str, x: float, y: float, width: float, height: float) -> str:
	"""Fit a molecule SVG to a centered rectangle using a single uniform scale."""
	root = etree.fromstring(svg.encode())
	left, top, w, h = map(float, root.attrib["viewBox"].split())
	scale = min(width / w, height / h)
	dx = x + (width - w * scale) / 2 - left * scale
	dy = y + (height - h * scale) / 2 - top * scale
	children = "".join(etree.tostring(child, encoding="unicode") for child in root)
	return f'<g transform="translate({dx} {dy}) scale({scale})">{children}</g>'
