"""Include editable movie-slide-maker pages with their native ODF styles."""

import copy
import pathlib
import re
import urllib.parse
import zipfile

import lxml.etree

import slide_lib.djot_sources
import slide_lib.native_model
import slide_lib.odf_package
import slide_lib.presentation_theme


OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
DRAW = "{urn:oasis:names:tc:opendocument:xmlns:drawing:1.0}"
STYLE = "{urn:oasis:names:tc:opendocument:xmlns:style:1.0}"
PRESENTATION = "{urn:oasis:names:tc:opendocument:xmlns:presentation:1.0}"
TEXT = "{urn:oasis:names:tc:opendocument:xmlns:text:1.0}"
SVG = "{urn:oasis:names:tc:opendocument:xmlns:svg-compatible:1.0}"
HREF = "{http://www.w3.org/1999/xlink}href"
PAGE_PATH = f"{OFFICE}body/{OFFICE}presentation"
DEFINITION_NAMES = (STYLE + "name", DRAW + "name")


#============================================
def source_reference(source: slide_lib.native_model.Slide) -> tuple[pathlib.Path, int]:
	"""Read one source-relative ODP link addressed by visible page number."""
	error_prefix = f"{source.location.path}:{source.location.line}: "
	if (len(source.blocks) != 1 or source.cells or source.citation or source.notes or
			source.hidden or source.replaceme):
		raise ValueError(error_prefix + "movie-odp requires one ODP page link and no slide metadata")
	block = source.blocks[0]
	if (not isinstance(block, slide_lib.native_model.Paragraph) or block.reveal is not None
			or block.attributes or len(block.inlines) != 1
			or not isinstance(block.inlines[0], slide_lib.native_model.Link)):
		raise ValueError(error_prefix + "movie-odp requires a link like [Movie](movie.odp#1)")
	match = re.fullmatch(r"([^\\:?#]+\.odp)#([1-9][0-9]{0,3})", block.inlines[0].url)
	if match is None:
		raise ValueError(error_prefix + "movie-odp requires a relative .odp path and page number")
	name, page_number = match.groups()
	physical_path = source.location.path.resolve()
	repo_root = slide_lib.djot_sources.repository_root(physical_path)
	boundary = repo_root if physical_path.is_relative_to(repo_root) else physical_path.parent
	path = (physical_path.parent / name).resolve()
	if (pathlib.PurePosixPath(name).is_absolute() or ".." in pathlib.PurePosixPath(name).parts
			or not path.is_relative_to(boundary) or not path.is_file()):
		raise ValueError(error_prefix + f"movie ODP must be a local file inside the source tree: {name}")
	return path, int(page_number)


#============================================
def _visible_pages(content: lxml.etree._Element) -> list[lxml.etree._Element]:
	"""Address only visible movie-maker pages, skipping its template slide."""
	visibility = PRESENTATION + "visibility"
	hidden_styles = {properties.getparent().get(STYLE + "name")
		for properties in content.findall(
			f"{OFFICE}automatic-styles/{STYLE}style/{STYLE}drawing-page-properties")
		if properties.get(visibility) == "hidden"}
	return [page for page in content.findall(f"{PAGE_PATH}/{DRAW}page")
		if page.get(visibility) != "hidden" and page.get(DRAW + "style-name") not in hidden_styles]


#============================================
def _rewrite(element: lxml.etree._Element, renamed: dict[str, str],
		pictures: dict[str, str]) -> None:
	"""Bind ODF style and image references to their destination package names."""
	for child in element.iter():
		if not isinstance(child.tag, str):
			continue
		if lxml.etree.QName(child).localname in {
				"event-listener", "event-listeners", "script", "plugin", "applet",
				"floating-frame", "object", "object-ole", "image-map", "binary-data"}:
			raise ValueError(f"unsupported movie ODP element: {child.tag}")
		for attribute, value in child.attrib.items():
			key = lxml.etree.QName(attribute).localname
			if (key.endswith("-name") or key.startswith("font-name-")) and value in renamed:
				child.set(attribute, renamed[value])
			if attribute == HREF:
				if value in pictures:
					child.set(attribute, pictures[value])
				elif child.tag not in {DRAW + "a", TEXT + "a"} or urllib.parse.urlsplit(
						value).scheme not in {"https", "http"}:
					raise ValueError(f"unsupported movie ODP link: {value}")


