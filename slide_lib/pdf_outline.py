"""Write source section bookmarks without regenerating PDF slide content."""

import pathlib

import pypdf
import pypdf.errors
import pypdf.generic

import slide_lib.layout_model
import slide_lib.libreoffice


#============================================
def write_outline(source: pathlib.Path, destination: pathlib.Path,
		deck: slide_lib.layout_model.LayoutDeck) -> None:
	"""Replace Impress bookmarks with the visible Djot section hierarchy."""
	visible = tuple(slide for slide in deck.slides if not slide.hidden)
	try:
		reader = pypdf.PdfReader(source)
		writer = pypdf.PdfWriter(clone_from=reader)
		writer.pdf_header = reader.pdf_header
		if len(writer.pages) != len(visible):
			raise slide_lib.libreoffice.LibreOfficeError(
				f"PDF page count does not match the visible slides in {source.name}")
		writer.root_object.pop(pypdf.generic.NameObject("/Outlines"), None)
		section = None
		for page_number, slide in enumerate(visible):
			layout = slide.layout.layout_name
			if layout == "section" and slide.title:
				section = writer.add_outline_item(title=slide.title, page_number=page_number)
			elif layout == "subsection" and slide.title:
				writer.add_outline_item(title=slide.title, page_number=page_number, parent=section)
		writer.compress_identical_objects()
		writer.write(destination)
	except (OSError, pypdf.errors.PyPdfError) as exc:
		raise slide_lib.libreoffice.LibreOfficeError(
			f"Could not write section bookmarks for {source.name}: {exc}") from exc
