#!/usr/bin/env python3
"""Inventory active BIOL 301 image placements and make local artwork contact sheets."""

# Standard Library
import io
import csv
import argparse
import pathlib
import subprocess

# PIP3 modules
import lxml.etree
import PIL.Image
import PIL.ImageDraw
import PIL.ImageFont
import PIL.ImageOps

# Local Modules
import slide_lib.svg_images
import slide_lib.djot_parser
import slide_lib.djot_sources
import slide_lib.native_model
import slide_lib.artwork_sources
import slide_lib.layout_source_facts


FIELDS = ("group", "deck", "slide_id", "source_slide", "visible_slide", "hidden",
	"layout", "slide_source_line", "source_djot", "image_line", "image_on_slide", "slot",
	"overlay_source_lines", "reference", "asset", "sha256", "gif_fallback", "review_id",
	"evidence_origins", "evidence_licenses", "asset_problem", "evidence_components")
COLUMNS, ROWS = 4, 4
CARD_WIDTH, CARD_HEIGHT = 320, 246
THUMBNAIL = (CARD_WIDTH - 18, CARD_HEIGHT - 57)


#============================================
def deck_paths(course: pathlib.Path) -> list[pathlib.Path]:
	"""Use the lecture directory master discovery plus the ten writing masters."""
	lectures = sorted(course.glob("LECT[0-9][0-9]/djot/*.djot"))
	decks = slide_lib.djot_sources.root_sources(lectures)
	return decks + slide_lib.artwork_sources.writing_decks(course)


#============================================
def svg_asset_problem(root: pathlib.Path, asset: str) -> str:
	"""Check course artwork without rendering and report the validation error in the inventory."""
	try:
		blob = (root / asset).read_bytes()
		slide_lib.svg_images.dimensions_blob(blob, asset, image_free=True)
	except (OSError, ValueError, lxml.etree.XMLSyntaxError) as error:
		return str(error)
	return ""


#============================================
def deck_rows(path: pathlib.Path, digests: dict[pathlib.Path, tuple[str, str]],
		evidence: dict[str, list[slide_lib.artwork_sources.Evidence]],
		svg_problems: dict[str, str]) -> list[dict]:
	"""Record both authored positions and visible ranks in the expanded deck."""
	deck = slide_lib.djot_parser.parse_deck(path, expand_course_links=False)
	group = path.parent.parent.name
	deck_id = slide_lib.artwork_sources.deck_id(path.stem)
	rows = []
	visible = 0
	for number, slide in enumerate(deck.slides, 1):
		visible += not slide.hidden
		regions = [("global", slide.blocks)] + [(cell.name, cell.blocks) for cell in slide.cells]
		blocks = [(block, slot or "global") for slot, region in regions
			for block in slide_lib.layout_source_facts.descendant_blocks(region)]
		images = [(block, slot) for block, slot in blocks
			if isinstance(block, slide_lib.native_model.Image)]
		images.sort(key=lambda item: item[0].location.line)
		slide_id = f"{deck_id}:{number}"
		for index, (image, slot) in enumerate(images, 1):
			asset, fallback, digest, problem = slide_lib.artwork_sources.resolve_image(deck, image, digests)
			if not problem and asset.lower().endswith(".svg"):
				if asset not in svg_problems:
					svg_problems[asset] = svg_asset_problem(deck.repo_root, asset)
				problem = svg_problems[asset]
			credits = evidence.get(digest, [])
			# The native big-image layout attaches every overlay in this slot to its single image.
			overlays = [str(block.location.line) for block, block_slot in blocks if block_slot == slot
				and isinstance(block, (slide_lib.native_model.ImageArrow, slide_lib.native_model.ImageOutline))]
			rows.append(dict(group=group, deck=deck.path.relative_to(deck.repo_root),
				slide_id=slide_id, source_slide=number, visible_slide="" if slide.hidden else visible,
				hidden=str(slide.hidden).lower(), layout=slide.layout_class,
				slide_source_line=slide.location.line,
				source_djot=image.location.path.relative_to(deck.repo_root),
				image_line=image.location.line, image_on_slide=index, slot=slot,
				overlay_source_lines=", ".join(overlays), reference=image.source, asset=asset,
				sha256=digest, gif_fallback=str(fallback).lower(),
				review_id=f"{group}-{digest[:8]}" if digest else "",
				evidence_components=len(credits),
				evidence_origins=", ".join(sorted({row.origin for row in credits})),
				evidence_licenses=", ".join(sorted({row.license for row in credits})), asset_problem=problem))
	return rows


