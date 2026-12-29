"""Finish a Djot video review PDF with a visual index and linked storyboard pages."""

import argparse
import json
import math
import pathlib
import re
import sys

import pymupdf

import slide_lib.make_youtube_slide
import slide_lib.youtube_storyboard

WHITE = (1, 1, 1)
INK = (.2, .2, .2)
# Dark shades in docs/REPO_COLOR_PALETTE.md, in review order.
COLORS = ("D40000", "007A00", "003FFF", "A719DB", "B74300", "00775F", "C80085",
	"6C6C00", "076DAD", "3B7600", "CC0066", "935D00", "007576", "0067CC")


#============================================
def color(index: int) -> tuple:
	"""Keep all three headers and the index entry together."""
	return tuple(value / 255 for value in bytes.fromhex(COLORS[index % len(COLORS)]))


#============================================
def seconds(value: str) -> int:
	"""Parse elapsed minutes and seconds."""
	if not re.fullmatch(r"[0-9]+:[0-5][0-9]", value):
		raise ValueError(f"Expected M:SS, got {value}")
	minutes, rest = value.split(":")
	return int(minutes) * 60 + int(rest)


#============================================
def text(page: pymupdf.Page, x: float, y: float, label: str, size: float = 15,
		ink: tuple = INK, width: float | None = None) -> None:
	"""Fit a short single-line label inside its allotted space."""
	if width:
		size = min(size, width / pymupdf.get_text_length(label, fontname="hebo", fontsize=1))
	page.insert_text((x, y), label, fontsize=size, fontname="hebo", color=ink)


#============================================
def jump(page: pymupdf.Page, box: pymupdf.Rect, target: int) -> None:
	"""Link pages after allocating the whole document."""
	page.insert_link({"kind": pymupdf.LINK_GOTO, "from": box, "page": target, "to": pymupdf.Point(0, 0)})


#============================================
def external(page: pymupdf.Page, box: pymupdf.Rect, url: str) -> None:
	page.insert_link({"kind": pymupdf.LINK_URI, "from": box, "uri": url})


