"""Public-boundary tests for direct sibling presentation export."""

# Standard Library
import io
import pathlib
import shutil
import zipfile
from unittest import mock

# PIP3 Modules
import PIL.Image
import pypdf
import pytest

# Local Modules
import slide_lib.capacity_report
import slide_lib.layout_content
import slide_lib.native_export
import slide_lib.odf_package
import slide_lib.odp_export
import slide_lib.presentation_theme


ODF_NAMESPACES = {
	"draw": "urn:oasis:names:tc:opendocument:xmlns:drawing:1.0",
	"presentation": "urn:oasis:names:tc:opendocument:xmlns:presentation:1.0",
	"text": "urn:oasis:names:tc:opendocument:xmlns:text:1.0",
}


#============================================
def write_deck(tmp_path: pathlib.Path, source: str) -> pathlib.Path:
	"""Write one test-owned inline Djot source."""
	path = tmp_path / "deck.djot"
	path.write_text(source, encoding="utf-8")
	return path


#============================================
def test_native_odp_renderer_writes_editable_objects(tmp_path: pathlib.Path) -> None:
	"""The public native renderer consumes Djot semantics directly into ODP."""
	source_path = write_deck(tmp_path,
		"color-theme: biochemistry\n\n=== layout: one-panel\n\n# Genetics\n\n@body\n\n"
		"[Course website](https://example.test/course)\n\n"
		"- Parent\n\n  - Child\n")
	deck = slide_lib.native_export.parse_deck(source_path)
	odp_path = slide_lib.native_export.render_native_odp(deck, tmp_path / "deck.odp")
	theme = slide_lib.presentation_theme.default_theme("biochemistry")
	with zipfile.ZipFile(odp_path) as archive:
		content_xml = archive.read("content.xml")
		styles_xml = archive.read("styles.xml")
		root = slide_lib.odf_package.parse_xml(content_xml, "content.xml")
	page = root.find(".//draw:page", ODF_NAMESPACES)
	assert page is not None and page.attrib[
		f"{{{ODF_NAMESPACES['presentation']}}}presentation-page-layout-name"]
	assert root.find(".//draw:frame[@presentation:class='outline']", ODF_NAMESPACES) is not None
	assert root.find(".//text:list-item/text:list/text:list-item", ODF_NAMESPACES) is not None
	assert "Course website" in "".join(root.itertext())
	assert f"#{theme.accent_color}".encode() in content_xml
	assert f"#{theme.gradient_start_color}".encode() in styles_xml


#============================================
def test_movie_odp_includes_native_pages_in_source_order(tmp_path: pathlib.Path) -> None:
	"""A shared fragment can use visible movie pages without importing the hidden template."""
	donor = pathlib.Path(__file__).resolve().parents[1] / "shared/movie_votes/doomsday_vs_dune_3.odp"
	shutil.copyfile(donor, tmp_path / "movies.odp")
	(tmp_path / "movies.djot").write_text(
		"=== layout: movie-odp\n\n[Dune](movies.odp#2)\n\n"
		"=== layout: movie-odp\n\n[Avengers](movies.odp#1)\n", encoding="utf-8")
	(tmp_path / "vote.djot").write_text(
		"=== layout: title-only\n\n# Vote\n", encoding="utf-8")
	source = write_deck(tmp_path, "color-theme: biostatistics\n\ninclude: movies.djot\ninclude: vote.djot\n")
	deck = slide_lib.native_export.parse_deck(source)
	odp = slide_lib.native_export.render_native_odp(deck, tmp_path / "deck.odp")
	package = slide_lib.odf_package.admit_package(odp, ".odp", slide_lib.odf_package.ODP_MIMETYPE,
		slide_lib.odf_package.REQUIRED_ODP_MEMBERS)
	pages = package.content_root.findall(".//draw:page", ODF_NAMESPACES)
	assert len(pages) == 3
	theme = slide_lib.presentation_theme.default_theme("biostatistics")
	namespaces = slide_lib.presentation_theme.NS
	draw = ODF_NAMESPACES["draw"]
	course_band = slide_lib.presentation_theme.course_band_shape(package.styles_root, theme)
	style_name = slide_lib.presentation_theme.qname("presentation", "style-name")
	for page, title in zip(pages, ("Dune: Part Three", "Avengers: Doomsday"), strict=False):
		assert title in "".join(page.itertext())
		assert page.find(".//draw:image", ODF_NAMESPACES) is not None
		master = page.get(f"{{{draw}}}master-page-name")
		band_style, = package.styles_root.xpath(
			"//style:master-page[@style:name=$master]/draw:custom-shape/@presentation:style-name",
			master=master, namespaces=namespaces)
		assert band_style == course_band.attrib[style_name]
	assert "Vote" in "".join(pages[2].itertext())


