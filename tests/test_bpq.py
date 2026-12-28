"""Protect editable BPQ evidence and the source artwork boundary."""

import pathlib

import pytest

import slide_lib.bpq.content
import slide_lib.bpq.figure
import slide_lib.bpq.refresh


#============================================
def test_bpq_scientific_table() -> None:
	"""Keep nested notation, data order and literal pipe characters."""
	source = (
		'<p><b>H<sub>2</sub>O</b> &amp; <span style="color:#007A00">salt</span></p>'
		'<table><tr><th>Sample</th><th>Count</th></tr>'
		'<tr><td>A|B</td><td>12</td></tr></table>'
	)
	text = slide_lib.bpq.content.convert(source)
	assert "*H~2~O* & [salt]{color=#007A00}" in text
	assert "| A&#124;B | 12 |" in text


#============================================
def test_bpq_drawing_table() -> None:
	"""Do not silently discard an illustration in a text field."""
	with pytest.raises(ValueError, match="bpq-figure"):
		slide_lib.bpq.content.convert("<table><tr><td></td></tr></table>")


#============================================
def test_bpq_existing_artwork(tmp_path: pathlib.Path) -> None:
	"""Protect manually corrected figures on repeat capture."""
	output = tmp_path / "gel.svg"
	output.write_text("curated")
	with pytest.raises(ValueError, match="already exists"):
		slide_lib.bpq.figure.capture(tmp_path / "gel.html", "table", output, tmp_path)
	assert output.read_text() == "curated"


#============================================
def test_refresh_vote_preserves_teaching(tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> None:
	"""A new draw replaces its key and choice order together, only on request."""
	monkeypatch.chdir(tmp_path)
	deck = tmp_path / "bpq" / "buffer.djot"
	deck.parent.mkdir()
	notes = "@speaker-notes\n\nRepoll.\n\n=== layout: one-panel\n\n# Why?\n"
	old = "=== layout: multiple-choice\n\n@question\n\nOld\n\n@answer\n\nA\n\n" + notes
	deck.write_text(old)
	bank = tmp_path / "bank.txt"
	row = "MC\t<p>Which?</p>\tAcid\tIncorrect\tBase\tCorrect\n"
	bank.write_text("MC\tFirst?\tLow\tCorrect\tHigh\tIncorrect\n" + row)
	slide_lib.bpq.refresh.refresh(deck, bank, 2, False, tmp_path)
	assert deck.read_text() == old
	slide_lib.bpq.refresh.refresh(deck, bank, 2, True, tmp_path)
	assert deck.with_suffix(".bbq.txt").read_text() == row
	assert deck.read_text().endswith("Which?\n\n- A. Acid\n- B. Base\n\n@answer\n\nB. Base\n\n" + notes)
	bank.write_text(row.replace("Incorrect", "Correct"))
	with pytest.raises(ValueError, match="exactly one"):
		slide_lib.bpq.refresh.refresh(deck, bank, 1, True, tmp_path)
	assert deck.with_suffix(".bbq.txt").read_text() == row


#============================================
def test_buffer_ratio_keeps_fraction_order() -> None:
	"""Inverting this fraction changes the answer."""
	source = "<math><mfrac><mi>Base</mi><mi>Acid</mi></mfrac></math>"
	assert slide_lib.bpq.content.convert(source) == "(Base)/(Acid)"
