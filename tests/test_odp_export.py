"""Fast XML and ZIP contract tests for the native ODP package skeleton."""

# Standard Library
import colorsys
import dataclasses
import io
import pathlib
import zipfile

import fontTools.ttLib
import lxml.etree
import pytest

import slide_lib.djot_parser
import slide_lib.layout_engine
import slide_lib.layout_content as content
import slide_lib.layout_model as model
import slide_lib.layout_primitives as primitives
import slide_lib.native_model
import slide_lib.odp_animation
import slide_lib.odf_package as package
import slide_lib.odp_export as exporter
import slide_lib.odp_text
import slide_lib.presentation_theme
import slide_lib.table_formatting


#============================================
def source() -> slide_lib.native_model.SourceLocation:
	return slide_lib.native_model.SourceLocation(pathlib.Path("inline.djot"), 1)


#============================================
def frame_text() -> primitives.FrameTextProperties:
	return primitives.FrameTextProperties(primitives.Insets(0.0, 0.0, 0.0, 0.0),
		primitives.VerticalAlignment.TOP, primitives.TextWrap.WRAP,
		primitives.OverflowPolicy.SHRINK)


#============================================
def relative_luminance(hex_color: str) -> float:
	"""Measure sRGB surfaces with the WCAG relative-luminance formula."""
	channels = [int(hex_color.lstrip("#")[index:index + 2], 16) / 255 for index in (0, 2, 4)]
	linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4
		for value in channels]
	result = sum(value * weight for value, weight in zip(linear, (0.2126, 0.7152, 0.0722)))
	return result


#============================================
def deck() -> model.LayoutDeck:
	rectangle = primitives.LogicalRectangle(0.0, 0.0, 500.0, 300.0)
	slot = model.LayoutSlot("body", primitives.PlaceholderKind.OUTLINE,
		primitives.PresentationRole.OUTLINE, rectangle, 0,
		primitives.PlaceholderProperties(primitives.StyleRole.OUTLINE, frame_text()))
	topology = primitives.PlaceholderTopology("one-panel", (slot.topology_member(),))
	identity = model.LayoutIdentity("one-panel", topology)
	typography = primitives.Typography(primitives.StyleRole.OUTLINE, "Atkinson Hyperlegible Next", 28.0, 28.0, 24.0)
	paragraph = content.TextParagraph((content.TextRun("Body", content.RunStyle("Atkinson Hyperlegible Next", "ink")),),
		typography, primitives.ParagraphProperties(primitives.HorizontalAlignment.START, 0.0, 0.0,
			36.4, 0.0, 0.0, 0.0, ()))
	item = model.LayoutObject("body", primitives.PresentationRole.OUTLINE,
		primitives.StyleRole.OUTLINE, rectangle, primitives.ObjectLayer.LAYOUT, 0, 0,
		content.TextContent((paragraph,)), frame_text(), "body", "body",
		primitives.PlaceholderKind.OUTLINE, source())
	slide = model.LayoutSlide(model.SlideIdentity("slide-1", 0, source()), identity,
		(slot,), (item,), ())
	return model.LayoutDeck(model.DeckIdentity("deck", pathlib.Path("inline.djot")),
		primitives.LogicalCanvas(), (), (slide,))


#============================================
def xml(value: str) -> bytes:
	return value.encode("utf-8")


#============================================
def table_cell_properties(root: lxml.etree._Element) -> list[dict[str, str]]:
	"""Resolve each native cell's formatting through its actual style reference."""
	styles = {style.attrib[f"{{{exporter.STYLE_NS}}}name"]: style
		for style in root.findall(f".//{{{exporter.STYLE_NS}}}style")}
	return [styles[cell.attrib[f"{{{slide_lib.odp_text.TABLE_NS}}}style-name"]].find(
		f"{{{exporter.STYLE_NS}}}table-cell-properties").attrib
		for cell in root.findall(f".//{{{slide_lib.odp_text.TABLE_NS}}}table-cell")]


#============================================
def payloads() -> dict[str, bytes]:
	items = {
		"mimetype": package.ODP_MIMETYPE.encode("ascii"),
		"content.xml": xml(
			'<office:document-content xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
			'office:version="1.3"/>'),
		"styles.xml": xml(
			'<office:document-styles xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
			'office:version="1.3"/>'),
		"settings.xml": xml(
			'<office:document-settings xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
			'office:version="1.3"/>'),
		"meta.xml": xml(
			'<office:document-meta xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
			'office:version="1.3"/>'),
	}
	items[package.MANIFEST_NAME] = exporter._manifest_xml(items)
	return items