#============================================
def preview(path: pathlib.Path) -> tuple[PIL.Image.Image, str]:
	"""Render vectors with librsvg and use the middle frame of animated raster sources."""
	if path.suffix.lower() == ".svg":
		width, height = map(str, THUMBNAIL)
		command = ["rsvg-convert", "--keep-aspect-ratio", "--width", width, "--height", height, str(path)]
		result = subprocess.run(command, capture_output=True, check=True)
		source = io.BytesIO(result.stdout)
	else:
		source = path
	with PIL.Image.open(source) as artwork:
		frames = getattr(artwork, "n_frames", 1)
		artwork.seek(frames // 2)
		image = PIL.ImageOps.exif_transpose(artwork).convert("RGBA")
	image.thumbnail(THUMBNAIL, PIL.Image.Resampling.LANCZOS)
	frame_label = f" | frame {frames // 2 + 1}/{frames}" if frames > 1 else ""
	return image, frame_label


#============================================
def draw_card(sheet: PIL.Image.Image, draw: PIL.ImageDraw.ImageDraw, start: tuple[int, int],
		placement: dict, root: pathlib.Path, font: PIL.ImageFont.FreeTypeFont) -> None:
	"""Label a visual with the digest lookup key, original stem, and first placement."""
	x, y = start
	right, bottom = x + CARD_WIDTH - 4, y + CARD_HEIGHT - 4
	draw.rectangle((x, y, right, bottom), fill="white", outline="#d2d6df")
	path = root / placement["asset"]
	image, frame_label = preview(path)
	position = (x + (CARD_WIDTH - image.width) // 2, y + (THUMBNAIL[1] - image.height) // 2 + 5)
	sheet.paste(image.convert("RGB"), position, image.getchannel("A"))
	draw.text((x + 8, bottom - 43), placement["review_id"], font=font, fill="#182535")
	stem = path.stem
	if font.getlength(stem) > CARD_WIDTH - 22:
		for index in range(len(stem), 0, -1):
			stem = f"{path.stem[:index]} ..."
			if font.getlength(stem) <= CARD_WIDTH - 22:
				break
	draw.text((x + 8, bottom - 29), stem, font=font, fill="#182535")
	reference = f'{placement["slide_id"]} | {path.suffix[1:].upper()}{frame_label}'
	draw.text((x + 8, bottom - 15), reference, font=font, fill="#435269")


#============================================
def contact_sheets(root: pathlib.Path, group: str, placements: list[dict]) -> None:
	"""Group byte-identical files once per lecture, in first-placement order."""
	folder = root / "_temp/inventory" / group
	folder.mkdir(parents=True, exist_ok=True)
	examples = {}
	for placement in placements:
		if not placement["asset_problem"]:
			review_id = placement["review_id"]
			first = examples.setdefault(review_id, placement)
			if first["sha256"] != placement["sha256"]:
				raise ValueError(f"Review ID collision: {review_id}")
	artwork = list(examples.values())
	font_path = root / "assets/fonts/atkinson_hyperlegible_next/AtkinsonHyperlegibleNext-Regular.ttf"
	font = PIL.ImageFont.truetype(str(font_path), 13)
	title_font = PIL.ImageFont.truetype(str(font_path), 19)
	sheet_files = set()
	capacity = COLUMNS * ROWS
	for start in range(0, len(artwork), capacity):
		sheet = PIL.Image.new("RGB", (CARD_WIDTH * COLUMNS + 12, CARD_HEIGHT * ROWS + 44), "#edf0f4")
		draw = PIL.ImageDraw.Draw(sheet)
		number = start // capacity + 1
		end = min(start + capacity, len(artwork))
		draw.text((8, 6), f"{group}   |   Artwork {start + 1}-{end} of {len(artwork)}",
			font=title_font, fill="#182535")
		for index, placement in enumerate(artwork[start:end]):
			x, y = 8 + (index % COLUMNS) * CARD_WIDTH, 36 + (index // COLUMNS) * CARD_HEIGHT
			draw_card(sheet, draw, (x, y), placement, root, font)
		sheet_file = folder / f"sheet-{number:02d}.jpg"
		sheet.save(sheet_file, quality=91)
		sheet_files.add(sheet_file)
	for stale in sorted(set(folder.glob("sheet-*.jpg")) - sheet_files):
		stale.unlink()
	print(f"{group}: {len(placements)} placements, {len(artwork)} unique images, {len(sheet_files)} sheets")


#============================================
def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("groups", nargs="*", metavar="GROUP",
		help="render sheets for these groups after refreshing the full TSV (default: all)")
	args = parser.parse_args()
	root = slide_lib.djot_sources.repository_root()
	course = root / "biol301"
	evidence = slide_lib.artwork_sources.read_evidence(course / "artwork_evidence.tsv")
	digests = {}
	svg_problems = {}
	decks = deck_paths(course)
	by_group = {path.parent.parent.name: [] for path in decks}
	for path in decks:
		by_group[path.parent.parent.name].extend(deck_rows(path, digests, evidence, svg_problems))
	if unknown := set(args.groups) - by_group.keys():
		raise ValueError(f"Unknown review groups: {', '.join(sorted(unknown))}")
	output = root / "docs/active_plans/audits/biol301_artwork.tsv"
	staging = root / "_temp/inventory"
	staging.mkdir(parents=True, exist_ok=True)
	pending = staging / "biol301_artwork.tsv"
	with pending.open("w", encoding="ascii", newline="") as outfile:
		writer = csv.DictWriter(outfile, fieldnames=FIELDS, delimiter="\t", lineterminator="\n")
		writer.writeheader()
		for placements in by_group.values():
			writer.writerows(placements)
	pending.replace(output)
	count = sum(len(placements) for placements in by_group.values())
	print(f"{len(decks)} decks and {count} image placements. Wrote {output.relative_to(root)}")
	for group in args.groups or by_group:
		contact_sheets(root, group, by_group[group])


if __name__ == "__main__":
	main()
