"""Render two matched electron-density views from 1FFK validation coefficients."""

import argparse
import pathlib

import gemmi
import numpy as np
import PIL.Image
import PIL.ImageDraw
import scipy.ndimage
import scipy.spatial.transform


CELL_GRID = [144, 200, 384]
GOODSELL_ROTATION = scipy.spatial.transform.Rotation.from_euler('XYZ', [18, 24, 0], degrees=True).as_matrix()
CAMERA = np.stack([GOODSELL_ROTATION[1], -GOODSELL_ROTATION[0], GOODSELL_ROTATION[2]])
CONTOUR = 0.95
STEP = 0.72  # Angstroms per voxel in the camera volume


def map_at_resolution(mtz: gemmi.Mtz, indices_and_coefficients: np.ndarray,
		inverse_d2: np.ndarray, cutoff: float) -> gemmi.FloatGrid:
	"""Keep shared measured-data/model coefficients to the stated d spacing."""
	keep = (inverse_d2 <= (1 / cutoff)**2) & np.isfinite(indices_and_coefficients[:, 3:]).all(axis=1)
	coefficients = gemmi.Mtz(with_base=True)
	coefficients.spacegroup = mtz.spacegroup
	coefficients.set_cell_for_all(mtz.cell)
	coefficients.add_dataset('1FFK validation')
	coefficients.add_column('FWT', 'F')
	coefficients.add_column('PHWT', 'P')
	coefficients.set_data(indices_and_coefficients[keep])
	print(f'{cutoff:g} Å: {int(keep.sum()):,} weighted coefficients')
	return coefficients.transform_f_phi_to_map('FWT', 'PHWT', exact_size=CELL_GRID)


def project(grid: gemmi.FloatGrid, center: np.ndarray, camera: np.ndarray,
		step: float, volume_shape: tuple) -> np.ndarray:
	"""Sample a periodic orthorhombic cell on an orthographic camera grid."""
	values = np.asarray(grid)
	voxels_per_angstrom = np.asarray(values.shape) / np.asarray(grid.unit_cell.parameters[:3])
	matrix = voxels_per_angstrom[:, None] * camera.T * step
	position = center * voxels_per_angstrom - matrix @ ((np.asarray(volume_shape) - 1) / 2)
	return scipy.ndimage.affine_transform(values, matrix, offset=position, output_shape=volume_shape,
		order=1, mode='grid-wrap', prefilter=False)


def neighbor_mask(positions: np.ndarray, center: np.ndarray, camera: np.ndarray,
		step: float, shape: tuple, radius: float) -> np.ndarray:
	"""Restrict display to this 1FFK particle where crystal neighbors approach."""
	indices = np.rint((positions - center) @ camera.T / step + (np.asarray(shape) - 1) / 2).astype(int)
	inside = ((indices >= 0) & (indices < np.asarray(shape))).all(axis=1)
	occupied = np.zeros(shape, dtype=bool)
	occupied[tuple(indices[inside].T)] = True
	return scipy.ndimage.distance_transform_edt(~occupied, sampling=step) <= radius