#============================================
def template(path: pathlib.Path) -> pathlib.Path:
	with zipfile.ZipFile(slide_lib.presentation_theme.DEFAULT_TEMPLATE_PATH) as source:
		items = {info.filename: source.read(info.filename) for info in source.infolist()
			if not info.is_dir()}
	root = package.parse_xml(items["styles.xml"], "styles.xml")
	styles = root.find(f"{{{exporter.OFFICE_NS}}}styles")
	lxml.etree.SubElement(styles, f"{{{exporter.OFFICE_NS}}}annotation", {
		f"{{{exporter.XLINK_NS}}}href": "Pictures/theme.png",
	})
	items["styles.xml"] = exporter._XML_DECLARATION + lxml.etree.tostring(root, encoding="utf-8")
	items["Pictures/theme.png"] = b"theme image"
	items[package.MANIFEST_NAME] = exporter._manifest_xml(items)
	with zipfile.ZipFile(path, "w") as archive:
		for name, value in items.items():
			archive.writestr(name, value, compress_type=zipfile.ZIP_STORED)
	return path


#============================================
def test_write_odp_replaces_content_and_preserves_reachable_template_resource(tmp_path: pathlib.Path) -> None:
	template_path = template(tmp_path / "theme.otp")
	theme = dataclasses.replace(slide_lib.presentation_theme.default_theme(), template_path=template_path)
	layout_deck = deck()
	layout_deck = dataclasses.replace(layout_deck, slides=(dataclasses.replace(
		layout_deck.slides[0], hidden=True),))
	destination = exporter.write_odp(layout_deck, theme, tmp_path / "deck.odp")
	package.validate_package(destination, ".odp", package.ODP_MIMETYPE, package.REQUIRED_ODP_MEMBERS)
	with zipfile.ZipFile(destination) as archive:
		members = archive.infolist()
		assert members[0].filename == "mimetype" and members[0].compress_type == zipfile.ZIP_STORED
		assert archive.read("Pictures/theme.png") == b"theme image"
		assert b'draw:name="slide-1"' in archive.read("content.xml")
		root = package.parse_xml(archive.read("content.xml"), "content.xml")
		page = root.find(f".//{exporter._qname(exporter.DRAW_NS, 'page')}")
		assert page is not None
		page_style = page.get(exporter._qname(exporter.DRAW_NS, "style-name"))
		styles = root.findall(f".//{exporter._qname(exporter.STYLE_NS, 'style')}")
		hidden_style = next(style for style in styles
			if style.get(exporter._qname(exporter.STYLE_NS, "name")) == page_style)
		properties = hidden_style.find(exporter._qname(exporter.STYLE_NS,
			"drawing-page-properties"))
		assert properties is not None and properties.get(
			exporter._qname(exporter.PRESENTATION_NS, "visibility")) == "hidden"
		package.validate_odp_members({info.filename: archive.read(info.filename) for info in members})


