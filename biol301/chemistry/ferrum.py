"""Build editable CDML and cropped Ferrum SVGs for BIOL 301 figure recipes."""

import functools
import math
import os
import pathlib
import subprocess
import sys

import lxml.etree as etree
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


@functools.cache
def molecule_cdml(key: str, *, expanded: bool = False, direction: tuple[int, int] | None = None) -> str:
	"""Return native editable CDML with the catalog's stereo and protonation."""
	return smiles_cdml(_catalog()[key]["smiles"], expanded=expanded, direction=direction)


def smiles_cdml(smiles: str, *, expanded: bool = False, direction: tuple[int, int] | None = None) -> str:
	"""Place a verified structure from any course with Ferrum's native layout."""
	# Ferrum coalesces ordinary [H] into its neighbor before layout. Protium
	# keeps an explicitly requested bond during placement; restore its label below.
	layout_smiles = smiles.replace("[H]", "[1H]")
	if "[1H]" in smiles and "[H]" in smiles:
		raise ValueError(f"{smiles}: mixed protium and unlabeled hydrogen requires separate isotope tracking")
	graph = Chem.MolFromSmiles(layout_smiles)
	session = ferrum.DocumentSession.load('<cdml xmlns="urn:ferrum:cdml"/>')
	placement = ferrum.validate_insertion_placement_v1(40, 200, 150)
	prepared = ferrum.prepare_smiles_molecule_v1(layout_smiles, placement)
	operation = ferrum.DocumentOperationV1.insert_molecule_v1(prepared)
	result = session.apply_document_operation_v1(0, operation)
	observation = result.observation
	if direction:
		# Rotate the whole graph before rendering. Keep Ferrum's bond angles,
		# stereochemistry and relative lengths while aligning the two endpoints.
		mol, = observation.projection.molecules
		start, end = (mol.atoms[i].position for i in direction)
		angle = math.atan2(end.y - start.y, end.x - start.x)
		c, s = math.cos(angle), math.sin(angle)
		offsets = [(a.position.x - start.x, a.position.y - start.y) for a in mol.atoms]
		points = tuple((start.x + c*x + s*y, start.y - s*x + c*y) for x, y in offsets)
		update = ferrum.prepare_mapped_coordinates_v1(observation, mol.document_object_id, points)
		observation = session.apply_molecule_coordinates_v1(observation.snapshot.revision, update).observation
	root = etree.fromstring(observation.snapshot.cdml.encode())
	atoms = root.findall(f".//{CDML}atom")
	for atom, reference in zip(atoms, graph.GetAtoms(), strict=True):
		element = atom.get("name")
		if element != reference.GetSymbol():
			raise ValueError(f"{smiles}: native placement changed atom order")
		atom.set("show", "yes")
		show_h = element != "C" or expanded
		atom.set("hydrogens", "on" if show_h else "off")
		count = reference.GetTotalNumHs()
		if count:
			atom.set("explicit_hydrogens", str(count))
		if element == "H" and atom.get("isotope") == "1" and "[H]" in smiles:
			del atom.attrib["isotope"]
	return etree.tostring(root, encoding="unicode")


def _bounds(svg: etree._Element) -> tuple[float, float, float, float]:
	"""Measure the translated native glyph outlines and strokes in document units."""
	boxes = []
	for node in svg.xpath('//*[local-name()="path" or local-name()="line" or local-name()="ellipse"]'):
		if etree.QName(node).localname == "path":
			pen = ControlBoundsPen(None)
			parse_path(node.attrib["d"], pen)
			x0, y0, x1, y1 = pen.bounds
		elif etree.QName(node).localname == "ellipse":
			x, y, rx, ry = (float(node.get(k)) for k in ("cx", "cy", "rx", "ry"))
			x0, x1, y0, y1 = x - rx, x + rx, y - ry, y + ry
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


CLI = str(FERRUM / "build/bin/ferrum")


def molecule(
	key: str, *, expanded: bool = False, skeletal: bool = False,
	direction: tuple[int, int] | None = None, standard: dict[str, str] | None = None,
	atoms: tuple[tuple[int, str], ...] = (), bonds: tuple[tuple[int, int, str], ...] = (),
) -> str:
	"""Select emphasis by source atom index and let Ferrum draw the complete molecule."""
	cdml = molecule_cdml(key, expanded=expanded, direction=direction)
	if standard:
		root = etree.fromstring(cdml.encode())
		root.insert(0, etree.Element(CDML + "standard", **standard))
		cdml = etree.tostring(root, encoding="unicode")
	return render(cdml, skeletal=skeletal, atoms=atoms, bonds=bonds)


@functools.cache
def render(
	cdml: str, *, skeletal: bool = False,
	atoms: tuple[tuple[int, str], ...] = (), bonds: tuple[tuple[int, int, str], ...] = (),
) -> str:
	"""Resolve atom and bond IDs in the actual document, including projected sugars."""
	root = etree.fromstring(cdml.encode())
	ids = [a.attrib["id"] for a in root.iter(CDML + "atom")]
	edges = {frozenset((b.get("start"), b.get("end"))): b.attrib["id"] for b in root.iter(CDML + "bond")}
	args = ["--skeletal"] if skeletal else []
	for i, color in atoms:
		args.extend(["--highlight-atom", f"{ids[i]}={color.removeprefix('#')}"])
	for i, j, color in bonds:
		edge = edges[frozenset((ids[i], ids[j]))]
		args.extend(["--highlight-bond", f"{edge}={color.removeprefix('#')}"])
	subprocess.run([CLI, "validate", "-"], input=cdml, text=True, check=True, stdout=subprocess.PIPE)
	result = subprocess.run([CLI, "render", "-", *args, "--to", "svg", "-o", "-"],
		input=cdml, text=True, check=True, stdout=subprocess.PIPE)
	svg = etree.fromstring(result.stdout.encode())
	return cropped(svg)


def cropped(svg: etree._Element) -> str:
	"""Crop native ink with padding for strokes and labels."""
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
