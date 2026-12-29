"""Public-boundary tests for direct sibling presentation export."""

# Standard Library
import io
import pathlib
import zipfile
from unittest import mock

# PIP3 Modules
import PIL.Image
import pypdf
import pytest

# Local Modules
import slide_lib.native_export
import slide_lib.odf_package
import slide_lib.odp_export


def test_video_review_pdf_staging(tmp_path: pathlib.Path) -> None:
	"""Only a review master with a selection file needs a second PDF pass."""
	deck = tmp_path / "prototype/video_reviews/sample.djot"
	deck.parent.mkdir(parents=True)
	assert slide_lib.native_export.pdf_export_path(tmp_path, deck) == tmp_path / "output/pdf/sample.pdf"
	deck.with_suffix(".json").write_text("[]", encoding="utf-8")
	assert slide_lib.native_export.pdf_export_path(tmp_path, deck) == tmp_path / "_temp/video_reviews/sample.pdf"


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
def test_native_odp_generates_a_playable_gif_from_the_webp_source(tmp_path: pathlib.Path) -> None:
	"""Both slides build from one asset, and the fallback preserves motion and alpha."""
	start = PIL.Image.new("RGBA", (24, 16), (0, 0, 0, 0))
	flash = start.copy()
	end = start.copy()
	start.paste((0, 0, 255, 160), (2, 2, 8, 8))
	flash.paste((255, 160, 0, 255), (8, 2, 14, 8))
	end.paste((255, 0, 0, 160), (14, 2, 20, 8))
	webp = tmp_path / "motion.animated.webp"
	start.save(webp, save_all=True, append_images=[flash, end], duration=[94, 1, 173], loop=2, lossless=True)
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
		assert animation.format == "GIF" and animation.n_frames == 3
		assert animation.info["loop"] == 2
		# Keep the 1 ms accent visible without pushing back the end of the loop.
		for index, (image, delay) in enumerate(((start, 90), (flash, 10), (end, 170))):
			animation.seek(index)
			assert animation.convert("RGBA").getchannel("A").getbbox() == image.getbbox()
			assert animation.info["duration"] == delay
	original_odp = odp.read_bytes()

	def inspect_conversion(input_paths: tuple[pathlib.Path, ...], output_directory: pathlib.Path,
			output_format: str) -> tuple[pathlib.Path, ...]:
		staged_input, = input_paths
		with zipfile.ZipFile(staged_input) as archive:
			root = slide_lib.odf_package.parse_xml(archive.read("content.xml"), "content.xml")
			first, fallback = root.findall(".//draw:page//draw:image", ODF_NAMESPACES)
			frame_bytes = archive.read(first.attrib[href])
			assert archive.read(fallback.attrib[href]) == gif
		with PIL.Image.open(io.BytesIO(frame_bytes)) as frame:
			assert frame.format == "WEBP" and frame.n_frames == 1
			assert frame.mode == "RGBA"
			assert frame.size == start.size
			assert frame.getchannel("A").getbbox() == start.getbbox()
			assert frame.getpixel((4, 4)) == start.getpixel((4, 4))
		converted = output_directory / f"{staged_input.stem}.{output_format}"
		converted.touch()
		return (converted,)
	with mock.patch.object(slide_lib.native_export.slide_lib.libreoffice, "convert_files",
			side_effect=inspect_conversion):
		slide_lib.native_export.convert_odp_to_pdf(odp, tmp_path / "deck.pdf", tmp_path)
	assert odp.read_bytes() == original_odp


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
def test_public_pdf_export_bookmarks_only_visible_sections_and_subsections(tmp_path: pathlib.Path) -> None:
	"""The exported PDF replaces slide names with bookmarks to visible dividers."""
	source = write_deck(tmp_path, "=== layout: title-only\n\n# Overview\n\n"
		"=== layout: section\n\n# *Main Section*\n\n"
		"=== layout: subsection\n\nhidden: true\n\n# Hidden Divider\n\n"
		"=== layout: subsection\n\n# Group Work\n\n"
		"=== layout: subsubsection\n\n# Extra Detail\n\n"
		"=== layout: section\n\n# Next Section\n")

	def convert_files(input_paths: tuple[pathlib.Path, ...], output_directory: pathlib.Path,
			output_format: str) -> tuple[pathlib.Path, ...]:
		converted = output_directory / f"{input_paths[0].stem}.pdf"
		writer = pypdf.PdfWriter()
		for index in range(5):
			writer.add_blank_page(width=800, height=500)
			writer.add_outline_item(title=f"slide-{index + 1}", page_number=index)
		writer.write(converted)
		return (converted,)
	with mock.patch.object(slide_lib.native_export, "find_repo_root", return_value=tmp_path), \
			mock.patch.object(slide_lib.native_export.slide_lib.libreoffice, "convert_files",
				side_effect=convert_files):
		result = slide_lib.native_export.export_deck(str(source), "pdf")
	outputs = result.output_paths()
	assert outputs["odp"].is_file() and outputs["pdf"].is_file()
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
	source = write_deck(tmp_path, "=== layout: title-only\n\n# Batch conversion\n")
	deck = slide_lib.native_export.parse_deck(source)
	slide_lib.native_export.render_native_odp(deck, inputs[0])
	inputs[1].write_bytes(inputs[0].read_bytes())
	outputs[0].parent.mkdir(parents=True)
	for input_path, output_path in zip(inputs, outputs, strict=True):
		output_path.write_bytes(f"old-{input_path.stem}".encode("ascii"))

	def fail_second_conversion(input_paths: tuple[pathlib.Path, ...], output_directory: pathlib.Path,
			output_format: str) -> tuple[pathlib.Path, ...]:
		(output_directory / f"{input_paths[0].stem}.{output_format}").write_bytes(b"new-alpha")
		raise slide_lib.native_export.slide_lib.libreoffice.LibreOfficeError("conversion failed")

	with mock.patch.object(slide_lib.native_export.slide_lib.libreoffice, "convert_files",
			side_effect=fail_second_conversion):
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