#============================================
def test_write_odp_embeds_and_selects_each_validated_font_face(tmp_path: pathlib.Path) -> None:
	"""Editable text styles select deterministic embedded resources for every supported face."""
	layout_deck = deck()
	item = layout_deck.slides[0].objects[0]
	styles = tuple(content.TextRun(str(index), content.RunStyle(profile.family, "ink",
		bold=profile.bold, italic=profile.italic)) for index, profile in enumerate(
		slide_lib.presentation_theme.FONT_FACE_PROFILES, start=1))
	paragraph = dataclasses.replace(item.content.paragraphs[0], inlines=styles)
	updated_item = dataclasses.replace(item, content=content.TextContent((paragraph,)))
	updated_deck = dataclasses.replace(layout_deck, slides=(dataclasses.replace(
		layout_deck.slides[0], objects=(updated_item,)),))
	output = exporter.write_odp(updated_deck, slide_lib.presentation_theme.default_theme(),
		tmp_path / "embedded.odp")
	with zipfile.ZipFile(output) as archive:
		root = package.parse_xml(archive.read("content.xml"), "content.xml")
		manifest = package.manifest_file_targets(archive.read(package.MANIFEST_NAME))
		faces = slide_lib.presentation_theme.odf_font_faces()
		assert all(face.package_member in archive.namelist() and face.package_member in manifest
			for face in faces)
		license_payloads, _license_media_types = \
			slide_lib.presentation_theme.odf_font_license_payloads()
		assert set(license_payloads) <= set(archive.namelist()) and set(license_payloads) <= manifest
		assert all(archive.read(member) == payload for member, payload in license_payloads.items())
		manifest_root = package.parse_xml(archive.read(package.MANIFEST_NAME), package.MANIFEST_NAME)
		manifest_media = {element.attrib[package.MANIFEST_FULL_PATH]: element.attrib[
			f"{{{exporter.MANIFEST_NS}}}media-type"]
			for element in manifest_root.findall(f".//{package.MANIFEST_FILE_ENTRY}")}
		assert all(manifest_media[face.package_member] == face.media_type for face in faces)
		assert all(manifest_media[member] == "text/plain" for member in license_payloads)
		declarations = {element.attrib[f"{{{exporter.STYLE_NS}}}name"]: element
			for element in root.findall(f".//{{{exporter.STYLE_NS}}}font-face")}
		assert set(declarations) == {face.odf_name for face in faces}
		for face in faces:
			assert face.embedded_family == face.profile.family
			assert archive.read(face.package_member) == \
				slide_lib.presentation_theme.font_asset_path(face.profile).read_bytes()
			uri = declarations[face.odf_name].find(
				f"{{{exporter.SVG_NS}}}font-face-src/{{{exporter.SVG_NS}}}font-face-uri")
			assert uri is not None and uri.attrib[f"{{{exporter.XLINK_NS}}}href"] == face.package_member
			assert uri.find(f"{{{exporter.SVG_NS}}}font-face-format").attrib[
				f"{{{exporter.SVG_NS}}}string"] == face.format_name
			with fontTools.ttLib.TTFont(io.BytesIO(archive.read(face.package_member))) as font:
				assert slide_lib.presentation_theme.font_name(font, 16, 1) == face.embedded_family
		font_names = {element.attrib[f"{{{exporter.STYLE_NS}}}font-name"]
			for element in root.findall(f".//{{{exporter.STYLE_NS}}}text-properties")}
		assert font_names == {face.odf_name for face in faces}
		font_families = {element.attrib[f"{{{exporter.FO_NS}}}font-family"]
			for element in root.findall(f".//{{{exporter.STYLE_NS}}}text-properties")}
		assert font_families == {face.embedded_family for face in faces}
		style_properties = {}
		for element in root.findall(f".//{{{exporter.STYLE_NS}}}style"):
			properties = element.find(f"{{{exporter.STYLE_NS}}}text-properties")
			if properties is not None:
				style_properties[element.attrib[f"{{{exporter.STYLE_NS}}}name"]] = properties.attrib
		for index, face in enumerate(faces[:4], start=1):
			span = next(element for element in root.findall(f".//{{{exporter.TEXT_NS}}}span")
				if element.text == str(index))
			properties = style_properties[span.attrib[f"{{{exporter.TEXT_NS}}}style-name"]]
			assert properties[f"{{{exporter.STYLE_NS}}}font-name"] == face.odf_name and \
				properties[f"{{{exporter.FO_NS}}}font-family"] == face.embedded_family
		for index, face in enumerate(faces[4:], start=5):
			span = next(element for element in root.findall(f".//{{{exporter.TEXT_NS}}}span")
				if element.text == str(index))
			properties = style_properties[span.attrib[f"{{{exporter.TEXT_NS}}}style-name"]]
			assert properties[f"{{{exporter.STYLE_NS}}}font-name"] == face.odf_name and \
				properties[f"{{{exporter.FO_NS}}}font-family"] == face.embedded_family


#============================================
@pytest.mark.parametrize("literal,resolved_size", [(False, None), (True, None), (True, 12.0)])
def test_linked_text_nests_destination_inside_its_styled_span(literal: bool, resolved_size: float | None) -> None:
	"""LibreOffice receives a visible linked label within its resolved text style."""
	layout_deck = deck()
	item = layout_deck.slides[0].objects[0]
	label = "https://example.test/course" if literal else "Course website"
	family = "IBM Plex Sans Condensed" if literal else "Atkinson Hyperlegible Next"
	linked_run = content.TextRun(label, content.RunStyle(family, "24578F",
		underline=True, link_url="https://example.test/course", literal_url=literal, size_pt=resolved_size))
	paragraph = dataclasses.replace(item.content.paragraphs[0], inlines=(linked_run,))
	updated_item = dataclasses.replace(item, content=content.TextContent((paragraph,)))
	updated_deck = dataclasses.replace(layout_deck, slides=(dataclasses.replace(
		layout_deck.slides[0], objects=(updated_item,)),))
	root = package.parse_xml(exporter._content_xml(updated_deck,
		slide_lib.presentation_theme.default_theme(), exporter._layout_names(updated_deck), {}),
		"content.xml")
	span = root.find(f".//{{{exporter.TEXT_NS}}}span")
	link = span.find(f"{{{exporter.TEXT_NS}}}a")
	assert link is not None and link.text == label
	assert link.attrib[f"{{{exporter.XLINK_NS}}}href"] == "https://example.test/course" and \
		span.attrib[f"{{{exporter.TEXT_NS}}}style-name"].startswith("DjotText")
	name = span.attrib[f"{{{exporter.TEXT_NS}}}style-name"]
	style = next(element for element in root.findall(f".//{{{exporter.STYLE_NS}}}style")
		if element.attrib[f"{{{exporter.STYLE_NS}}}name"] == name)
	properties = style.find(f"{{{exporter.STYLE_NS}}}text-properties")
	expected_size = resolved_size if resolved_size is not None else slide_lib.presentation_theme.inline_size_pt(
		paragraph.typography.selected_size_pt, literal)
	assert float(properties.attrib[f"{{{exporter.FO_NS}}}font-size"].removesuffix("pt")) == pytest.approx(expected_size)
	assert properties.attrib[f"{{{exporter.FO_NS}}}font-family"] == family


