"""Launch Concept Map Maker for the BIOL 301 worked examples."""

import pathlib
import subprocess
import sys

import slide_lib.djot_sources


#============================================
def build_maps(cmm: pathlib.Path, output_format: str = "pdf") -> int:
	"""Pass course paths and export choices to CMM's batch command."""
	root = slide_lib.djot_sources.repository_root()
	maps = root / "biol301/WRITING_ASSIGN/old/abstracts/concept_maps/maps"
	renderer = cmm / "devel/render_concept_maps.py"
	if not renderer.is_file():
		raise ValueError(f"Missing {renderer}. Use --cmm to select a checkout with batch export.")
	command = [sys.executable, str(renderer), str(maps), "--worked-examples",
		"--output", str(root / "output/concept_maps"), "--format", output_format]
	return subprocess.run(command, cwd=cmm, check=False).returncode