#============================================
def index_entry(page: pymupdf.Page, index: int, row: dict,
		frames: list, target: int, frame_page: int) -> None:
	"""Use an excerpt tile for screening. Never substitute an unrelated thumbnail."""
	width = (page.rect.width - 30) / 3 - 14
	x = 22 + (index % 3) * (width + 14)
	y = 73 + (index % 6 // 3) * (page.rect.height - 95) / 2
	box = pymupdf.Rect(x, y, x + width, y + width * 9 / 16)
	page.draw_rect(box, fill=INK, color=None)
	if frames:
		page.insert_image(box, stream=frames[len(frames) // 2][1])
	else:
		text(page, x + 12, y + 60, "Preview unavailable", 15, WHITE)
	text(page, x, box.y1 + 18, row["label"], width=width)
	page.draw_rect((x, box.y1 + 21, x + width, box.y1 + 40), fill=color(index), color=None)
	label = f"CHOICE  {index + 1:02}    /    {row['section']}       {row['interval']}"
	text(page, x + 6, box.y1 + 35, label, 13, WHITE, width - 79)
	text(page, x + width - 60, box.y1 + 35, "FRAMES", 12, WHITE)
	page.draw_line((x + width - 69, box.y1 + 23), (x + width - 69, box.y1 + 38), color=WHITE)
	jump(page, pymupdf.Rect(x, y, x + width, box.y1 + 20), target)
	jump(page, pymupdf.Rect(x, box.y1 + 21, x + width - 69, box.y1 + 40), target)
	jump(page, pymupdf.Rect(x + width - 69, box.y1 + 21, x + width, box.y1 + 40), frame_page)


#============================================
def contact_sheet(page: pymupdf.Page, title: str, row: dict,
		frames: list) -> None:
	"""Place clickable frames in chronological order with their approximate times."""
	width, height = page.rect.width, page.rect.height
	text(page, 20, 66, title, 22, width=width - 40)
	if not frames:
		text(page, 20, 110, "No usable timeline images. Open the excerpt from the video review.")
		return
	note = f"{row['section']}   /   {row['interval']}     Select a frame to open YouTube. Times are approximate."
	text(page, 20, 90, note, width=width - 40)
	cols = min(3, math.ceil(math.sqrt(len(frames))))
	rows = math.ceil(len(frames) / cols)
	dx, dy = (width - 34) / cols, (height - 106) / rows
	for k, (stamp, data) in enumerate(frames):
		x, y = 20 + (k % cols) * dx, 101 + (k // cols) * dy
		box = pymupdf.Rect(x, y, x + dx - 6, y + dy - 5)
		page.draw_rect(box, fill=INK, color=None)
		page.insert_image(box, stream=data)
		page.draw_rect((x, y, x + 50, y + 19), fill=INK, color=None)
		text(page, x + 5, y + 14, f"{stamp // 60}:{stamp % 60:02}", 13, WHITE)
		external(page, box, f"https://www.youtube.com/watch?v={row['video']}&t={stamp}s")


#============================================
def group(out: pymupdf.Document, source: pymupdf.Document, index: int,
		row: dict, first: int, roles: tuple) -> None:
	"""Copy each authored group and append its timeline preview."""
	size = len(roles)
	base = 2 + (size - 1) * index
	originals = [source[base + offset] for offset in range(size - 1)]
	video, guide = originals[:2]
	identifier = slide_lib.make_youtube_slide.video_id(row["video"])
	url = f"https://www.youtube.com/watch?v={identifier}"
	start, stop = map(seconds, row["interval"].split("-"))
	if url not in [link.get("uri") for link in video.get_links()]:
		raise ValueError(f"Choice {index + 1} does not match the video slide")
	starts = {f"{url}&t={start}s"}
	if start == 0:
		starts.add(url)
	if not any(link.get("uri") in starts for link in guide.get_links()):
		raise ValueError(f"Choice {index + 1} does not match the guide start")
	frames = slide_lib.youtube_storyboard.preview(identifier, start, stop)
	print(f"{identifier}: {len(frames)} preview frames", file=sys.stderr)
	# The course font exports a missing-glyph box for the microscope emoji.
	for original in originals:
		marks = original.search_for("\N{MICROSCOPE}")
		for rect in marks:
			original.add_redact_annot(rect, fill=False)
		if marks:
			original.apply_redactions(images=0, graphics=0)
	title = " ".join(video.get_text().split(url)[0].split())
	index_entry(out[1 + index // 6], index, row, frames, first, first + size - 1)
	for offset, role in enumerate(roles):
		page = out[first + offset]
		w = page.rect.width
		page.draw_rect((0, 0, w, 36), color=None, fill=color(index))
		text(page, 16, 24, f"CHOICE  {index + 1:02}    /    {offset + 1} of {size}    {role.upper()}", 16, WHITE)
		for pos, label in enumerate((*roles, "Index")):
			x = w - 82 * (size + 1 - pos)
			text(page, x, 24, label, 14, WHITE)
			if pos != offset:
				jump(page, pymupdf.Rect(x - 6, 0, x + 75, 36), first + pos if pos < size else 1 + index // 6)
		if offset == size - 1:
			contact_sheet(page, title, row, frames)
			continue
		original = originals[offset]
		page.show_pdf_page(pymupdf.Rect(0, 36, w, page.rect.height), source, original.number)
		for link in original.get_links():
			if link.get("uri", "").startswith("https://"):
				external(page, link["from"] + (0, 36, 0, 36), link["uri"])
		if offset == 0:
			box = max((pymupdf.Rect(i["bbox"]) for i in video.get_image_info()), key=lambda r: r.get_area())
			external(page, box + (0, 36, 0, 36), url)


#============================================
def build(source: pymupdf.Document, choices: list, output: pathlib.Path) -> None:
	"""Keep title and end pages intact. Add navigation only in the review copy."""
	roles = ("Video", "Review", "Frames")
	if not choices:
		raise ValueError("Expected at least one video")
	if len(source) == 3 + 3 * len(choices):
		roles = ("Video", "Review", "Lecture fit", "Frames")
	elif len(source) != 3 + 2 * len(choices):
		raise ValueError("Expected one video and one or two review slides per choice")
	w, h = source[0].rect.width, source[0].rect.height
	count = math.ceil(len(choices) / 6)
	out = pymupdf.open()
	out.insert_pdf(source, from_page=0, to_page=0)
	for number in range(count):
		page = out.new_page(width=w, height=h + 36)
		text(page, 22, 33, "Visual Index", 22, width=w - 170)
		text(page, w - 120, 33, f"INDEX   {number + 1} / {count}", 14)
		text(page, 22, 57, "Select an image for the video or FRAMES to check framing before playback.")
		text(page, 22, h + 25, "YouTube timeline previews. Check audio before class. Stop excerpts manually.", 12)
	out.insert_pdf(source, from_page=1, to_page=1)
	for _ in range(len(roles) * len(choices)):
		out.new_page(width=w, height=h + 36)
	out.insert_pdf(source, from_page=len(source) - 1, to_page=len(source) - 1)
	toc = [[1, "Title", 1], [1, "Visual index", 2], [1, "Search overview", count + 2]]
	for index, row in enumerate(choices):
		first = count + 2 + len(roles) * index
		group(out, source, index, row, first, roles)
		toc.append([1, f"{index + 1}  {row['label']}", first + 1])
	out.set_toc(toc + [[1, "THE END", len(out)]])
	output.parent.mkdir(parents=True, exist_ok=True)
	out.save(output, garbage=4, deflate=True)


#============================================
def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("source", type=pathlib.Path, help="Djot export with one or two reviews per video")
	parser.add_argument("choices", type=pathlib.Path, help="Ordered JSON list of excerpts")
	parser.add_argument("output", type=pathlib.Path, help="Separate review PDF")
	args = parser.parse_args()
	if args.output.suffix != ".pdf" or args.output.resolve() in (args.source.resolve(), args.choices.resolve()):
		parser.error("Choose a separate .pdf output")
	with pymupdf.open(args.source) as source:
		build(source, json.loads(args.choices.read_text(encoding="utf-8")), args.output)


if __name__ == "__main__":
	main()