#============================================
def test_picture_frames_use_the_compiler_resolved_display_rectangle() -> None:
	"""Contained pictures retain their aspect-correct displayed bounds in ODP."""
	layout_deck = deck()
	theme = slide_lib.presentation_theme.default_theme()
	text_item = layout_deck.slides[0].objects[0]
	displayed = primitives.LogicalRectangle(50.0, 60.0, 300.0, 100.0)
	picture = content.PictureContent("picture.png", content.PicturePlacement(
		text_item.rectangle, displayed, primitives.PictureFit.CONTAIN,
		primitives.CropInsets(0.0, 0.0, 0.0, 0.0)),
		primitives.ObjectAccessibility("Picture", "A wide illustration"))
	picture_item = dataclasses.replace(text_item, content=picture, frame_text=None,
		presentation_member_id=None, placeholder_kind=primitives.PlaceholderKind.NONE)
	picture_slide = dataclasses.replace(layout_deck.slides[0], objects=(picture_item,))
	picture_deck = dataclasses.replace(layout_deck, slides=(picture_slide,))
	root = package.parse_xml(exporter._content_xml(picture_deck, theme,
		exporter._layout_names(picture_deck), {("slide-1", "body"): "Pictures/picture.png"}),
		"content.xml")
	picture_attributes = root.find(f".//{{{exporter.DRAW_NS}}}frame").attrib
	text_attributes = exporter._frame_attributes(text_item, layout_deck, theme, "Text", {})
	assert (picture_attributes[f"{{{exporter.SVG_NS}}}x"],
		picture_attributes[f"{{{exporter.SVG_NS}}}y"],
		picture_attributes[f"{{{exporter.SVG_NS}}}width"],
		picture_attributes[f"{{{exporter.SVG_NS}}}height"]) == (
		exporter._cm_x(displayed.x, layout_deck, theme),
		exporter._cm_y(displayed.y, layout_deck, theme),
		exporter._cm_x(displayed.width, layout_deck, theme),
		exporter._cm_y(displayed.height, layout_deck, theme))
	assert text_attributes[f"{{{exporter.SVG_NS}}}width"] == exporter._cm_x(
		text_item.rectangle.width, layout_deck, theme)


#============================================
def test_drawing_page_style_hides_master_chrome() -> None:
	"""Every emitted page suppresses master date, footer, and page-number placeholders."""
	layout_deck = deck()
	root = package.parse_xml(exporter._content_xml(layout_deck,
		slide_lib.presentation_theme.default_theme(), exporter._layout_names(layout_deck), {}),
		"content.xml")
	properties = root.find(f".//{{{exporter.STYLE_NS}}}drawing-page-properties").attrib
	assert (properties[f"{{{exporter.PRESENTATION_NS}}}background-visible"],
		properties[f"{{{exporter.PRESENTATION_NS}}}background-objects-visible"],
		properties[f"{{{exporter.PRESENTATION_NS}}}display-page-number"],
		properties[f"{{{exporter.PRESENTATION_NS}}}display-footer"],
		properties[f"{{{exporter.PRESENTATION_NS}}}display-date-time"]) == (
		"true", "true", "false", "false", "false")


#============================================


#============================================
def test_djot_inline_formatting_survives_editable_export(tmp_path: pathlib.Path) -> None:
	"""Standard Djot marks must style editable text instead of leaking delimiter characters."""
	source_path = tmp_path / "formatting.djot"
	source_path.write_text("=== layout: one-panel\n# Formatting\n@body\n\n"
		"_italic_ {*bold*} {_also italic_} *also bold* `code` H~2~O 20^th^\n\n"
		"{=Shark Talk presentations=}\n\n{+insert+} {-delete-}\n\n"
		"{=*bold highlight* and {+underlined+}=}\n", encoding="utf-8")
	theme = slide_lib.presentation_theme.default_theme()
	plan = slide_lib.layout_engine.compile_layout_deck(
		slide_lib.djot_parser.parse_deck(source_path), theme).plan
	root = package.parse_xml(exporter._content_xml(
		plan, theme, exporter._layout_names(plan), {}), "content.xml")
	styles = {element.attrib[f"{{{exporter.STYLE_NS}}}name"]:
		element.find(f"{{{exporter.STYLE_NS}}}text-properties").attrib
		for element in root.findall(f".//{{{exporter.STYLE_NS}}}style")
		if element.find(f"{{{exporter.STYLE_NS}}}text-properties") is not None}
	properties = {span.text: styles[span.attrib[f"{{{exporter.TEXT_NS}}}style-name"]]
		for span in root.findall(f".//{{{exporter.TEXT_NS}}}span")}
	for label in ("italic", "also italic"):
		assert properties[label][f"{{{exporter.FO_NS}}}font-style"] == "italic"
	for label in ("bold", "also bold", "bold highlight"):
		assert properties[label][f"{{{exporter.FO_NS}}}font-weight"] == "bold"
	assert "Mono" in properties["code"][f"{{{exporter.FO_NS}}}font-family"]
	assert properties["2"][f"{{{exporter.STYLE_NS}}}text-position"].startswith("sub ")
	assert properties["th"][f"{{{exporter.STYLE_NS}}}text-position"].startswith("super ")
	for label in ("Shark Talk presentations", "bold highlight", "underlined"):
		assert properties[label][f"{{{exporter.FO_NS}}}background-color"].startswith("#")
	for label in ("insert", "underlined"):
		assert properties[label][f"{{{exporter.STYLE_NS}}}text-underline-style"] == "solid"
	assert properties["delete"][f"{{{exporter.STYLE_NS}}}text-line-through-style"] == "solid"


