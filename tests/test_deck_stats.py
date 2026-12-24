"""Exercise visible-slide and authored-visual reporting through the public CLI."""

# Standard Library
import json
import pathlib

# Third-Party Modules
import pytest

# Local Modules
import slide_lib.cli


#============================================
def test_stats_json_counts_visuals_and_denominators(tmp_path: pathlib.Path,
		capsys: pytest.CaptureFixture[str]) -> None:
	"""Images, native tables, equations, and structural layouts stay distinguishable."""
	(tmp_path / "hidden.djot").write_text(
		"=== layout: one-panel\n\n# Archived\n\n@body\n\n![Hidden image](assets/hidden.jpg)\n",
		encoding="utf-8")
	deck = tmp_path / "deck.djot"
	deck.write_text("""=== layout: title-slide

# Start

=== layout: section

# Main section

=== layout: one-panel

# Native table

@body

| Source | Count |
| --- | --- |
| A | 1 |

=== layout: one-panel

# Display equation

@body

$$x^2=4$$

=== layout: two-panels

# Compare the same image

@left

![Before](assets/example.jpg)

@right

![After](assets/example.jpg)

@speaker-notes

![Reference for the instructor](assets/notes.jpg)

=== layout: bookend

# Questions

@body

- Discuss the result.

=== include: hidden.djot
hidden: true
""", encoding="utf-8")
	assert slide_lib.cli.main(["stats", str(deck), "--json"]) == 0
	report = json.loads(capsys.readouterr().out)
	assert report["authored_slides"] == 7
	assert report["hidden_slides"] == 1
	assert report["image_placements"] == 2
	groups = report["groups"]
	all_visible = groups["all_visible"]
	assert all_visible["slides"] == 6
	assert all_visible["image_slides"] == 1
	assert all_visible["table_slides"] == 1
	assert all_visible["display_math_slides"] == 1
	assert all_visible["visual_percent"] == 50.0
	assert groups["panel_layouts"]["image_percent"] == 33.3
	assert groups["without_section_headings"]["slides"] == 5
	assert groups["content"]["visual_percent"] == 75.0
	assert groups["content_without_bookends"]["visual_percent"] == 100.0
	dedicated = groups["dedicated_image_layouts"]
	assert dedicated["slides"] == 0
	assert dedicated["image_percent"] is None
	assert dedicated["visual_percent"] is None
	assert dedicated["text_only_percent"] is None


#============================================
def test_text_stretches_follow_visible_teaching_order(tmp_path: pathlib.Path,
		capsys: pytest.CaptureFixture[str]) -> None:
	"""Skip dividers and hidden pages, and report each maximal stretch with its PDF pages."""
	text = "=== layout: one-panel\n\n# Why?\n\n@body\n\nA statement to read.\n"
	divider = "=== layout: subsection\n\n# Next topic\n"
	image_slide = "=== layout: one-panel\n\n# Diagram\n\n@body\n\n![Diagram](assets/diagram.png)\n"
	question = "=== layout: question-ask\n\n# Which group grew more?\n"
	(tmp_path / "hidden.djot").write_text(image_slide, encoding="utf-8")
	hidden = "=== include: hidden.djot\nhidden: true\n"
	deck = tmp_path / "stretches.djot"
	deck.write_text("\n".join([text, text, divider, hidden, text, text, question,
		text, text, text, image_slide, text, text, text, text]), encoding="utf-8")
	assert slide_lib.cli.main(["stats", str(deck), "--json"]) == 0
	report = json.loads(capsys.readouterr().out)
	assert report["text_runs_for_review"] == [[1, 2, 4, 5], [11, 12, 13, 14]]
