"""Check storyboard selection and linked PDF output without network access."""

import io
import pathlib

import PIL.Image
import pymupdf
import pytest

import slide_lib.make_video_review as review
import slide_lib.youtube_storyboard as storyboard


def test_partial_sheet_and_sparse_excerpt(monkeypatch: pytest.MonkeyPatch) -> None:
	"""Crop across sheets without repeating frames to fill nine slots."""
	board = dict(width=160, height=90, fps=.2, rows=2, columns=2,
		fragments=[dict(url="first", duration=20), dict(url="last", duration=10)])

	def sheet(url: str) -> PIL.Image.Image:
		return PIL.Image.new("RGB", (320, 180 if url == "first" else 90),
			"red" if url == "first" else "blue")

	monkeypatch.setattr(storyboard, "fetch_sheet", sheet)
	frames = storyboard.tiles(board, 6, 25)
	assert [t for t, _ in frames] == [10, 15, 20]
	assert PIL.Image.open(io.BytesIO(frames[-1][1])).getpixel((0, 0))[2] > 240


def test_review_links_and_missing_storyboard(monkeypatch: pytest.MonkeyPatch, tmp_path: pathlib.Path) -> None:
	"""Preserve the page sequence and navigation even without preview frames."""
	identifier = "YJr_Xtji5NE"
	url = f"https://www.youtube.com/watch?v={identifier}"
	source = pymupdf.open()
	image = io.BytesIO()
	PIL.Image.new("RGB", (160, 90), "red").save(image, "PNG")
	for label in ["Title", "Setup", "First", "Guide", "Second", "Guide", "THE END"]:
		page = source.new_page(width=794, height=496)
		page.insert_text((20, 40), label)
		if label in ("First", "Second"):
			page.insert_image((20, 50, 300, 210), stream=image.getvalue())
			review.external(page, pymupdf.Rect(20, 220, 300, 250), url)
		if label == "Guide":
			review.external(page, pymupdf.Rect(20, 220, 300, 250), url + "&t=10s")
	results = iter([[(10, image.getvalue()), (20, image.getvalue())], []])
	monkeypatch.setattr(storyboard, "preview", lambda *args: next(results))
	row = dict(video=identifier, section="04C", label="Staining", interval="0:10-0:21")
	dest = tmp_path / "review.pdf"
	review.build(source, [row, row], dest)
	with pymupdf.open(dest) as doc:
		assert len(doc) == 10
		assert {link["page"] for link in doc[1].get_links()} == {3, 5, 6, 8}
		times = [link["uri"] for link in doc[5].get_links() if "uri" in link]
		assert times == [url + "&t=10s", url + "&t=20s"]
		assert "No usable timeline images" in doc[8].get_text()
		assert {link["page"] for link in doc[8].get_links()} == {1, 6, 7}
	source.new_page(6, width=794, height=496).insert_text((20, 40), "Second fit")
	source.new_page(4, width=794, height=496).insert_text((20, 40), "First fit")
	results = iter([[], []])
	review.build(source, [row, row], dest)
	with pymupdf.open(dest) as doc:
		assert {link["page"] for link in doc[1].get_links()} == {3, 6, 7, 10}
		assert "Second fit" in doc[9].get_text()
		assert {link["page"] for link in doc[10].get_links()} == {1, 7, 8, 9}