#============================================
@pytest.mark.parametrize("course", slide_lib.presentation_theme.color_theme_names())
def test_dividers_preserve_course_color_and_background_contrast(
		tmp_path: pathlib.Path, course: str) -> None:
	"""Prevent washed-out tints while preserving the agreed 2:1 background separation."""
	source_path = tmp_path / "transitions.djot"
	source_path.write_text(f"color-theme: {course}\n\n=== layout: section\n\n# Topic\n\n"
		"=== layout: subsection\n\n# Subtopic\n\n"
		"=== layout: subsubsection\n\n# Detail\n", encoding="utf-8")
	theme = slide_lib.presentation_theme.default_theme(course)
	plan = slide_lib.layout_engine.compile_layout_deck(
		slide_lib.djot_parser.parse_deck(source_path), theme).plan
	root = package.parse_xml(exporter._content_xml(
		plan, theme, exporter._layout_names(plan), {}), "content.xml")
	colors = []
	frame = next(item for item in plan.slides[0].objects
		if isinstance(item.content, content.ShapeContent))
	assert frame.content.style.fill_role is None
	for page in root.findall(f".//{{{exporter.DRAW_NS}}}page"):
		style = next(style for style in root.findall(f".//{{{exporter.STYLE_NS}}}style")
			if style.attrib.get(f"{{{exporter.STYLE_NS}}}name") == page.attrib[f"{{{exporter.DRAW_NS}}}style-name"])
		colors.append(style.find(f"{{{exporter.STYLE_NS}}}drawing-page-properties").attrib[
			f"{{{exporter.DRAW_NS}}}fill-color"])
	palette = slide_lib.presentation_theme.course_color_theme(course)
	luminances = [0.0, *(relative_luminance(color) for color in colors), 1.0]
	for dark, light in zip(luminances, luminances[1:]):
		assert (light + 0.05) / (dark + 0.05) >= 2.0
	assert 1.05 / (relative_luminance(colors[0]) + 0.05) >= 5.5
	assert (relative_luminance(colors[2]) + 0.05) / 0.05 >= 5.5
	assert relative_luminance(colors[2]) < relative_luminance(palette.ultra_light_color) < 1
	assert theme.gradient_start_color == palette.medium_color
	palette_hls = [colorsys.rgb_to_hls(*(int(color.lstrip("#")[index:index + 2], 16) / 255
		for index in (0, 2, 4))) for color in (theme.accent_color, *colors, palette.ultra_light_color)]
	accent_hue, _, accent_saturation = palette_hls[0]
	for hue, _, saturation in palette_hls[1:]:
		# Broad tolerances allow 8-bit rounding without pinning the palette's exact hex values.
		hue_difference = abs(hue - accent_hue)
		assert min(hue_difference, 1 - hue_difference) < 0.01
		assert abs(saturation - accent_saturation) < 0.02
	assert plan.slides[1].surface.background_role is primitives.StyleRole.SUBSECTION
	assert plan.slides[2].surface.background_role is primitives.StyleRole.SUBSUBSECTION
	# The hierarchy must remain visible without relying only on hue differences.
	shapes = [next(item.content.kind for item in slide.objects
		if isinstance(item.content, content.ShapeContent)) for slide in plan.slides]
	assert shapes == [primitives.ShapeKind.ROUNDED_RECTANGLE,
		primitives.ShapeKind.RECTANGLE, primitives.ShapeKind.RECTANGLE]
	for slide in plan.slides:
		title = next(item for item in slide.objects if isinstance(item.content, content.TextContent))
		assert title.content.paragraphs[0].properties.horizontal_alignment is \
			primitives.HorizontalAlignment.CENTER
	for slide, ink, fill in zip(plan.slides[1:], ("000000", "FFFFFF"),
			(palette.ultra_light_color, palette.dark_color)):
		runs = [run for item in slide.objects if isinstance(item.content, content.TextContent)
			for paragraph in item.content.paragraphs for run in paragraph.inlines
			if isinstance(run, content.TextRun)]
		assert runs and all(run.style.foreground == ink for run in runs)
		panel = next(item for item in slide.objects if isinstance(item.content, content.ShapeContent))
		assert exporter._color_for(panel.content.style.fill_role, theme) == fill
		assert panel.rectangle.y + panel.rectangle.height / 2 == primitives.LOGICAL_SLIDE_HEIGHT / 2
	band = next(item.rectangle for item in plan.slides[1].objects
		if isinstance(item.content, content.ShapeContent))
	assert band.x == 0 and band.width == primitives.LOGICAL_SLIDE_WIDTH


