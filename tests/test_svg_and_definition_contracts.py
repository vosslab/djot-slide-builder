"""Editable figure and definition contracts across the native pipeline."""

import io
import pathlib
import zipfile

import pytest
import lxml.etree
import PIL.Image

import slide_lib.importers.odp_geometry
import slide_lib.djot_parser
import slide_lib.importers.djot_text
import slide_lib.importers.odf_text
import slide_lib.importers.odf_styles
import slide_lib.layout_content
import slide_lib.layout_engine
import slide_lib.odp_export
import slide_lib.odf_package
import slide_lib.presentation_theme
import slide_lib.svg_images


#============================================
def test_imported_djot_text_uses_character_references() -> None:
	"""Imported visible Unicode remains ASCII-authored Djot source."""
	assert slide_lib.importers.djot_text.djot_text("alpha &alpha;") == "alpha &#945;"


#============================================
def test_svg_payload_and_aspect_survive_comparison_export(tmp_path: pathlib.Path) -> None:
	"""A figure stays SVG while unequal captions share an aligned native text row."""
	svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 100">'
		'<text x="10" y="50">Editable label</text></svg>')
	(tmp_path / "figure.svg").write_text(svg)
	source = tmp_path / "comparison.djot"
	source.write_text('=== layout: image-comparison\n\n# Checkpoints\n\n'
		'@top-left\n\n![Stop](figure.svg)\n\n@top-right\n\n![Go](figure.svg)\n\n'
		'@bottom-left\n\nStop.\n\n@bottom-right\n\n'
		'With full chromosome attachment, go-ahead signal is received.\n')
	theme = slide_lib.presentation_theme.default_theme()
	plan = slide_lib.layout_engine.compile_layout_deck(
		slide_lib.djot_parser.parse_deck(source), theme).plan
	page = plan.slides[0]
	figures = [item for item in page.objects
		if isinstance(item.content, slide_lib.layout_content.PictureContent)]
	slots = {slot.slot_id: slot for slot in page.slots}
	assert slots["bottom-left"].rectangle.y == slots["bottom-right"].rectangle.y
	output = slide_lib.odp_export.write_odp(plan, theme, tmp_path / "comparison.odp")
	with zipfile.ZipFile(output) as archive:
		root = parse_test_xml(archive.read("content.xml"))
		draw = slide_lib.odp_export.DRAW_NS
		svg_ns = slide_lib.odp_export.SVG_NS
		images = root.findall(f".//{{{draw}}}frame/{{{draw}}}image")
		assert len(images) == 2
		for figure, image in zip(figures, images, strict=True):
			member = image.attrib[f"{{{slide_lib.odp_export.XLINK_NS}}}href"]
			assert member.endswith(".svg")
			packaged_svg = parse_test_xml(archive.read(member))
			assert "Editable label" in packaged_svg.itertext()
			x, y, width, height = (float(image.getparent().attrib[f"{{{svg_ns}}}{name}"].removesuffix("cm"))
				for name in ("x", "y", "width", "height"))
			display = figure.content.placement.displayed_rectangle
			assert (x / theme.slide_width_cm, y / theme.slide_height_cm,
				width / theme.slide_width_cm, height / theme.slide_height_cm) == pytest.approx(
				(display.x / plan.canvas.width, display.y / plan.canvas.height,
					display.width / plan.canvas.width, display.height / plan.canvas.height))
			assert width / height == pytest.approx(2)
		assert b"image/svg+xml" in archive.read("META-INF/manifest.xml")
		assert any("With full chromosome" in "".join(text.itertext())
			for text in root.findall(f".//{{{draw}}}text-box"))


