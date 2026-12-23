"""Make smooth teaching views of the two subunits in the 7K00 coordinate model."""

import argparse
import pathlib

import gemmi
import numpy as np
import PIL.Image
import scipy.ndimage

import render_maps


STEP = 0.90
SHAPE = (380, 400, 288)
SCALE_ANGSTROMS = 50
SURFACE_LEVEL = 0.30
SMOOTHING_SIGMA = 7.5  # Å; Gaussian response approximately halves at 1/40 per Å


def select_atoms(path: pathlib.Path) -> list:
	"""Read the deposited entity annotations, keeping ribosomal RNA and proteins."""
	structure = gemmi.read_structure(str(path))
	block = gemmi.cif.read(str(path)).sole_block()
	entities = {row[0]: row[1].strip("'\"") for row in block.find('_entity.', ['id', 'pdbx_description'])}
	by_subunit = [[], []]
	for chain in structure[0]:
		for residue in chain:
			name = entities[residue.entity_id]
			if name == '16S rRNA' or name.startswith('30S ribosomal protein'):
				by_subunit[0].extend(list(atom.pos) for atom in residue if not atom.element.is_hydrogen)
			elif name in ('23S rRNA', '5S rRNA') or name.startswith('50S ribosomal protein'):
				by_subunit[1].extend(list(atom.pos) for atom in residue if not atom.element.is_hydrogen)
	return [np.asarray(points) for points in by_subunit]


def basis_for_subunits(small: np.ndarray, large: np.ndarray) -> np.ndarray:
	vertical = small.mean(axis=0) - large.mean(axis=0)
	vertical /= np.linalg.norm(vertical)
	trial = np.array([0.89, -0.07, -0.44])
	forward = trial - (trial @ vertical) * vertical
	forward /= np.linalg.norm(forward)
	right = np.cross(vertical, forward)
	return np.stack([right, vertical, forward])


def coarse_shape(atoms: np.ndarray, basis: np.ndarray, center: np.ndarray, shift: tuple) -> np.ndarray:
	position = (atoms - center) @ basis.T + shift
	indices = np.rint(position / STEP + (np.asarray(SHAPE) - 1) / 2).astype(int)
	if not ((indices >= 0) & (indices < np.asarray(SHAPE))).all():
		raise ValueError('Camera volume clips modeled atoms')
	occupied = np.zeros(SHAPE, dtype=bool)
	occupied[tuple(indices.T)] = True
	occupancy = scipy.ndimage.distance_transform_edt(~occupied) <= 3.2 / STEP
	return scipy.ndimage.gaussian_filter(occupancy.astype(np.float32), SMOOTHING_SIGMA / STEP)


def render_state(small: np.ndarray, large: np.ndarray, basis: np.ndarray, shifts: tuple) -> PIL.Image.Image:
	center = (small.mean(axis=0) + large.mean(axis=0)) / 2
	coarse = [coarse_shape(points, basis, center, shift) for points, shift in zip((small, large), shifts)]
	blue, depth_blue = render_maps.shade(coarse[0], SURFACE_LEVEL, (94, 174, 205), return_depth=True)
	gold, depth_gold = render_maps.shade(coarse[1], SURFACE_LEVEL, (236, 161, 89), return_depth=True)
	result = np.where((depth_blue > depth_gold)[:, :, None], np.asarray(blue), np.asarray(gold))
	return PIL.Image.fromarray(result)


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument('input_dir', type=pathlib.Path, help='Directory containing 7k00.cif.gz')
	parser.add_argument('output_dir', type=pathlib.Path, help='Directory for generated images')
	args = parser.parse_args()
	args.output_dir.mkdir(parents=True, exist_ok=True)
	small, large = select_atoms(args.input_dir / '7k00.cif.gz')
	print(f'7K00 polymer atoms: {len(small):,} 30S and {len(large):,} 50S')
	basis = basis_for_subunits(small, large)
	print(f'Camera basis:\n{basis}')
	frames = {
		'assembled': render_state(small, large, basis, ((0, 0, 0), (0, 0, 0))),
		'separated': render_state(small, large, basis, ((-45, 25, 0), (43, -25, 0))),
	}
	for name, frame in frames.items():
		print(name, frame.getbbox())
		left, top, right, bottom = frame.getbbox()
		box = (left - 8, top - 8, right + 8, bottom + 27)
		render_maps.save_with_scale(frame, args.output_dir / f'22b-7k00-coarse-{name}.webp',
			STEP, box, SCALE_ANGSTROMS)


if __name__ == '__main__':
	main()
