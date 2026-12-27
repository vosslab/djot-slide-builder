"""Plot a slice of deposited measured 1FFK diffraction amplitudes."""

import argparse
import pathlib

import gemmi
import numpy as np
import PIL.Image
import PIL.ImageDraw


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument('input_dir', type=pathlib.Path, help='Directory containing 1ffk-sf.cif.gz')
	parser.add_argument('output_dir', type=pathlib.Path, help='Directory for generated images')
	args = parser.parse_args()
	args.output_dir.mkdir(parents=True, exist_ok=True)
	block = gemmi.as_refln_blocks(gemmi.cif.read(str(args.input_dir / '1ffk-sf.cif.gz')))[0]
	indices = block.make_miller_array()
	amplitudes = block.make_float_array('F_meas_au')
	a, b, *_ = block.cell.parameters
	if not np.allclose(block.cell.parameters[3:], 90):
		raise ValueError('Expected an orthorhombic cell')
	x = indices[:, 0] / a
	y = indices[:, 1] / b
	limit = 0.24  # Å^-1, outermost displayed spatial frequency
	valid = (indices[:, 2] == 0) & (np.hypot(x, y) <= limit) & (amplitudes > 0)
	value = np.log1p(amplitudes[valid] ** 2)
	value = np.clip((value - np.percentile(value, 4)) / np.ptp(np.percentile(value, [4, 97])), 0, 1)
	if len(value) <= 1000:
		raise ValueError('Expected more than 1000 observed reflections')
	print(f'{len(value):,} unique observed hk0 entries; displayed with 222 diffraction symmetry')
	size = 1024
	center = size // 2
	pixels_per_unit = (center - 63) / limit
	image = PIL.Image.new('RGB', (size, size), '#101b2a')
	draw = PIL.ImageDraw.Draw(image)
	for x_prime, y_prime, brightness in zip(x[valid], y[valid], value):
		intensity = np.array([49, 73, 94]) + brightness * np.array([191, 176, 156])
		rad = 0.95 + 1.66 * brightness
		for signed_x in {-x_prime, x_prime}:
			for signed_y in {-y_prime, y_prime}:
				px = center + signed_x * pixels_per_unit
				py = center - signed_y * pixels_per_unit
				draw.ellipse((px - rad, py - rad, px + rad, py + rad), fill=tuple(int(v) for v in intensity))
	left, bottom = 65, size - 55
	end = left + 0.05 * pixels_per_unit
	draw.line((left, bottom, end, bottom), fill='#e3ebf3', width=5)
	for tick in [left, end]:
		draw.line((tick, bottom - 8, tick, bottom + 8), fill='#e3ebf3', width=5)
	image.resize((800, 800), PIL.Image.Resampling.LANCZOS).save(
		args.output_dir / '22b-1ffk-measured-reflections.webp', lossless=True, method=6)


if __name__ == '__main__':
	main()