#============================================
@pytest.mark.parametrize("course", slide_lib.presentation_theme.color_theme_names())
@pytest.mark.parametrize("title", ("# Icebreaker\n\n", ""))
def test_icebreaker_prompt_uses_separate_readable_cards(
		tmp_path: pathlib.Path, course: str, title: str) -> None:
	"""Keep the prompt and examples in separate cards with readable text."""
	source_path = tmp_path / "icebreaker.djot"
	source_path.write_text(f"color-theme: {course}\n\n=== layout: prompt\n\n{title}"
		"@prompt\n\nWhat is your example?\n\n@examples\n\n- A sample answer.\n", encoding="utf-8")
	theme = slide_lib.presentation_theme.default_theme(course)
	plan = slide_lib.layout_engine.compile_layout_deck(
		slide_lib.djot_parser.parse_deck(source_path), theme).plan
	slide = plan.slides[0]
	objects = {item.object_id: item for item in slide.objects}
	question_card = objects["question-card"].rectangle
	examples_card = objects["examples-card"].rectangle
	assert theme.top_band_height <= question_card.y
	assert question_card.y + question_card.height < examples_card.y
	for name, card_name, fill, foreground in (
			("prompt", "question-card", primitives.StyleRole.DECORATION, "D40000"),
			("examples", "examples-card", primitives.StyleRole.ULTRA_LIGHT, "333333")):
		card = objects[card_name]
		text = objects[name]
		assert isinstance(card.content, content.ShapeContent)
		assert card.content.style.fill_role is fill
		assert card.rectangle.y < text.rectangle.y
		assert text.rectangle.y + text.rectangle.height < card.rectangle.y + card.rectangle.height
		assert isinstance(text.content, content.TextContent)
		run = text.content.paragraphs[0].inlines[0]
		assert isinstance(run, content.TextRun)
		assert run.style.foreground == foreground
		background = exporter._color_for(fill, theme)
		assert (relative_luminance(background) + 0.05) / (relative_luminance(foreground) + 0.05) >= 5.5

#============================================
def test_cascade_reveal_targets_resolve_to_native_paragraph_ids(tmp_path: pathlib.Path) -> None:
	"""Every native ODF timing step targets an emitted editable paragraph identity."""
	source_path = tmp_path / "cascade.djot"
	source_path.write_text("=== layout: one-panel\n\n@body\n\n=> cascade appear\n"
		"- Parent\n\n  - Child\n- Second\n", encoding="utf-8")
	theme = slide_lib.presentation_theme.default_theme()
	plan = slide_lib.layout_engine.compile_layout_deck(
		slide_lib.djot_parser.parse_deck(source_path), theme).plan
	output = exporter.write_odp(plan, theme, tmp_path / "cascade.odp")
	with zipfile.ZipFile(output) as archive:
		root = package.parse_xml(archive.read("content.xml"), "content.xml")
	target_attribute = f"{{{slide_lib.odp_animation.SMIL_NS}}}targetElement"
	xml_id = "{http://www.w3.org/XML/1998/namespace}id"
	targets = [element.attrib[target_attribute] for element in root.findall(
		".//{urn:oasis:names:tc:opendocument:xmlns:animation:1.0}set")]
	ids = {element.attrib[xml_id] for element in root.iter() if xml_id in element.attrib}
	assert len(targets) == 2 and set(targets) <= ids


#============================================
def test_one_panel_appear_targets_only_the_answer_list(tmp_path: pathlib.Path) -> None:
	"""A text-only frame must not hide its prompt and choices with an answer reveal."""
	source_path = tmp_path / "one_panel_answer.djot"
	source_path.write_text("=== layout: one-panel\n\n@body\n\n"
		"What is the answer?\n\n- Choice A\n- Choice B\n\n=> appear\n"
		"- Answer C\n- Explanation for answer C.\n", encoding="utf-8")
	theme = slide_lib.presentation_theme.default_theme()
	plan = slide_lib.layout_engine.compile_layout_deck(
		slide_lib.djot_parser.parse_deck(source_path), theme).plan
	output = exporter.write_odp(plan, theme, tmp_path / "one_panel_answer.odp")
	with zipfile.ZipFile(output) as archive:
		root = package.parse_xml(archive.read("content.xml"), "content.xml")
	target_attribute = f"{{{slide_lib.odp_animation.SMIL_NS}}}targetElement"
	sets = root.findall(".//{urn:oasis:names:tc:opendocument:xmlns:animation:1.0}set")
	assert len(sets) == 1
	target = sets[0].attrib[target_attribute]
	xml_id = "{http://www.w3.org/XML/1998/namespace}id"
	targeted = next(item for item in root.iter() if item.attrib.get(xml_id) == target)
	paragraphs = ["".join(item.itertext()).strip() for item in targeted.findall(
		f".//{{{exporter.TEXT_NS}}}p")]
	assert paragraphs == ["Answer C", "Explanation for answer C."]
	visible_text = "".join(root.itertext())
	assert all(value in visible_text for value in ("What is the answer?", "Choice A", "Choice B"))


