"""Intrinsic sizing for self-contained SVG component images."""

import io
import math
import pathlib
import re
import subprocess

import PIL.Image
import fontTools.pens.basePen
import fontTools.svgLib.path

import slide_lib.odf_package


LARGE_SVG_CUTOFF_BYTES = 128 * 1024
GRADIENT_SVG_CUTOFF_BYTES = 12 * 1024
SVG_WEBP_LONG_EDGE_PX = 1600
SVG_WEBP_QUALITY = 90


def should_rasterize(blob: bytes) -> bool:
	"""Select large SVGs and gradient SVGs that expand in PDF export."""
	if len(blob) >= LARGE_SVG_CUTOFF_BYTES:
		return True
	if len(blob) < GRADIENT_SVG_CUTOFF_BYTES:
		return False
	# Ignore commented examples so they do not trigger the smaller gradient cutoff.
	active_markup = re.sub(rb"<!--.*?-->", b"", blob, flags=re.DOTALL)
	return re.search(rb"<(?:[A-Za-z_][\w.-]*:)?(?:linearGradient|radialGradient)\b",
		active_markup) is not None


def dimensions(path: pathlib.Path, *, image_free: bool = False) -> tuple[float, float]:
	"""Read an SVG viewport without rasterizing or resolving external resources."""
	return dimensions_blob(path.read_bytes(), str(path), image_free=image_free)


def dimensions_blob(blob: bytes, source: str, *, image_free: bool = False) -> tuple[float, float]:
	"""Validate self-contained SVG bytes, optionally requiring image-free artwork."""
	path = source
	root = slide_lib.odf_package.parse_xml(blob, source)
	slide_lib.odf_package.validate_xml_tree(root, source)
	if root.tag != "{http://www.w3.org/2000/svg}svg":
		raise ValueError(f"{path}: expected an SVG root")
	drawn = source.endswith(".drawn.svg")
	image_free = image_free or drawn
	href_prefixes = ("#",)
	if not image_free:
		href_prefixes += ("data:image/png;base64,", "data:image/jpeg;base64,", "data:image/webp;base64,")
	for element in root.iter():
		if image_free and element.tag in {
				"{http://www.w3.org/2000/svg}image", "{http://www.w3.org/2000/svg}feImage"}:
			raise ValueError(f"{path}: vector artwork cannot contain image elements. "
				"Use a standalone raster asset.")
		if element.tag in {"{http://www.w3.org/2000/svg}script",
				"{http://www.w3.org/2000/svg}foreignObject"}:
			raise ValueError(f"{path}: SVG components must be static")
		for name, value in element.attrib.items():
			if name.rsplit("}", 1)[-1].lower().startswith("on"):
				raise ValueError(f"{path}: SVG components must be static")
			if name.rsplit("}", 1)[-1] == "href" and not value.startswith(href_prefixes):
				if image_free:
					raise ValueError(f"{path}: SVG references must be local fragments")
				raise ValueError(f"{path}: SVG resources must be embedded")
			_check_css_resources(value, path)
		if element.tag == "{http://www.w3.org/2000/svg}style":
			_check_css_resources(element.text or "", path)
		if drawn and element.tag == "{http://www.w3.org/2000/svg}path":
			try:
				fontTools.svgLib.path.parse_path(element.get("d", ""),
					fontTools.pens.basePen.NullPen())
			except (ValueError, IndexError, ArithmeticError):
				raise ValueError(f"{path}:{element.sourceline}: invalid SVG path data. "
					"Check that each path command has all required coordinates.") from None
	width, height = root.get("width"), root.get("height")
	if width is not None and height is not None:
		result = (_length(width, path), _length(height, path))
	else:
		viewbox = root.get("viewBox", "").replace(",", " ").split()
		if len(viewbox) != 4:
			raise ValueError(f"{path}: SVG requires dimensions or a four-number viewBox")
		values = tuple(float(value) for value in viewbox)
		if not all(math.isfinite(value) for value in values):
			raise ValueError(f"{path}: SVG viewBox must be finite")
		result = values[2:]
	if any(not math.isfinite(value) or value <= 0 for value in result):
		raise ValueError(f"{path}: SVG dimensions must be finite and positive")
	return result


def rasterize_webp(blob: bytes, source: str) -> bytes:
	"""Validate and render an admitted SVG to a bounded transparent WebP."""
	dimensions_blob(blob, source)
	command = ["rsvg-convert", "--width", str(SVG_WEBP_LONG_EDGE_PX),
		"--height", str(SVG_WEBP_LONG_EDGE_PX), "--keep-aspect-ratio", "-"]
	try:
		result = subprocess.run(command, input=blob, capture_output=True, check=False)
	except OSError as error:
		raise ValueError(f"cannot render SVG {source}: rsvg-convert could not start: {error}") \
			from error
	if result.returncode != 0:
		detail = result.stderr.decode("utf-8", errors="replace").strip()
		if not detail:
			detail = f"exit status {result.returncode}"
		raise ValueError(f"cannot render SVG {source}: rsvg-convert failed: {detail}")
	try:
		with PIL.Image.open(io.BytesIO(result.stdout)) as image:
			webp = io.BytesIO()
			image.convert("RGBA").save(webp, format="WEBP", quality=SVG_WEBP_QUALITY)
	except (OSError, ValueError) as error:
		raise ValueError(f"cannot encode SVG render as WebP for {source}: {error}") from error
	return webp.getvalue()


def _check_css_resources(value: str, path: str) -> None:
	"""Allow same-document paint references while keeping styles self-contained."""
	if "@import" in value.lower():
		raise ValueError(f"{path}: SVG styles must be self-contained")
	for match in re.finditer(r"url\(\s*['\"]?([^)'\"]+)", value, re.IGNORECASE):
		if not match.group(1).strip().startswith("#"):
			raise ValueError(f"{path}: SVG style resources must be local fragments")


def _length(value: str, path: str) -> float:
	"""Convert an explicit absolute SVG viewport length into CSS pixels."""
	match = re.fullmatch(r"\s*([+\-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+\-]?\d+)?)\s*(px|pt|pc|mm|cm|in)?\s*", value)
	if match is None:
		raise ValueError(f"{path}: SVG viewport lengths must use absolute units")
	factors = {None: 1, "px": 1, "pt": 96 / 72, "pc": 16, "mm": 96 / 25.4,
		"cm": 96 / 2.54, "in": 96}
	result = float(match.group(1)) * factors[match.group(2)]
	return result
