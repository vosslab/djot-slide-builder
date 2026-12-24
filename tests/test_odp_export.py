"""Fast XML and ZIP contract tests for the native ODP package skeleton."""

# Standard Library
import colorsys
import dataclasses
import pathlib
import zipfile

import lxml.etree
import pytest

import layout_test_helpers
import slide_lib.djot_parser
import slide_lib.layout_engine
import slide_lib.layout_content as content
import slide_lib.layout_primitives as primitives
import slide_lib.odp_animation
import slide_lib.odf_package as package
import slide_lib.odp_export as exporter
import slide_lib.odp_text
import slide_lib.presentation_theme


#============================================
def relative_luminance(hex_color: str) -> float:
	"""Measure sRGB surfaces with the WCAG relative-luminance formula."""
	channels = [int(hex_color.lstrip("#")[index:index + 2], 16) / 255 for index in (0, 2, 4)]
	linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4
		for value in channels]
	result = sum(value * weight for value, weight in zip(linear, (0.2126, 0.7152, 0.0722)))
	return result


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
	layout_deck = layout_test_helpers.compile_source(tmp_path,
		"=== layout: title-only\n\n# Public title\n\n"
		"=== layout: title-only\n\nhidden: true\n\n# Hidden title\n").plan
	destination = exporter.write_odp(layout_deck, theme, tmp_path / "deck.odp")
	with zipfile.ZipFile(destination) as archive:
		first_member = archive.infolist()[0]
		assert first_member.filename == "mimetype" and first_member.compress_type == zipfile.ZIP_STORED
		assert archive.read("Pictures/theme.png") == b"theme image"
		root = package.parse_xml(archive.read("content.xml"), "content.xml")
	public, hidden = root.findall(f".//{{{exporter.DRAW_NS}}}page")
	assert "Public title" in "".join(public.itertext())
	assert "Hidden title" in "".join(hidden.itertext())
	page_style = hidden.attrib[f"{{{exporter.DRAW_NS}}}style-name"]
	style = root.find(f".//{{{exporter.STYLE_NS}}}style[@{{{exporter.STYLE_NS}}}name='{page_style}']")
	properties = style.find(f"{{{exporter.STYLE_NS}}}drawing-page-properties")
	assert properties.attrib[f"{{{exporter.PRESENTATION_NS}}}visibility"] == "hidden"


#============================================
def test_write_odp_embeds_and_selects_each_validated_font_face(tmp_path: pathlib.Path) -> None:
	"""Editable text styles select deterministic embedded resources for every supported face."""
	layout_deck = layout_test_helpers.compile_source(tmp_path,
		"=== layout: one-panel\n\n@body\n\nBody\n").plan
	page, = layout_deck.slides
	item = next(item for item in page.objects if isinstance(item.content, content.TextContent))
	styles = tuple(content.TextRun(str(index), content.RunStyle(profile.family, "ink",
		bold=profile.bold, italic=profile.italic)) for index, profile in enumerate(
		slide_lib.presentation_theme.FONT_FACE_PROFILES, start=1))
	paragraph = dataclasses.replace(item.content.paragraphs[0], inlines=styles)
	updated_item = dataclasses.replace(item, content=content.TextContent((paragraph,)))
	updated_deck = dataclasses.replace(layout_deck, slides=(dataclasses.replace(
		page, objects=(updated_item,)),))
	output = exporter.write_odp(updated_deck, slide_lib.presentation_theme.default_theme(),
		tmp_path / "embedded.odp")
	with zipfile.ZipFile(output) as archive:
		root = package.parse_xml(archive.read("content.xml"), "content.xml")
		faces = slide_lib.presentation_theme.odf_font_faces()
		license_payloads, _license_media_types = \
			slide_lib.presentation_theme.odf_font_license_payloads()
		assert license_payloads
		assert all(archive.read(member) == payload for member, payload in license_payloads.items())
		manifest_root = package.parse_xml(archive.read(package.MANIFEST_NAME), package.MANIFEST_NAME)
		manifest_media = {element.attrib[package.MANIFEST_FULL_PATH]: element.attrib[
			f"{{{exporter.MANIFEST_NS}}}media-type"]
			for element in manifest_root.findall(f".//{package.MANIFEST_FILE_ENTRY}")}
		assert all(manifest_media[face.package_member] == face.media_type for face in faces)
		assert all(manifest_media[member] == "text/plain" for member in license_payloads)
		declarations = {element.attrib[f"{{{exporter.STYLE_NS}}}name"]: element
			for element in root.findall(f".//{{{exporter.STYLE_NS}}}font-face")}
		for face in faces:
			assert archive.read(face.package_member) == \
				slide_lib.presentation_theme.font_asset_path(face.profile).read_bytes()
			uri = declarations[face.odf_name].find(
				f"{{{exporter.SVG_NS}}}font-face-src/{{{exporter.SVG_NS}}}font-face-uri")
			assert uri is not None and uri.attrib[f"{{{exporter.XLINK_NS}}}href"] == face.package_member
		style_properties = {}
		for element in root.findall(f".//{{{exporter.STYLE_NS}}}style"):
			properties = element.find(f"{{{exporter.STYLE_NS}}}text-properties")
			if properties is not None:
				style_properties[element.attrib[f"{{{exporter.STYLE_NS}}}name"]] = properties.attrib
		for index, face in enumerate(faces, start=1):
			span = next(element for element in root.findall(f".//{{{exporter.TEXT_NS}}}span")
				if element.text == str(index))
			properties = style_properties[span.attrib[f"{{{exporter.TEXT_NS}}}style-name"]]
			assert properties[f"{{{exporter.STYLE_NS}}}font-name"] == face.odf_name and \
				properties[f"{{{exporter.FO_NS}}}font-family"] == face.profile.family


