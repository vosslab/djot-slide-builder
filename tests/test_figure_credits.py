"""Protect the public credit boundary for an academic course."""

import csv
import hashlib
import pathlib

import pytest

import devel.figure_credits
import slide_lib.djot_sources


def test_credits_keep_unapproved_and_local_content_private(
		tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> None:
	"""Credit reviewed, visible work without leaking hidden, held, or private material."""
	course = tmp_path / "biol399"
	djot = course / "LECT08/djot"
	assets = djot / "assets"
	assets.mkdir(parents=True)
	deck = djot / "lect08b-example.djot"
	deck.write_text("=== layout: gallery\n\n# Example\n\n@gallery\n\n"
		"![Private slide metadata](assets/published.png)\n\n"
		"![Composite](assets/composite.png)\n\n=== include: hidden.djot\nhidden: true\n", encoding="utf-8")
	(djot / "hidden.djot").write_text("=== layout: gallery\n\n# Hidden\n\n@gallery\n\n"
		"![Hidden](assets/hidden.png)\n", encoding="utf-8")
	for name in ("published", "composite", "hidden"):
		(assets / f"{name}.png").write_bytes(name.encode())
	evidence = course / "artwork_evidence.tsv"
	with evidence.open("w", encoding="utf-8", newline="") as handle:
		writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
		writer.writerow(devel.figure_credits.EVIDENCE_FIELDS)
		for name, component, title, action in (
			("published", "", "Reviewed figure", "retain"),
			("hidden", "", "Hidden figure", "retain"),
			("composite", "background", "Retained component", "retain"),
			("composite", "inset", "Held component", "hold"),
		):
			asset = assets / f"{name}.png"
			writer.writerow([hashlib.sha256(asset.read_bytes()).hexdigest(),
				asset.relative_to(tmp_path).as_posix(), component, "course", "Course artist", title,
				"Private source path", "course", "", "Private review notes", action])
	monkeypatch.setattr(slide_lib.djot_sources, "repository_root", lambda *args: tmp_path)
	output = tmp_path / "reports"
	devel.figure_credits.generate(tmp_path, course, evidence, output)
	public = (output / f"{deck.stem}.md").read_text(encoding="utf-8")
	assert "Reviewed figure" in public
	assert not any(text in public for text in ("Hidden figure", "Retained component", "Held component",
		"Private source path", "Private review notes", "Private slide metadata"))
