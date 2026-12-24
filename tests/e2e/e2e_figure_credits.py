#!/usr/bin/env python3
"""Check that the figure-credit CLI publishes only reviewed, visible credits."""

# Standard Library
import csv
import sys
import hashlib
import pathlib
import tempfile
import subprocess


#============================================
def main() -> None:
	"""Keep hidden credits, unresolved composite credits, and private notes local."""
	root = pathlib.Path(__file__).resolve().parents[2]
	scratch = root / "_temp"
	scratch.mkdir(exist_ok=True)
	with tempfile.TemporaryDirectory(prefix="figure_credits_", dir=scratch) as directory:
		workspace = pathlib.Path(directory)
		course = workspace / "biol399"
		djot = course / "LECT08/djot"
		assets = djot / "assets"
		assets.mkdir(parents=True)
		deck = djot / "lect08b-example.djot"
		alt_text = "Private slide metadata"
		deck.write_text("=== layout: gallery\n\n# Example\n\n@gallery\n\n"
			f"![{alt_text}](assets/published.svg)\n\n"
			"![Composite](assets/composite.svg)\n\n=== include: hidden.djot\nhidden: true\n",
			encoding="utf-8")
		(djot / "hidden.djot").write_text("=== layout: gallery\n\n# Hidden\n\n@gallery\n\n"
			"![Hidden](assets/hidden.svg)\n", encoding="utf-8")
		for name in ("published", "composite", "hidden"):
			(assets / f"{name}.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" '
				f'viewBox="0 0 2 2"><title>{name}</title><circle cx="1" cy="1" r="1"/></svg>\n',
				encoding="utf-8")

		private_source = "file:///private/course-artwork/source.xcf"
		private_changes = "_temp/private-figure-work/production.xcf"
		review_notes = "Private review notes"
		evidence = course / "artwork_evidence.tsv"
		with evidence.open("w", encoding="utf-8", newline="") as handle:
			writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
			writer.writerow(("sha256", "asset", "component", "origin", "creator", "title", "source",
				"license", "changes", "evidence", "action"))
			for name, component, title, changes, action in (
				("published", "", "Reviewed figure", private_changes, "retain"),
				("hidden", "", "Hidden figure", "", "retain"),
				("composite", "background", "Retained component", "", "retain"),
				("composite", "inset", "Held component", "", "hold"),
			):
				asset = assets / f"{name}.svg"
				digest = hashlib.sha256(asset.read_bytes()).hexdigest()
				writer.writerow((digest, asset.relative_to(root).as_posix(), component, "course",
					"Course artist", title, private_source, "course", changes, review_notes, action))

		output = workspace / "credits"
		subprocess.run([sys.executable, "devel/figure_credits.py", "-c", str(course.relative_to(root)),
			"--output", str(output)], cwd=root, check=True)
		approved_credit = "Reviewed figure by Course artist"
		for report in (output / f"{deck.stem}.md", output / "biol399_image_credits.html"):
			public = report.read_text(encoding="utf-8")
			assert approved_credit in public, f"{report.name} is missing the original course credit"
			for text in ("Hidden figure", "Retained component", "Held component", private_source,
					private_changes, review_notes, alt_text):
				assert text not in public, f"{report.name} disclosed {text!r}"
	print("PASS. Markdown and HTML credits omit hidden, unresolved, and private material.")


if __name__ == "__main__":
	main()
