"""Run the optional Exam Formatting Tools renderer in its own checkout."""

import io
import os
import pathlib
import subprocess
import sys

import PIL.Image

import slide_lib.svg_images


# The exam renderer resolves its stylesheet from the working checkout.
CAPTURE = """
import sys
import ef_tools.html_renderer

selector, base = sys.argv[1:]
with ef_tools.html_renderer.HtmlRenderer() as renderer:
	data = renderer.render(sys.stdin.buffer.read().decode("utf-8"), {selector: None}, base)
sys.stdout.buffer.write(data[selector])
"""


#============================================
def capture(source: pathlib.Path, selector: str, output: pathlib.Path,
		checkout: pathlib.Path) -> None:
	"""Capture one element of trusted BPQ HTML and preserve existing artwork."""
	if output.exists():
		raise ValueError(f"{output} already exists. Choose a new file for review.")
	if output.suffix not in (".svg", ".webp"):
		raise ValueError("Choose an .svg or .webp destination.")
	if not (checkout / "ef_tools/html_renderer.py").is_file():
		raise ValueError(f"Exam Formatting Tools missing at {checkout}. Specify --exam-tools.")
	scratch = pathlib.Path("_temp").resolve()
	scratch.mkdir(exist_ok=True)
	command = [sys.executable, "-c", CAPTURE, selector, source.resolve().as_uri()]
	result = subprocess.run(command, cwd=checkout, input=source.read_bytes(),
		env=dict(os.environ, TMPDIR=str(scratch)), stdout=subprocess.PIPE, timeout=120, check=True)
	blob = result.stdout
	if blob.startswith(b"\x89PNG"):
		if output.suffix != ".webp":
			raise ValueError("Renderer returned raster artwork. Choose .webp for this figure.")
		with PIL.Image.open(io.BytesIO(blob)) as image:
			buffer = io.BytesIO()
			image.save(buffer, format="WEBP", quality=90)
			blob = buffer.getvalue()
	else:
		if output.suffix != ".svg":
			raise ValueError("Renderer returned vector artwork. Choose .svg for this figure.")
		slide_lib.svg_images.dimensions_blob(blob, str(output))
	with output.open("xb") as handle:
		handle.write(blob)