#============================================
def test_linked_text_keeps_its_destination_and_measured_typography(tmp_path: pathlib.Path) -> None:
	"""Editable labels and literal URLs retain distinct typography and their full destination."""
	destination = "https://example.test/course?session=lab"
	url_label = "https://example.test/course"
	plan = layout_test_helpers.compile_source(tmp_path, "=== layout: one-panel\n\n@body\n\n"
		f"[Course website]({destination})\n\n[{url_label}]({destination})\n").plan
	item = next(item for item in plan.slides[0].objects if isinstance(item.content, content.TextContent))
	_, url_paragraph = item.content.paragraphs
	url_run, = url_paragraph.inlines
	theme = slide_lib.presentation_theme.default_theme()
	root = package.parse_xml(exporter._content_xml(plan, theme, exporter._layout_names(plan), {}),
		"content.xml")
	label, url = root.findall(f".//{{{exporter.TEXT_NS}}}span/{{{exporter.TEXT_NS}}}a")
	assert [link.text for link in (label, url)] == ["Course website", url_label]
	font_sizes = []
	for link, family in ((label, "Atkinson Hyperlegible Next"), (url, "IBM Plex Sans Condensed")):
		assert link.attrib[f"{{{exporter.XLINK_NS}}}href"] == destination
		name = link.getparent().attrib[f"{{{exporter.TEXT_NS}}}style-name"]
		style = root.find(f".//{{{exporter.STYLE_NS}}}style[@{{{exporter.STYLE_NS}}}name='{name}']")
		properties = style.find(f"{{{exporter.STYLE_NS}}}text-properties")
		assert properties.attrib[f"{{{exporter.FO_NS}}}font-family"] == family
		size = properties.attrib[f"{{{exporter.FO_NS}}}font-size"].removesuffix("pt")
		font_sizes.append(float(size))
	label_size, url_size = font_sizes
	assert url_size == pytest.approx(url_run.style.size_pt)
	assert url_size < label_size


