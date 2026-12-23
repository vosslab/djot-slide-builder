"""Protect image credit output ownership and placement audit behavior."""

import csv
import hashlib
import pathlib

import pytest

import devel.figure_credits as credits
import slide_lib.djot_sources


def prepare(tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> tuple:
	"""Create an isolated academic deck and evidence for the public generator."""
	course = tmp_path / "biol399"
	djot = course / "LECT08/djot"
	assets = djot / "assets"
	assets.mkdir(parents=True)
	image = assets / "figure.png"
	image.write_bytes(b"synthetic image")
	deck = djot / "lect08b-example.djot"
	deck.write_text("=== layout: gallery\n\n# Example\n\n@gallery\n\n"
		"![Students compare the figure](assets/figure.png)\n", encoding="utf-8")
	evidence = course / "artwork_evidence.tsv"
	row = [hashlib.sha256(image.read_bytes()).hexdigest(), image.relative_to(tmp_path).as_posix(),
		"", "cc", "An artist", "A figure", "https://example.org/figure", "CC-BY-4.0",
		"unchanged", "Original source and terms verified", "retain"]
	with evidence.open("w", encoding="utf-8", newline="") as handle:
		writer = csv.writer(handle, delimiter="\t", lineterminator="\n")
		writer.writerow(credits.EVIDENCE_FIELDS)
		writer.writerow(row)
	monkeypatch.setattr(slide_lib.djot_sources, "repository_root", lambda *args: tmp_path)
	return course, evidence, deck


def test_generate_refuses_unsafe_destinations_before_writing(
		tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> None:
	"""A symlink or unrelated target cannot redirect or partially overwrite a report set."""
	course, evidence, deck = prepare(tmp_path, monkeypatch)
	outside = tmp_path / "outside"
	outside.mkdir()
	protected = outside / "protected"
	protected.write_text("keep", encoding="utf-8")
	output = tmp_path / "reports"
	output.symlink_to(outside, target_is_directory=True)
	with pytest.raises(ValueError, match="Unsafe output directory"):
		credits.generate(tmp_path, course, evidence, output)
	output.unlink()
	output.mkdir()
	report = output / f"{deck.stem}.md"
	for target in (report, output / "placement_audit.tsv"):
		target.symlink_to(protected)
		with pytest.raises(ValueError):
			credits.generate(tmp_path, course, evidence, output)
		assert protected.read_text(encoding="utf-8") == "keep"
		assert not (output / "placement_audit.tsv").is_file() or target.name == "placement_audit.tsv"
		target.unlink()
	report.write_text("personal report", encoding="utf-8")
	with pytest.raises(ValueError, match="unrelated"):
		credits.generate(tmp_path, course, evidence, output)
	assert report.read_text(encoding="utf-8") == "personal report"
	assert not (output / "placement_audit.tsv").exists()
	report.unlink()
	audit = output / "placement_audit.tsv"
	audit.write_text("personal audit\n", encoding="utf-8")
	with pytest.raises(ValueError, match="unrelated audit"):
		credits.generate(tmp_path, course, evidence, output)
	assert audit.read_text(encoding="utf-8") == "personal audit\n"
	assert not report.exists()
	audit.unlink()
	audit.mkdir()
	with pytest.raises(ValueError, match="Unsafe audit"):
		credits.generate(tmp_path, course, evidence, output)
	assert not report.exists()


def test_generate_rerun_keeps_slot_and_description_local(
		tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> None:
	"""Normal reruns retain public credits and a useful local placement inventory."""
	course, evidence, deck = prepare(tmp_path, monkeypatch)
	output = tmp_path / "scratch" / "reports"
	credits.generate(tmp_path, course, evidence, output)
	credits.generate(tmp_path, course, evidence, output)
	text = (output / f"{deck.stem}.md").read_text(encoding="utf-8")
	assert "A figure by An artist" in text
	assert "Students compare the figure" not in text
	with (output / "placement_audit.tsv").open(encoding="utf-8", newline="") as handle:
		rows = list(csv.DictReader(handle, delimiter="\t"))
	assert rows[0]["slot"] == "gallery"
	assert rows[0]["role"] == "Students compare the figure"
	assert rows[0]["status"] == "retain"


def test_composite_hidden_and_stale_evidence_remain_private(
		tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> None:
	"""Publish only fully reviewed visible works while retaining local audit context."""
	course, evidence, deck = prepare(tmp_path, monkeypatch)
	with evidence.open(encoding="utf-8", newline="") as handle:
		row = next(csv.DictReader(handle, delimiter="\t"))
	deck.write_text(deck.read_text(encoding="utf-8")
		+ "\n=== include: hidden.djot\nhidden: true\n", encoding="utf-8")
	(deck.parent / "hidden.djot").write_text(
		"=== layout: gallery\n\n# Hidden\n\n@gallery\n\n![Private hidden](assets/figure.png)\n",
		encoding="utf-8")
	row["component"] = "Main panel"
	row["evidence"] = "Private course notes identify source"
	second = dict(row, component="Inset", title="Inset figure")
	with evidence.open("w", encoding="utf-8", newline="") as handle:
		writer = csv.DictWriter(handle, fieldnames=credits.EVIDENCE_FIELDS, delimiter="\t", lineterminator="\n")
		writer.writeheader()
		writer.writerows((row, second))
	output = tmp_path / "reports"
	credits.generate(tmp_path, course, evidence, output)
	text = (output / f"{deck.stem}.md").read_text(encoding="utf-8")
	assert "Composite figure" in text and "Inset figure" in text
	assert "Private" not in text
	with (output / "placement_audit.tsv").open(encoding="utf-8", newline="") as handle:
		rows = list(csv.DictReader(handle, delimiter="\t"))
	assert [row["hidden"] for row in rows] == ["no", "yes"]
	second["action"] = "hold"
	with evidence.open("w", encoding="utf-8", newline="") as handle:
		writer = csv.DictWriter(handle, fieldnames=credits.EVIDENCE_FIELDS, delimiter="\t", lineterminator="\n")
		writer.writeheader()
		writer.writerows((row, second))
	credits.generate(tmp_path, course, evidence, output)
	assert "Inset figure" not in (output / f"{deck.stem}.md").read_text(encoding="utf-8")
	(deck.parent / "assets/figure.png").write_bytes(b"changed")
	credits.generate(tmp_path, course, evidence, output)
	with (output / "placement_audit.tsv").open(encoding="utf-8", newline="") as handle:
		rows = list(csv.DictReader(handle, delimiter="\t"))
	assert any("bytes changed" in row["reason"] for row in rows)
	assert any(row["record"] == "evidence" for row in rows)