#============================================
def test_native_odp_generates_a_playable_gif_from_the_webp_source(tmp_path: pathlib.Path) -> None:
	"""Both slides build from one asset, and the fallback preserves motion and alpha."""
	start = PIL.Image.new("RGBA", (24, 16), (0, 0, 0, 0))
	end = start.copy()
	start.paste("blue", (2, 2, 8, 8))
	end.paste("red", (14, 2, 20, 8))
	start.putpixel((3, 3), (0, 0, 0, 0))
	end.putpixel((15, 3), (0, 0, 0, 0))
	webp = tmp_path / "motion.animated.webp"
	start.save(webp, save_all=True, append_images=[end], duration=[90, 170], loop=2, lossless=True)
	source = write_deck(tmp_path, "=== layout: one-panel\n\n@body\n\n![Motion](motion.animated.webp)\n\n"
		"=== layout: one-panel\n\n@body\n\n![Motion](motion.animated.gif)\n")
	deck = slide_lib.native_export.parse_deck(source)
	odp = slide_lib.native_export.render_native_odp(deck, tmp_path / "deck.odp")
	with zipfile.ZipFile(odp) as archive:
		root = slide_lib.odf_package.parse_xml(archive.read("content.xml"), "content.xml")
		first, fallback = root.findall(".//draw:page//draw:image", ODF_NAMESPACES)
		href = f"{{{slide_lib.odp_export.XLINK_NS}}}href"
		assert archive.read(first.attrib[href]) == webp.read_bytes()
		gif = archive.read(fallback.attrib[href])
	with PIL.Image.open(io.BytesIO(gif)) as animation:
		assert animation.format == "GIF" and animation.n_frames == 2
		assert animation.info["loop"] == 2
		for index, (image, delay) in enumerate(((start, 90), (end, 170))):
			animation.seek(index)
			frame = animation.convert("RGBA")
			assert frame.getbbox() == image.getbbox()
			assert frame.getpixel((4 + 12*index, 4)) == image.getpixel((4 + 12*index, 4))
			assert animation.info["duration"] == delay


#============================================
def test_authored_notes_export_only_to_native_note_objects(tmp_path: pathlib.Path) -> None:
	"""Plain note text stays editable and cannot inject visible ODP XML."""
	source_path = write_deck(tmp_path, "=== layout: one-panel\n@speaker-notes\n"
		"Ask <why> & wait.\n\n- Instructor reminder.\n@body\nStudent content.\n"
		"=== layout: blank\nhidden: true\n@speaker-notes\nHidden reminder.\n")
	deck = slide_lib.native_export.parse_deck(source_path)
	odp_path = slide_lib.native_export.render_native_odp(deck, tmp_path / "deck.odp")
	with zipfile.ZipFile(odp_path) as archive:
		root = slide_lib.odf_package.parse_xml(archive.read("content.xml"), "content.xml")
	pages = root.findall(".//draw:page", ODF_NAMESPACES)
	note_text = [tuple("".join(node.itertext()) for node in page.findall(
		"presentation:notes/draw:frame/draw:text-box/text:p", ODF_NAMESPACES)) for page in pages]
	visible_text = "".join("".join(node.itertext()) for page in pages for node in page
		if node.tag != f"{{{ODF_NAMESPACES['presentation']}}}notes")
	assert note_text == [("Ask <why> & wait.", "", "- Instructor reminder."), ("Hidden reminder.",)]
	assert "Student content." in visible_text and "reminder" not in visible_text and "<why>" not in visible_text


