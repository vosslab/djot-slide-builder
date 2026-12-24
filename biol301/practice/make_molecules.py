#!/usr/bin/env python3
"""Build the BIOL 301 still-frame study sheet and offline animation player."""

# Standard Library
import shutil
import pathlib
import zipfile
import argparse

# PIP3 modules
import reportlab.lib.utils
import reportlab.lib.colors
import reportlab.pdfgen.canvas
import reportlab.pdfbase.pdfmetrics


OUTPUT_NAME = 'biol301_molecules'
INK = reportlab.lib.colors.HexColor('#202f32')
TEAL = reportlab.lib.colors.HexColor('#39766f')
MUTED = reportlab.lib.colors.HexColor('#536466')
RULE = reportlab.lib.colors.HexColor('#cbd8d5')

CLIP_DIRS = {
	'1BKV': 'quaternary/1BKV',
	'2HHB': 'quaternary/2HHB',
	'1AOI': 'showcase/1AOI',
	'1BNA': 'showcase/1BNA',
	'1CRN': 'showcase/1CRN',
	'1EHZ': 'showcase/1EHZ',
	'1GFL': 'showcase/1GFL',
	'1LYZ': 'showcase/1LYZ',
	'1MBN': 'showcase/1MBN',
	'1TIM': 'showcase/1TIM',
	'1UBQ': 'showcase/1UBQ',
	'3PTB': 'showcase/3PTB',
}

# Each study row lists its heading, stills (PDB ID, frame number, caption), prompt, and note.
STUDY_ROWS = (
	(
		'04E  |  Protein assemblies',
		(('2HHB', 40, 'Human deoxyhemoglobin'), ('1BKV', 120, 'Collagen-like peptide')),
		('Which protein looks compact?', 'Which forms a long, narrow rope?'),
		('Four chains at left, three at right. Scales differ.',),
	),
	(
		'05C  |  Paired DNA bases',
		(('1BNA', 40, 'Highlight near one end'), ('1BNA', 120, 'Highlight near the other end')),
		(
			'Trace the two strands. How do', 'they wind? In color, does the',
			'pink band touch one strand or', 'both?',
		),
		('The band can tint adjacent pairs.',),
	),
	(
		'18D  |  DNA packaging in a nucleosome',
		(('1AOI', 0, 'Face view'), ('1AOI', 80, 'Edge view')),
		(
			'Find the two ridged strands in', 'the edge view. Does the DNA run',
			'around the core or through its', 'center?',
		),
		('Both gold and orange strands belong to one helix.',),
	),
	(
		'21B  |  Green fluorescent protein',
		(('1GFL', 0, 'Outside of the barrel'), ('1GFL', 80, 'Transparent reveal')),
		(
			'In the pale view, find the short', 'dark pink segment. Is it inside',
			'or on the surface of the barrel?',
		),
		('Transparency reveals residues 65-67.',),
	),
	(
		'21C  |  Folded tRNA',
		(('1EHZ', 0, 'View A'), ('1EHZ', 40, 'View B')),
		(
			'How many arms extend from the', 'bend? Find the pink anticodon',
			'and gold 3\u2032 CCA end. Where are', 'they in each view?',
		),
		('Yeast phenylalanine tRNA. The alanine', 'example uses a different tRNA.'),
	),
	(
		'25B  |  Ubiquitin',
		(('1UBQ', 20, 'Early sequence trace'), ('1UBQ', 80, 'Extended sequence trace')),
		(
			'Track the small projecting tail.', 'Where does it meet the bulky',
			'part in each view? The tail is', 'gold when printed in color.',
		),
		('Overlay changes. No reaction is shown.',),
	),
)


#============================================
def draw_text(
	page: reportlab.pdfgen.canvas.Canvas, x: float, y: float, text: str,
	font: str = 'Helvetica', size: float = 9, color: reportlab.lib.colors.Color = INK,
) -> None:
	"""Place a line of text on the study sheet."""
	page.setFillColor(color)
	page.setFont(font, size)
	page.drawString(x, y, text)


#============================================
def draw_link(
	page: reportlab.pdfgen.canvas.Canvas, x: float, y: float, label: str, url: str, size: float = 8,
) -> float:
	"""Place a clickable label and return its width."""
	draw_text(page, x, y, label, 'Helvetica', size, TEAL)
	width = reportlab.pdfbase.pdfmetrics.stringWidth(label, 'Helvetica', size)
	page.linkURL(url, (x, y - 2, x + width, y + size + 1), relative=0)
	return width


#============================================
def draw_study_row(
	page: reportlab.pdfgen.canvas.Canvas, animator_output: pathlib.Path, top: int, heading: str,
	stills: tuple[tuple[str, int, str], ...], prompt: tuple[str, ...], note: tuple[str, ...],
) -> None:
	"""Place two original animator frames and their observation prompt."""
	page.setStrokeColor(RULE)
	page.line(36, top, 576, top)
	draw_text(page, 36, top - 19, heading, 'Times-Bold', 15)
	link_x = 400
	for pdb_id in dict.fromkeys(pdb_id for pdb_id, _, _ in stills):
		url = f'https://www.rcsb.org/structure/{pdb_id}'
		link_x += draw_link(page, link_x, top - 18, f'PDB {pdb_id}', url) + 12
	for column, (pdb_id, frame_number, caption) in enumerate(stills):
		path = animator_output / CLIP_DIRS[pdb_id] / 'frames' / f'frame_{frame_number:03}.png'
		image = reportlab.lib.utils.ImageReader(str(path))
		width, height = image.getSize()
		column_x = 36 + column * 150
		scale = min(142 / width, 137 / height)
		# Center the original frame in the 142 x 137 pt image area.
		image_width, image_height = width * scale, height * scale
		image_x = column_x + (142 - image_width) / 2
		image_y = top - 161 + (137 - image_height) / 2
		page.drawImage(image, image_x, image_y, width=image_width, height=image_height, mask='auto')
		caption_width = reportlab.pdfbase.pdfmetrics.stringWidth(caption, 'Helvetica', 8)
		draw_text(page, column_x + (142 - caption_width) / 2, top - 174, caption, 'Helvetica', 8, MUTED)
	draw_text(page, 355, top - 54, 'OBSERVE', 'Helvetica-Bold', 8, TEAL)
	for index, line in enumerate(prompt):
		draw_text(page, 355, top - 72 - index * 13, line, 'Helvetica', 10)
	for index, line in enumerate(note):
		draw_text(page, 355, top - 132 - index * 10, line, 'Helvetica-Oblique', 8, MUTED)