#============================================
def test_djot_inline_formatting_survives_editable_export(tmp_path: pathlib.Path) -> None:
	"""Standard Djot marks must style editable text instead of leaking delimiter characters."""
	source_path = tmp_path / "formatting.djot"
	source_path.write_text("=== layout: one-panel\n# Formatting\n@body\n\n"
		"_italic_ *bold* `code` H~2~O 20^th^\n\n"
		"{+insert+} {-delete-}\n\n"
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
	assert properties["italic"][f"{{{exporter.FO_NS}}}font-style"] == "italic"
	for label in ("bold", "bold highlight"):
		assert properties[label][f"{{{exporter.FO_NS}}}font-weight"] == "bold"
	assert "Mono" in properties["code"][f"{{{exporter.FO_NS}}}font-family"]
	assert properties["2"][f"{{{exporter.STYLE_NS}}}text-position"].startswith("sub ")
	assert properties["th"][f"{{{exporter.STYLE_NS}}}text-position"].startswith("super ")
	for label in ("bold highlight", "underlined"):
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
	for page in root.findall(f".//{{{exporter.DRAW_NS}}}page"):
		name = page.attrib[f"{{{exporter.DRAW_NS}}}style-name"]
		style = root.find(f".//{{{exporter.STYLE_NS}}}style[@{{{exporter.STYLE_NS}}}name='{name}']")
		colors.append(style.find(f"{{{exporter.STYLE_NS}}}drawing-page-properties").attrib[
			f"{{{exporter.DRAW_NS}}}fill-color"])
	palette = slide_lib.presentation_theme.course_color_theme(course)
	luminances = [0.0, *(relative_luminance(color) for color in colors), 1.0]
	for dark, light in zip(luminances, luminances[1:]):
		assert (light + 0.05) / (dark + 0.05) >= 2.0
	assert relative_luminance(colors[2]) < relative_luminance(palette.ultra_light_color) < 1
	palette_hls = [colorsys.rgb_to_hls(*(int(color.lstrip("#")[index:index + 2], 16) / 255
		for index in (0, 2, 4))) for color in (theme.accent_color, *colors, palette.ultra_light_color)]
	accent_hue, _, accent_saturation = palette_hls[0]
	for hue, _, saturation in palette_hls[1:]:
		# Broad tolerances allow 8-bit rounding without pinning the palette's exact hex values.
		hue_difference = abs(hue - accent_hue)
		assert min(hue_difference, 1 - hue_difference) < 0.01
		assert abs(saturation - accent_saturation) < 0.02
	for slide, surface_color in zip(plan.slides, colors, strict=True):
		title = next(item for item in slide.objects if isinstance(item.content, content.TextContent))
		paragraph, = title.content.paragraphs
		assert paragraph.properties.horizontal_alignment is primitives.HorizontalAlignment.CENTER
		panel = next(item for item in slide.objects if isinstance(item.content, content.ShapeContent))
		fill = panel.content.style.fill_role
		background = surface_color if fill is None else exporter._color_for(fill, theme)
		run, = paragraph.inlines
		dark, light = sorted((relative_luminance(run.style.foreground), relative_luminance(background)))
		assert (light + 0.05) / (dark + 0.05) >= 5.5
	band = next(item.rectangle for item in plan.slides[1].objects
		if isinstance(item.content, content.ShapeContent))
	assert band.x == 0 and band.width == primitives.LOGICAL_SLIDE_WIDTH


#============================================
@pytest.mark.parametrize("course", slide_lib.presentation_theme.color_theme_names())
def test_icebreaker_prompt_uses_separate_readable_cards(tmp_path: pathlib.Path, course: str) -> None:
	"""Keep the prompt and examples in separate cards with readable text."""
	source_path = tmp_path / "icebreaker.djot"
	source_path.write_text(f"color-theme: {course}\n\n=== layout: prompt\n\n# Icebreaker\n\n"
		"@prompt\n\nWhat is your example?\n\n@examples\n\n- A sample answer.\n", encoding="utf-8")
	theme = slide_lib.presentation_theme.default_theme(course)
	plan = slide_lib.layout_engine.compile_layout_deck(
		slide_lib.djot_parser.parse_deck(source_path), theme).plan
	slide = plan.slides[0]
	objects = {item.object_id: item for item in slide.objects}
	question_card = objects["question-card"].rectangle
	examples_card = objects["examples-card"].rectangle
	assert question_card.y + question_card.height < examples_card.y
	for name, card_name in (("prompt", "question-card"), ("examples", "examples-card")):
		card = objects[card_name]
		text = objects[name]
		assert card.content.kind is primitives.ShapeKind.ROUNDED_RECTANGLE
		assert card.rectangle.y < text.rectangle.y
		assert text.rectangle.y + text.rectangle.height < card.rectangle.y + card.rectangle.height
		assert isinstance(text.content, content.TextContent)
		run = text.content.paragraphs[0].inlines[0]
		background = exporter._color_for(card.content.style.fill_role, theme)
		assert (relative_luminance(background) + 0.05) / (relative_luminance(run.style.foreground) + 0.05) >= 5.5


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
	paragraphs = {element.attrib[xml_id]: "".join(element.itertext())
		for element in root.findall(f".//{{{exporter.TEXT_NS}}}p") if xml_id in element.attrib}
	assert [paragraphs[target] for target in targets] == ["Parent", "Second"]
	child = root.find(f".//{{{exporter.TEXT_NS}}}list-item/{{{exporter.TEXT_NS}}}list"
		f"/{{{exporter.TEXT_NS}}}list-item/{{{exporter.TEXT_NS}}}p")
	assert "".join(child.itertext()) == "Child"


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
	radius = answer.attrib[f"{{{exporter.DRAW_NS}}}corner-radius"]
	assert float(radius.removesuffix("pt")) > 0
	paragraph = answer.find(f"{{{exporter.TEXT_NS}}}p")
	assert "".join(paragraph.itertext()) == "Answer."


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
	assert ["".join(cell.itertext()) for cell in row.findall("table:table-cell", ns)] == ["Total", "1,400"]


#============================================
def test_validation_rejects_manifest_and_reference_consistency_errors() -> None:
	items = payloads()
	items["extra.bin"] = b"orphan"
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
def test_validate_package_rejects_duplicate_member(tmp_path: pathlib.Path) -> None:
	duplicate = tmp_path / "duplicate.odp"
	with pytest.warns(UserWarning, match="Duplicate"):
		with zipfile.ZipFile(duplicate, "w") as archive:
			archive.writestr("mimetype", package.ODP_MIMETYPE)
			archive.writestr("mimetype", package.ODP_MIMETYPE)
	with pytest.raises(ValueError, match="repeats"):
		package.validate_package(duplicate, ".odp", package.ODP_MIMETYPE, frozenset({"mimetype"}))


#============================================
def test_atomic_publish_preserves_existing_destination_on_validation_failure(tmp_path: pathlib.Path) -> None:
	destination = tmp_path / "existing.odp"
	destination.write_bytes(b"known good")
	items = payloads()
	items.pop("content.xml")
	with pytest.raises(ValueError, match="required"):
		package.publish_odp(destination, items)
	assert destination.read_bytes() == b"known good"
