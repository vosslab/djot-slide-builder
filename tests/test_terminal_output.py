"""Semantic tests for concise presentation-build terminal output."""

# Standard Library
import pathlib

# PIP3 Modules
import pytest

# Local Modules
import slide_lib.cli


#============================================
def test_capacity_inspection_reports_source_and_slot(tmp_path: pathlib.Path,
		monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
	"""An overfull title points the author to the deck and region to edit."""
	deck_path = tmp_path / "deck.djot"
	deck_path.write_text("=== layout: title-only\n\n# " + "title " * 100 + "\n", encoding="utf-8")
	monkeypatch.chdir(tmp_path)
	assert slide_lib.cli.main(["capacity", str(deck_path)]) == 1
	output = capsys.readouterr()
	assert any("deck.djot:" in line and "slot=title" in line for line in output.out.splitlines())
	assert output.err == ""


#============================================
def test_expected_parse_failure_is_concise_relative_stderr(tmp_path: pathlib.Path,
		monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
	"""A parse failure identifies the deck and stage without leaking its absolute path."""
	deck_path = tmp_path.resolve() / "broken.djot"
	deck_path.write_text("=== layout: unknown\n", encoding="utf-8")
	monkeypatch.chdir(tmp_path)
	assert slide_lib.cli.main(["build", str(deck_path), "-f", "odp"]) == 1
	output = capsys.readouterr()
	assert "broken.djot" in output.err
	assert "parsing" in output.err
	assert "unknown Djot layout" in output.err
	# Rich may wrap an exposed absolute path across several lines.
	root_prefix = str(pathlib.Path(*deck_path.parts[:2]))
	assert root_prefix not in output.out + output.err
	assert "Done:" not in output.out