#============================================
def test_large_svg_is_packaged_as_transparent_webp(tmp_path: pathlib.Path) -> None:
	"""Large vector input becomes one intact, transparent raster package asset."""
	svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 100">'
		'<circle cx="60" cy="50" r="30" fill="#e02020"/></svg>')
	original = (svg[:-6] + '<!--' + ' padding' * 140000 + '--></svg>').encode()
	figure = tmp_path / "large-figure.svg"
	figure.write_bytes(original)
	source = tmp_path / "large-figure.djot"
	source.write_text('=== layout: one-panel\n\n@body\n\n![Large figure](large-figure.svg)\n')
	theme = slide_lib.presentation_theme.default_theme()
	plan = slide_lib.layout_engine.compile_layout_deck(
		slide_lib.djot_parser.parse_deck(source), theme).plan
	output = slide_lib.odp_export.write_odp(plan, theme, tmp_path / "large-figure.odp")
	with zipfile.ZipFile(output) as archive:
		member, = (name for name in archive.namelist() if name.startswith("Pictures/"))
		assert member.endswith(".webp")
		payload = archive.read(member)
		manifest = parse_test_xml(archive.read("META-INF/manifest.xml"))
		entries = [element for element in manifest.iter()
			if element.get("{urn:oasis:names:tc:opendocument:xmlns:manifest:1.0}full-path") == member]
		assert len(entries) == 1
		assert entries[0].get("{urn:oasis:names:tc:opendocument:xmlns:manifest:1.0}media-type") == "image/webp"
	with PIL.Image.open(io.BytesIO(payload)) as image:
		assert image.format == "WEBP"
		assert image.width / image.height == pytest.approx(2)
		alpha = image.getchannel("A")
		assert alpha.getpixel((0, 0)) == 0
		assert alpha.getpixel((round(image.width * 0.3), image.height // 2)) == 255
	assert figure.read_bytes() == original


#============================================
def test_frame_formatting_resets_and_exact_color_survive_export(tmp_path: pathlib.Path) -> None:
	"""Keep inherited emphasis, capitalization, unknown RGB, and explicit normal resets."""
	ns = slide_lib.importers.odp_geometry.NS
	declarations = ' '.join(f'xmlns:{key}="{value}"' for key, value in ns.items())
	root = parse_test_xml(f'<root {declarations}>'
		'<style:style style:name="graphic"><style:graphic-properties draw:fill="none"/></style:style>'
		'<style:style style:name="base"><style:text-properties fo:font-weight="bold" '
		'fo:font-style="italic" fo:color="#CC00CC" fo:text-transform="uppercase" '
		'style:text-underline-style="solid"/></style:style>'
		'<style:style style:name="term" style:parent-style-name="base"/>'
		'<style:style style:name="normal"><style:text-properties fo:font-weight="normal" '
		'fo:font-style="normal" fo:color="#000000" fo:text-transform="none" '
		'style:text-underline-style="none"/></style:style>'
		'<draw:frame draw:style-name="graphic" presentation:style-name="term">'
		'<draw:text-box><text:p>Important <text:span text:style-name="normal">Aa remains Aa</text:span>'
		' again</text:p></draw:text-box></draw:frame></root>')
	styles = slide_lib.importers.odf_styles.definitions((root,))
	frame = root.find('draw:frame', ns)
	context = slide_lib.importers.odf_text.text_style(frame, styles,
		slide_lib.importers.odf_text.TextStyle())
	paragraphs = slide_lib.importers.odf_text.text_paragraphs(frame, styles, context)
	runs = paragraphs[0][1]
	assert runs[0].text == 'IMPORTANT ' and runs[0].italic and runs[0].bold
	assert runs[0].underline and runs[0].color == '#CC00CC'
	assert runs[1].text == 'Aa remains Aa' and runs[1].color == 'black'
	assert not (runs[1].italic or runs[1].bold or runs[1].underline)
	assert runs[2].italic and runs[2].text == ' AGAIN'
	source = tmp_path / 'formatting.djot'
	source.write_text('=== layout: one-panel\n\n@body\n\n- '
		+ slide_lib.importers.djot_text.render_runs(runs) + '\n')
	theme = slide_lib.presentation_theme.default_theme()
	plan = slide_lib.layout_engine.compile_layout_deck(
		slide_lib.djot_parser.parse_deck(source), theme).plan
	output = slide_lib.odp_export.write_odp(plan, theme, tmp_path / 'formatting.odp')
	with zipfile.ZipFile(output) as archive:
		written = parse_test_xml(archive.read('content.xml'))
	written_styles = slide_lib.importers.odf_styles.definitions((written,))
	spans = written.findall('.//text:span', ns)
	important = next(span for span in spans if span.text and 'IMPORTANT' in span.text)
	plain = next(span for span in spans if span.text and 'Aa remains Aa' in span.text)
	assert slide_lib.importers.odf_styles.emphasis(important, written_styles, False, False) == (True, True)
	assert slide_lib.importers.odf_styles.emphasis(plain, written_styles, False, False) == (False, False)
	assert slide_lib.importers.odf_styles.attribute(important, written_styles,
		slide_lib.importers.odf_styles.qname('fo', 'font-style')) == 'italic'
	assert slide_lib.importers.odf_styles.attribute(important, written_styles,
		slide_lib.importers.odf_styles.qname('fo', 'color')).upper() == '#CC00CC'


#============================================
def test_svg_dimensions_require_local_static_positive_viewport(tmp_path: pathlib.Path) -> None:
	"""SVG components cannot depend on remote images or invalid viewport sizes."""
	path = tmp_path / 'figure.svg'
	path.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="2in" height="72pt"/>')
	assert slide_lib.svg_images.dimensions(path) == (192, 96)
	path.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 0 20"/>')
	with pytest.raises(ValueError, match='positive'):
		slide_lib.svg_images.dimensions(path)
	path.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20">'
		'<image href="https://example.com/figure.png"/></svg>')
	with pytest.raises(ValueError, match='embedded'):
		slide_lib.svg_images.dimensions(path)


#============================================
@pytest.mark.parametrize("tag", ["image", "feImage"])
def test_image_free_svg_rejects_nested_images_regardless_of_suffix(tag: str) -> None:
	"""Explicit image-free validation also applies to historical SVG filenames."""
	wrapped = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 10">'
		f'<g><{tag} href="data:image/webp;base64,YQ=="/></g></svg>').encode()
	with pytest.raises(ValueError, match="cannot contain image elements"):
		slide_lib.svg_images.dimensions_blob(wrapped, "figure.drawn.svg")
	with pytest.raises(ValueError, match="cannot contain image elements"):
		slide_lib.svg_images.dimensions_blob(wrapped, "figure.image.svg", image_free=True)