#============================================
def write_study_sheet(animator_output: pathlib.Path, output_dir: pathlib.Path) -> None:
	"""Write the two-page letter-size PDF with original frame and PDB credits."""
	path = output_dir / f'{OUTPUT_NAME}.pdf'
	page = reportlab.pdfgen.canvas.Canvas(
		str(path), pagesize=(612, 792), pageCompression=1, invariant=1,
	)
	page.setTitle('BIOL 301 | Molecular structures in still frames')
	for page_index in range(2):
		draw_text(page, 36, 754, 'BIOL 301   /   VISUAL STUDY SHEET', 'Helvetica-Bold', 9, TEAL)
		draw_text(page, 36, 726, 'Molecular structures in still frames', 'Times-Bold', 23)
		subtitle = 'Each structure stays fixed as the view changes. Use color to follow the highlights.'
		draw_text(page, 36, 708, subtitle, 'Helvetica', 9, MUTED)
		first_row = page_index * 3
		for index, row in enumerate(STUDY_ROWS[first_row:first_row + 3]):
			draw_study_row(page, animator_output, 690 - index * 204, *row)
		page.setStrokeColor(RULE)
		page.line(36, 69, 576, 69)
		credit = (
			'Stills selected from Twelve structures in motion | Voss Lab Protein Structure Animator 26.12'
		)
		draw_text(page, 36, 54, credit, 'Helvetica', 7.6, MUTED)
		cc_by_url = 'https://creativecommons.org/licenses/by/4.0/'
		link_x = 36 + draw_link(page, 36, 40, 'CC BY 4.0', cc_by_url, 7.6)
		label = '  |  Original PDB coordinates: '
		draw_text(page, link_x, 40, label, 'Helvetica', 7.6, MUTED)
		link_x += reportlab.pdfbase.pdfmetrics.stringWidth(label, 'Helvetica', 7.6)
		draw_link(page, link_x, 40, 'CC0 1.0', 'https://creativecommons.org/publicdomain/zero/1.0/', 7.6)
		draw_text(page, 545, 40, f'{page_index + 1} / 2', 'Helvetica', 8, MUTED)
		page.showPage()
	page.save()


#============================================
def player_sources(animator_output: pathlib.Path) -> dict[str, pathlib.Path]:
	"""Collect the originals that belong in the portable player."""
	practice_dir = pathlib.Path(__file__).resolve().parent
	fork_dir = practice_dir / 'replication_fork'
	files = {
		'index.html': practice_dir / 'molecules.html.in',
		'replication_fork.html': practice_dir / 'replication_fork.html.in',
		'replication_fork/animation.mp4': fork_dir / 'animation.mp4',
		'replication_fork/poster.webp': fork_dir / 'poster.webp',
		'replication_fork/frame_154.png': fork_dir / 'frame_154.png',
		'replication_fork/frame_208.png': fork_dir / 'frame_208.png',
	}
	for clip, source_dir in CLIP_DIRS.items():
		for name in ('animation.mp4', 'poster.webp'):
			files[f'{clip}/{name}'] = animator_output / source_dir / name
	for source in files.values():
		if not source.is_file():
			raise FileNotFoundError(f'Missing player input: {source}')
	return files


#============================================
def write_player(files: dict[str, pathlib.Path], output_dir: pathlib.Path) -> None:
	"""Copy and archive the player templates and the original portable media."""
	for relative, source in files.items():
		target = output_dir / OUTPUT_NAME / relative
		target.parent.mkdir(parents=True, exist_ok=True)
		shutil.copy2(source, target)

	# Archive the curated files so existing local extras stay out of the ZIP.
	with zipfile.ZipFile(output_dir / f'{OUTPUT_NAME}.zip', 'w') as archive:
		for relative in files:
			member = pathlib.Path(OUTPUT_NAME) / relative
			archive.write(output_dir / member, member.as_posix())


#============================================
def parse_args() -> argparse.Namespace:
	"""Parse the upstream animator and companion output paths."""
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument(
		'-a', '--animator-output', dest='animator_output', type=pathlib.Path, required=True,
		help='Protein Structure Animator output directory containing the original media and frames',
	)
	parser.add_argument(
		'-o', '--output-dir', dest='output_dir', type=pathlib.Path, required=True,
		help='Directory for the PDF, offline player, and ZIP',
	)
	return parser.parse_args()


#============================================
def main() -> None:
	"""Rebuild the course companions in the chosen output directory."""
	args = parse_args()
	files = player_sources(args.animator_output)
	args.output_dir.mkdir(parents=True, exist_ok=True)
	write_study_sheet(args.animator_output, args.output_dir)
	write_player(files, args.output_dir)


if __name__ == '__main__':
	main()