#============================================
def test_object_reveal_target_is_a_native_rounded_answer_popup(tmp_path: pathlib.Path) -> None:
	"""The answer retains its reveal identity and native editable popup styling."""
	source_path = tmp_path / "multiple_choice.djot"
	source_path.write_text("=== layout: multiple-choice\n\n@question\n\nQuestion?\n\n"
		"- Choice A\n- Choice B\n\n@answer\n\nAnswer.\n", encoding="utf-8")
	theme = slide_lib.presentation_theme.default_theme()
	plan = slide_lib.layout_engine.compile_layout_deck(
		slide_lib.djot_parser.parse_deck(source_path), theme).plan
	output = exporter.write_odp(plan, theme, tmp_path / "multiple_choice.odp")
	with zipfile.ZipFile(output) as archive:
		root = package.parse_xml(archive.read("content.xml"), "content.xml")
	target_attribute = f"{{{slide_lib.odp_animation.SMIL_NS}}}targetElement"
	target = root.find(".//{urn:oasis:names:tc:opendocument:xmlns:animation:1.0}set").attrib[target_attribute]
	xml_id = "{http://www.w3.org/XML/1998/namespace}id"
	answer = next(item for item in root.iter() if item.attrib.get(xml_id) == target)
	assert answer.tag == f"{{{exporter.DRAW_NS}}}rect"
	assert answer.attrib[f"{{{exporter.PRESENTATION_NS}}}class"] == "object"
	radius = answer.attrib[f"{{{exporter.DRAW_NS}}}corner-radius"]
	assert float(radius.removesuffix("pt")) == 16
	style_name = answer.attrib[f"{{{exporter.PRESENTATION_NS}}}style-name"]
	style = next(item for item in root.findall(f".//{{{exporter.STYLE_NS}}}style")
		if item.attrib[f"{{{exporter.STYLE_NS}}}name"] == style_name)
	properties = style.find(f"{{{exporter.STYLE_NS}}}graphic-properties").attrib
	assert properties[f"{{{exporter.DRAW_NS}}}fill-color"] == "#F2F3F5"
	assert properties[f"{{{exporter.SVG_NS}}}stroke-color"] == "#7B1E2B"
	assert properties[f"{{{exporter.DRAW_NS}}}stroke"] == "solid"
	span = answer.find(f".//{{{exporter.TEXT_NS}}}span")
	text_style_name = span.attrib[f"{{{exporter.TEXT_NS}}}style-name"]
	text_style = next(item for item in root.findall(f".//{{{exporter.STYLE_NS}}}style")
		if item.attrib[f"{{{exporter.STYLE_NS}}}name"] == text_style_name)
	text_properties = text_style.find(f"{{{exporter.STYLE_NS}}}text-properties").attrib
	assert text_properties[f"{{{exporter.FO_NS}}}color"] == "#7B1E2B"


#============================================
def test_native_table_exports_explicit_cell_fills_over_theme_defaults(tmp_path: pathlib.Path) -> None:
	"""Explicit fills reach editable ODP cell styles, including empty and total cells."""
	path = tmp_path / "fills.djot"
	path.write_text("=== layout: one-panel\n\n@body\n\n"
		"| [Gene]{background-color=#123456} | Count |\n| --- | --- |\n"
		"| []{background-color=#E6E6E6} | [350]{background-color=#E6F2E6} |\n"
		"| Total | [350]{background-color=#F6E8FB} |\n", encoding="utf-8")
	theme = slide_lib.presentation_theme.default_theme()
	plan = slide_lib.layout_engine.compile_layout_deck(
		slide_lib.djot_parser.parse_deck(path), theme).plan
	output = exporter.write_odp(plan, theme, tmp_path / "fills.odp")
	with zipfile.ZipFile(output) as archive:
		root = package.parse_xml(archive.read("content.xml"), "content.xml")
	backgrounds = [properties[f"{{{exporter.FO_NS}}}background-color"]
		for properties in table_cell_properties(root)]
	assert [backgrounds[index] for index in (0, 2, 3)] == ["#123456", "#E6E6E6", "#E6F2E6"]
	assert backgrounds[-1] == "#F6E8FB"


