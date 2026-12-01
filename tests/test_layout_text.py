"""Text layout contracts for readable links, citations, and content-preserving wrapping."""

import pathlib

import pytest

import slide_lib.djot_audit
import slide_lib.layout_content
import slide_lib.layout_measurement
import slide_lib.layout_object_builders
import slide_lib.layout_primitives
import slide_lib.native_model
import slide_lib.presentation_theme
import layout_test_helpers


#============================================
def test_citation_preserves_layout_and_keeps_condensed_clickable_text(tmp_path: pathlib.Path) -> None:
	"""Citation text uses the bottom margin without consuming the existing panel space."""
	base = "=== layout: two-panels\n\n# Tutorial\n\n@left\n\nStory cue.\n\n@right\n\nComparison.\n"
	url = "https://example.test/tutorial"
	plain = layout_test_helpers.compile_source(tmp_path, base).plan.slides[0]
	cited_source = base + "\n@citation\n\nSmith. _Study title._ 2026. " + url
	cited = layout_test_helpers.compile_source(tmp_path, cited_source).plan.slides[0]
	assert cited.slots == plain.slots
	assert cited.objects[:-1] == plain.objects
	citation = cited.objects[-1]
	assert citation.rectangle.y >= max(slot.rectangle.y + slot.rectangle.height for slot in plain.slots)
	runs = [run for paragraph in citation.content.paragraphs for run in paragraph.inlines
		if isinstance(run, slide_lib.layout_content.TextRun)]
	assert all(run.style.font_family == "IBM Plex Sans Condensed" for run in runs)
	assert any(run.style.italic for run in runs)
	assert any(run.style.link_url == url for run in runs)


#============================================
def test_talking_points_keeps_summary_questions_and_wikipedia_readings_editable(
		tmp_path: pathlib.Path) -> None:
	"""Talking-point slides reserve separate native regions for all student-facing text."""
	source = """=== layout: talking-points

# Gene therapy

@summary

Summary: Gene therapy changes cells to prevent or treat disease.

@questions

- What evidence would show that the treatment reached its intended cells?
- Which risks remain after a successful delivery experiment?

@wikipedia

"""
	source += (
		"Wikipedia: [Gene therapy](https://en.wikipedia.org/wiki/Gene_therapy) &middot; "
		"[Genome](https://en.wikipedia.org/wiki/Genome#Human_genome) &middot; "
		"[Vector (molecular biology)](https://en.wikipedia.org/wiki/Vector_(molecular_biology))\n"
	)
	slide = layout_test_helpers.compile_source(tmp_path, source).plan.slides[0]
	assert [slot.slot_id for slot in slide.slots] == ["title", "summary", "questions", "wikipedia"]
	assert any(item.object_id == "summary-card" for item in slide.objects)
	wikipedia = next(item for item in slide.objects if item.object_id == "wikipedia")
	assert wikipedia.content.paragraphs[0].typography.selected_size_pt == 20.0
	urls = [run.style.link_url for paragraph in wikipedia.content.paragraphs
		for run in paragraph.inlines if isinstance(run, slide_lib.layout_content.TextRun)]
	assert {url for url in urls if url} == {
		"https://en.wikipedia.org/wiki/Gene_therapy",
		"https://en.wikipedia.org/wiki/Genome#Human_genome",
		"https://en.wikipedia.org/wiki/Vector_(molecular_biology)",
	}
	assert {run.style.size_pt for paragraph in wikipedia.content.paragraphs
		for run in paragraph.inlines if isinstance(run, slide_lib.layout_content.TextRun) and
		run.style.link_url} == {20.0}


#============================================
@pytest.mark.parametrize("links, message", (
	("[Gene therapy](https://en.wikipedia.org/wiki/Gene_therapy) &middot; "
		"[Gene therapy again](https://en.wikipedia.org/wiki/Gene_therapy) &middot; "
		"[Genome](https://en.wikipedia.org/wiki/Genome)", "three distinct"),
	("[Gene therapy](http://en.wikipedia.org/wiki/Gene_therapy) &middot; "
		"[Genome](https://en.wikipedia.org/wiki/Genome) &middot; "
		"[Vector](https://en.wikipedia.org/wiki/Vector_(molecular_biology))", "English Wikipedia"),
))
def test_talking_points_requires_three_distinct_https_english_wikipedia_articles(
		tmp_path: pathlib.Path, links: str, message: str) -> None:
	"""The layout contract catches reading links that cannot meet the student-facing promise."""
	source = """=== layout: talking-points

# Topic

@summary

Summary: A concise preparation statement.

@questions

- What would you discuss?

@wikipedia

Wikipedia: """ + links + "\n"
	with pytest.raises(ValueError, match=message):
		layout_test_helpers.compile_source(tmp_path, source)


#============================================


#============================================
@pytest.mark.parametrize("content", ("- A list", "![Image](missing.png)", "$x$"))
def test_citation_rejects_nonprose_before_export(tmp_path: pathlib.Path, content: str) -> None:
	with pytest.raises(ValueError, match="@citation"):
		layout_test_helpers.compile_source(tmp_path, "=== layout: one-panel\n\n@body\n\nContent.\n\n@citation\n\n" + content)


#============================================


#============================================