#============================================
def test_image_free_svg_allows_fragment_references() -> None:
	"""Strict sizing accepts reusable vector shapes and paint in the same document."""
	svg = (b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 10">'
		b'<defs><linearGradient id="color"/><rect id="shape" width="20" height="10"/></defs>'
		b'<use href="#shape" fill="url(#color)"/></svg>')
	assert slide_lib.svg_images.dimensions_blob(svg, "figure.svg", image_free=True) == (20, 10)
	inline = svg.replace(b'#shape', b'data:image/png;base64,YQ==')
	with pytest.raises(ValueError, match="references must be local fragments"):
		slide_lib.svg_images.dimensions_blob(inline, "figure.svg", image_free=True)


#============================================
def test_drawn_svg_requires_complete_path_commands() -> None:
	"""Catch a missing cubic endpoint before export can silently drop the outline."""
	compact = b"M.5.5c1e-2-.5 2 2 3 3a10 10 0 0110-10z"
	svg = (b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 10">\n'
		b'<path d="' + compact + b'"/>\n</svg>')
	assert slide_lib.svg_images.dimensions_blob(svg, "enzyme.drawn.svg") == (20, 10)
	incomplete = svg.replace(compact, b"M0 0 C1 2 3 4 Z")
	with pytest.raises(ValueError, match=r"enzyme\.drawn\.svg:2: invalid SVG path data"):
		slide_lib.svg_images.dimensions_blob(incomplete, "enzyme.drawn.svg")


#============================================
def parse_test_xml(source: str | bytes) -> lxml.etree._Element:
	"""Parse test XML through the bounded production XML reader."""
	data = source.encode("utf-8") if isinstance(source, str) else source
	return slide_lib.odf_package.parse_xml(data, "test.xml")