def shade(volume: np.ndarray, level: float, color: tuple, mask: np.ndarray | None = None,
		keep_main_surface: bool = False, return_depth: bool = False) -> PIL.Image.Image | tuple:
	"""Shade the nearest isosurface by its local density gradient."""
	inside = volume >= level
	if mask is not None:
		inside &= mask
	if keep_main_surface:
		labels, _ = scipy.ndimage.label(inside)
		component_sizes = np.bincount(labels.ravel())
		inside = labels == (int(component_sizes[1:].argmax()) + 1)
	visible = inside.any(axis=2)
	front = volume.shape[2] - 1 - inside[:, :, ::-1].argmax(axis=2)
	x, y = np.indices(front.shape)
	z = np.clip(front, 1, volume.shape[2] - 2)
	back = volume[x, y, z]
	ahead = volume[x, y, z + 1]
	weight = (back - level) / np.maximum(back - ahead, 1e-8)
	position = np.array([x, y, z + np.clip(weight, 0, 1)])
	normal = []
	for axis in np.eye(3):
		delta = axis[:, None, None] * 1.1
		slope = scipy.ndimage.map_coordinates(volume, position - delta, order=1, prefilter=False)
		slope -= scipy.ndimage.map_coordinates(volume, position + delta, order=1, prefilter=False)
		normal.append(slope)
	normal = np.array(normal)
	normal /= np.maximum(np.linalg.norm(normal, axis=0), 1e-8)
	key = np.array([-0.43, 0.50, 0.75])
	key /= np.linalg.norm(key)
	light = np.maximum(key @ normal.reshape(3, -1), 0).reshape(front.shape)
	depth = (front - front[visible].min()) / max(float(np.ptp(front[visible])), 1)
	matte = 0.35 + 0.48 * light + 0.17 * depth
	colors = np.asarray(color) * matte[:, :, None] + 25 * light[:, :, None] ** 10
	frame = np.dstack([np.clip(colors, 0, 255), visible * 255]).astype(np.uint8)
	art = PIL.Image.fromarray(frame.transpose(1, 0, 2)[::-1])
	if return_depth:
		return art, np.where(visible, position[2], -np.inf).T[::-1]
	return art


def save_with_scale(frame: PIL.Image.Image, output: pathlib.Path, step: float,
		box: tuple, bar: int = 50) -> None:
	"""Keep a shared pixel crop and a distance marker across the compared maps."""
	art = frame.crop(box)
	weight = 3
	length = round(bar / step)
	left = art.width - length - 17
	y = art.height - 13
	draw = PIL.ImageDraw.Draw(art)
	draw.line((left, y, left + length, y), width=weight, fill='#27333b')
	for x in [left, left + length]:
		draw.line((x, y - 4, x, y + 4), width=weight, fill='#27333b')
	factor = 2
	art = art.resize((art.width * factor, art.height * factor), PIL.Image.Resampling.LANCZOS)
	art.save(output, quality=90, method=6)


def main() -> None:
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument('input_dir', type=pathlib.Path, help='Directory containing the downloaded CIF files')
	parser.add_argument('output_dir', type=pathlib.Path, help='Directory for generated images')
	args = parser.parse_args()
	args.output_dir.mkdir(parents=True, exist_ok=True)
	structure = gemmi.read_structure(str(args.input_dir / '1ffk.cif.gz'))
	atoms = np.array([list(atom.pos) for chain in structure[0] for residue in chain
		for atom in residue if residue.entity_type == gemmi.EntityType.Polymer])
	center = (atoms.min(axis=0) + atoms.max(axis=0)) / 2
	block = gemmi.as_refln_blocks(gemmi.cif.read(str(args.input_dir / '1ffk-2fofc.cif.gz')))[0]
	mtz = gemmi.CifToMtz().convert_block_to_mtz(block)
	labels = mtz.column_labels()
	columns = np.asarray(mtz)[:, [labels.index(i) for i in ('H', 'K', 'L', 'FWT', 'PHWT')]]
	frequency = mtz.make_1_d2_array()
	shape = (344, 344, 328)
	mask = neighbor_mask(atoms, center, CAMERA, STEP, shape, radius=8)
	views = []
	for cutoff in (9, 5):
		grid = map_at_resolution(mtz, columns, frequency, cutoff)
		grid.normalize()
		volume = project(grid, center, CAMERA, STEP, shape)
		frame = shade(volume, CONTOUR, (131, 193, 216), mask=mask, keep_main_surface=True)
		views.append(frame)
	box = (0, 0, shape[0], shape[1])
	for cutoff, frame in zip((9, 5), views):
		save_with_scale(frame, args.output_dir / f'22b-1ffk-density-{cutoff}a.webp', STEP, box)
		print(cutoff, frame.getbbox())


if __name__ == '__main__':
	main()