#============================================
def test_public_pdf_export_passes_the_generated_odp_to_libreoffice(tmp_path: pathlib.Path) -> None:
	"""The exported PDF replaces slide names with bookmarks to visible dividers."""
	source = write_deck(tmp_path, "=== layout: title-only\n\n# Overview\n\n"
		"=== layout: section\n\n# *Main Section*\n\n"
		"=== layout: subsection\n\nhidden: true\n\n# Hidden Divider\n\n"
		"=== layout: subsection\n\n# Group Work\n\n"
		"=== layout: subsubsection\n\n# Extra Detail\n\n"
		"=== layout: section\n\n# Next Section\n")
	def convert_files(input_paths: tuple[pathlib.Path, ...], output_directory: pathlib.Path,
			output_format: str) -> tuple[pathlib.Path, ...]:
		assert len(input_paths) == 1 and input_paths[0].suffix == ".odp" and input_paths[0].is_file()
		assert output_format == "pdf"
		converted = output_directory / f"{input_paths[0].stem}.pdf"
		writer = pypdf.PdfWriter()
		for index in range(5):
			writer.add_blank_page(width=800, height=500)
			writer.add_outline_item(title=f"slide-{index + 1}", page_number=index)
		writer.write(converted)
		return (converted,)
	with mock.patch.object(slide_lib.native_export, "find_repo_root", return_value=tmp_path), \
			mock.patch.object(slide_lib.native_export.slide_lib.libreoffice, "convert_files",
				side_effect=convert_files) as converted:
		result = slide_lib.native_export.export_deck(str(source), "pdf")
	outputs = result.output_paths()
	assert outputs["odp"].is_file() and outputs["pdf"].is_file()
	assert converted.call_args.args[0] == (outputs["odp"],)
	with outputs["pdf"].open("rb") as stream:
		pdf = pypdf.PdfReader(stream)
		section, children, next_section = pdf.outline
		subsection, = children
		assert len(pdf.pages) == 5
		assert [(entry.title, pdf.get_destination_page_number(entry))
			for entry in (section, subsection, next_section)] == [
				("Main Section", 1), ("Group Work", 2), ("Next Section", 4)]


#============================================
def test_pdf_batch_failure_preserves_existing_destinations(tmp_path: pathlib.Path) -> None:
	"""A failed staged conversion leaves every previously published classroom PDF intact."""
	inputs = tuple(tmp_path / f"{name}.odp" for name in ("alpha", "beta"))
	outputs = tuple(tmp_path / "output" / "pdf" / f"{path.stem}.pdf" for path in inputs)
	for input_path, output_path in zip(inputs, outputs, strict=True):
		input_path.write_bytes(b"odp")
		output_path.parent.mkdir(parents=True, exist_ok=True)
		output_path.write_bytes(f"old-{input_path.stem}".encode("ascii"))
	with mock.patch.object(slide_lib.native_export.slide_lib.libreoffice, "convert_files",
			side_effect=slide_lib.native_export.slide_lib.libreoffice.LibreOfficeError("conversion failed")):
		with pytest.raises(slide_lib.native_export.slide_lib.libreoffice.LibreOfficeError):
			slide_lib.native_export.convert_odps_to_pdfs(inputs, outputs, tmp_path)
	assert tuple(path.read_bytes() for path in outputs) == (b"old-alpha", b"old-beta")


#============================================
def test_input_boundary_rejects_wrong_suffix_and_repository_escape(tmp_path: pathlib.Path) -> None:
	"""Source selection admits only repository-local Djot files."""
	markdown_path = tmp_path / "deck.md"
	markdown_path.write_text("# Not a deck\n", encoding="utf-8")
	with pytest.raises(slide_lib.native_export.PresentationInputError,
			match="use the .djot extension"):
		slide_lib.native_export.validate_input(str(markdown_path), tmp_path)
	repository = tmp_path / "repository"
	repository.mkdir()
	djot_path = write_deck(tmp_path, "=== layout: blank\n")
	with pytest.raises(slide_lib.native_export.PresentationInputError,
			match="inside this repository"):
		slide_lib.native_export.validate_input(str(djot_path), repository)