#============================================
def _import_donor(path: pathlib.Path, prefix: str, content: lxml.etree._Element,
		styles: lxml.etree._Element, payloads: dict[str, bytes]) -> list[lxml.etree._Element]:
	"""Append named definitions once and return the donor's editable pages."""
	package = slide_lib.odf_package.admit_package(path, ".odp", slide_lib.odf_package.ODP_MIMETYPE,
		slide_lib.odf_package.REQUIRED_ODP_MEMBERS)
	definitions = []
	for donor, recipient, sections in (
			(package.content_root, content, ("font-face-decls", "automatic-styles")),
			(package.styles_root, styles,
				("font-face-decls", "styles", "automatic-styles", "master-styles"))):
		for name in sections:
			section = donor.find(OFFICE + name)
			if section is None:
				continue
			destination = recipient.find(OFFICE + name)
			if destination is None:
				destination = lxml.etree.Element(OFFICE + name)
				recipient.insert(0, destination)
			for definition in section:
				for attribute in DEFINITION_NAMES:
					if attribute in definition.attrib:
						definitions.append((destination, definition, attribute))
						break
	renamed = {definition.get(attribute): prefix + definition.get(attribute)
		for _destination, definition, attribute in definitions}
	pictures = {}
	with zipfile.ZipFile(path) as archive:
		for member in package.manifest_targets:
			if member.startswith("Pictures/") and pathlib.PurePosixPath(member).suffix.lower() in {
					".png", ".jpg", ".jpeg"}:
				target = "Pictures/" + prefix + pathlib.PurePosixPath(member).name
				pictures[member] = target
				payloads[target] = archive.read(member)
	for destination, definition, attribute in definitions:
		element = copy.deepcopy(definition)
		element.set(attribute, renamed[element.get(attribute)])
		display_name = STYLE + "display-name"
		if display_name in element.attrib:
			element.set(display_name, prefix + element.get(display_name))
		_rewrite(element, renamed, pictures)
		destination.append(element)
	pages = _visible_pages(package.content_root)
	for page in pages:
		_rewrite(page, renamed, pictures)
	return pages


#============================================
def _apply_course_bands(styles: lxml.etree._Element, masters: set[str],
		theme: slide_lib.presentation_theme.PresentationTheme) -> None:
	"""Replace the imported strip with the course band at the same size and position."""
	course_band = slide_lib.presentation_theme.course_band_shape(styles, theme)
	for name in masters:
		master = slide_lib.presentation_theme.named_element(styles, ".//style:master-page",
			STYLE + "name", name)
		for shape in master.findall(DRAW + "custom-shape"):
			origin = (shape.get(SVG + "x", "0cm"), shape.get(SVG + "y", "0cm"))
			if any(not coordinate.endswith("cm") or abs(float(coordinate[:-2])) > 0.1
					for coordinate in origin):
				continue
			width = slide_lib.presentation_theme.length_value(shape.attrib[SVG + "width"], "cm")
			if width < theme.slide_width_cm - 0.1:
				continue
			band = copy.deepcopy(course_band)
			for attribute in ("width", "height", "x", "y"):
				key = SVG + attribute
				band.set(key, shape.get(key, "0cm"))
			master.replace(shape, band)
			break


#============================================
def include_pages(payloads: dict[str, bytes],
		references: dict[int, tuple[pathlib.Path, int]],
		theme: slide_lib.presentation_theme.PresentationTheme) -> None:
	"""Replace the compiler's empty movie pages before manifest publication."""
	content = slide_lib.odf_package.parse_xml(payloads["content.xml"], "content.xml")
	styles = slide_lib.odf_package.parse_xml(payloads["styles.xml"], "styles.xml")
	presentation = content.find(PAGE_PATH)
	pages = presentation.findall(DRAW + "page")
	donors: dict[pathlib.Path, list[lxml.etree._Element]] = {}
	masters: set[str] = set()
	for index, (path, page_number) in references.items():
		if path not in donors:
			donors[path] = _import_donor(path, f"DjotMovie{len(donors) + 1}_", content, styles, payloads)
		if page_number > len(donors[path]):
			raise ValueError(f"{path.name} has no visible movie page {page_number}")
		page = copy.deepcopy(donors[path][page_number - 1])
		page.set(DRAW + "name", pages[index].get(DRAW + "name"))
		presentation.replace(pages[index], page)
		masters.add(page.attrib[DRAW + "master-page-name"])
	_apply_course_bands(styles, masters, theme)
	payloads["content.xml"] = lxml.etree.tostring(content, encoding="UTF-8", xml_declaration=True)
	payloads["styles.xml"] = lxml.etree.tostring(styles, encoding="UTF-8", xml_declaration=True)