#============================================
def test_authored_colspan_exports_native_merge_and_covered_cells(tmp_path: pathlib.Path) -> None:
	"""A source colspan becomes one native merged cell and real covered grid positions."""
	path = tmp_path / "merge.djot"
	path.write_text("=== layout: one-panel\n\n@body\n\n"
		"| C | D | H | Count |\n| --- | --- | --- | --- |\n"
		"| [Total]{colspan=3 background-color=#80BD80} | 1,400 |\n", encoding="utf-8")
	theme = slide_lib.presentation_theme.default_theme()
	plan = slide_lib.layout_engine.compile_layout_deck(slide_lib.djot_parser.parse_deck(path), theme).plan
	output = exporter.write_odp(plan, theme, tmp_path / "merge.odp")
	with zipfile.ZipFile(output) as archive:
		root = package.parse_xml(archive.read("content.xml"), "content.xml")
	ns = {"table": "urn:oasis:names:tc:opendocument:xmlns:table:1.0"}
	row = root.findall(".//table:table-row", ns)[-1]
	assert row[0].get(f"{{{ns['table']}}}number-columns-spanned") == "3"
	assert len(row.findall("table:covered-table-cell", ns)) == 2
	assert len(row.findall("table:table-cell", ns)) == 2


#============================================
def test_validation_rejects_manifest_and_reference_consistency_errors() -> None:
	items = payloads()
	items["extra.bin"] = b"orphan"
	with pytest.raises(ValueError, match="missing a manifest"):
		package.validate_odp_members(items)
	items = payloads()
	items["Pictures/reachable.png"] = b"reachable"
	items["content.xml"] = xml(
		'<office:document-content xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
		'xmlns:xlink="http://www.w3.org/1999/xlink" office:version="1.3" '
		'xlink:href="Pictures/reachable.png"/>')
	with pytest.raises(ValueError, match="missing a manifest"):
		package.validate_odp_members(items)
	items = payloads()
	manifest = package.parse_xml(items[package.MANIFEST_NAME], package.MANIFEST_NAME)
	entry = next(node for node in manifest if node.get(package.MANIFEST_FULL_PATH) == "styles.xml")
	manifest.remove(entry)
	items[package.MANIFEST_NAME] = lxml.etree.tostring(manifest)
	with pytest.raises(ValueError, match="missing a manifest"):
		package.validate_odp_members(items)
	items = payloads()
	items[package.MANIFEST_NAME] = items[package.MANIFEST_NAME].replace(b"content.xml", b"absent.xml")
	with pytest.raises(ValueError, match="manifest references missing"):
		package.validate_odp_members(items)
	items = payloads()
	items["content.xml"] = xml(
		'<office:document-content xmlns:office="urn:oasis:names:tc:opendocument:xmlns:office:1.0" '
		'xmlns:xlink="http://www.w3.org/1999/xlink" office:version="1.3" '
		'xlink:href="Pictures/missing.png"/>')
	with pytest.raises(ValueError, match="XML reference"):
		package.validate_odp_members(items)
	items = payloads()
	items["Pictures/generated.png"] = b"generated"
	items[package.MANIFEST_NAME] = exporter._manifest_xml(items)
	with pytest.raises(ValueError, match="generated media is unreachable"):
		package.validate_odp_members(items, frozenset({"Pictures/generated.png"}))


#============================================
def test_validate_package_rejects_duplicate_member_and_unsafe_path(tmp_path: pathlib.Path) -> None:
	duplicate = tmp_path / "duplicate.odp"
	with pytest.warns(UserWarning, match="Duplicate"):
		with zipfile.ZipFile(duplicate, "w") as archive:
			archive.writestr("mimetype", package.ODP_MIMETYPE)
			archive.writestr("mimetype", package.ODP_MIMETYPE)
	with pytest.raises(ValueError, match="repeats"):
		package.validate_package(duplicate, ".odp", package.ODP_MIMETYPE, frozenset({"mimetype"}))
	unsafe = tmp_path / "unsafe.odp"
	with zipfile.ZipFile(unsafe, "w") as archive:
		archive.writestr("mimetype", package.ODP_MIMETYPE, compress_type=zipfile.ZIP_STORED)
		archive.writestr("../unsafe", b"bad")
	with pytest.raises(ValueError, match="unsafe"):
		package.validate_package(unsafe, ".odp", package.ODP_MIMETYPE, frozenset({"mimetype"}))


#============================================
def test_atomic_publish_preserves_existing_destination_on_validation_failure(tmp_path: pathlib.Path) -> None:
	destination = tmp_path / "existing.odp"
	destination.write_bytes(b"known good")
	items = payloads()
	items.pop("content.xml")
	with pytest.raises(ValueError, match="required"):
		package.publish_odp(destination, items)
	assert destination.read_bytes() == b"known good"
