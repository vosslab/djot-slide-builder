"""Behavioral tests for the fast extended-Djot structural linter."""

# Standard Library
import pathlib

# Third-Party Modules
import pytest

# Local modules
import slide_lib.djot_lint
import slide_lib.djot_parser
import slide_lib.layout_content
import slide_lib.layout_engine
import slide_lib.presentation_theme


#============================================
def write_source(tmp_path: pathlib.Path, content: str) -> pathlib.Path:
	"""Write one small source deck with its referenced local component image."""
	deck = tmp_path / "deck"
	assets = deck / "assets"
	assets.mkdir(parents=True)
	(assets / "gene.png").write_bytes(b"source asset")
	path = deck / "lecture.djot"
	path.write_text(content, encoding="utf-8")
	return path


#============================================
def test_hidden_slide_still_checks_its_assets(tmp_path: pathlib.Path) -> None:
	"""Hiding a slide does not mask a missing source figure."""
	path = write_source(tmp_path,
		"=== layout: one-panel\nhidden: true\n@body\n![Figure](assets/missing.png)\n")
	problems, _summary = slide_lib.djot_lint.lint_paths([path])
	assert problems[0].message == "component image is missing: assets/missing.png"


#============================================
@pytest.mark.parametrize("suffix", (".odp", ".pptx"))
def test_linter_rejects_presentation_files_as_images_but_allows_links(
		tmp_path: pathlib.Path, suffix: str) -> None:
	"""Presentation files cannot act as component images, but remain linkable resources."""
	path = write_source(tmp_path, f"=== layout: one-panel\n@body\n![Movie](assets/movie{suffix})\n")
	(path.parent / "assets" / f"movie{suffix}").write_bytes(b"presentation")
	problems, _summary = slide_lib.djot_lint.lint_paths([path])
	assert problems[0].line == 3
	assert problems[0].message == "component images cannot be ODP or PPTX files; use a raster image or SVG"
	path.write_text(f"=== layout: one-panel\n@body\n[Movie](assets/movie{suffix})\n", encoding="utf-8")
	assert slide_lib.djot_lint.hyperlink_problems(path) == []


#============================================
def test_image_alt_decodes_literal_character_references(tmp_path: pathlib.Path) -> None:
	"""Encoded brackets and Unicode in generated posters stay accessible as plain text."""
	path = write_source(tmp_path,
		"=== layout: one-panel\n@body\n![Cin&#233;ma &#91;2026&#93;](assets/gene.png)\n")
	deck = slide_lib.djot_parser.parse_deck(path)
	assert deck.slides[0].cells[0].blocks[0].alt_text == "Cin\u00e9ma [2026]"


#============================================
def test_lint_accepts_renderable_prose_table_flow(tmp_path: pathlib.Path) -> None:
	"""Lint must accept the prose/table sequence used by editable chi-square slides."""
	body = "Hypothesis: a 9:3:3:1 ratio.\n\n"
	body += "| Class | Observed |\n| --- | --- |\n| A-B- | 91 |\n\n"
	body += "- Total offspring: 160\n"
	path = write_source(tmp_path, "=== layout: two-panels\n\n@left\n\n"
		+ body + "\n\n@right\n\nExplanation.\n")
	problems, _summary = slide_lib.djot_lint.lint_paths([path])
	assert problems == []
	deck = slide_lib.djot_parser.parse_deck(path)
	result = slide_lib.layout_engine.compile_layout_deck(
		deck, slide_lib.presentation_theme.default_theme())
	objects = [item for item in result.plan.slides[0].objects if item.slot_id == "left"]
	assert [type(item.content) for item in objects] == [
		slide_lib.layout_content.TextContent, slide_lib.layout_content.TableContent,
		slide_lib.layout_content.TextContent]
	assert all(first.rectangle.y + first.rectangle.height <= second.rectangle.y
		for first, second in zip(objects, objects[1:]))


#============================================
def test_linter_reports_source_located_parser_failures(tmp_path: pathlib.Path) -> None:
	"""The semantic linter reports recognized deferred actions at their source line."""
	path = write_source(
		tmp_path,
		"""=== layout: one-panel

@body

<= blue overlay
""",
	)

	problems, _summary = slide_lib.djot_lint.lint_paths([path])
	problem = problems[0]

	assert problem.line == 5
	assert problem.message == "blue overlay is recognized but not yet supported"


#============================================
def test_linter_rejects_component_image_symlink_outside_deck_root(tmp_path: pathlib.Path) -> None:
	"""A local path cannot escape the parsed deck root through a symlink."""
	path = write_source(
		tmp_path,
		"""=== layout: one-panel

# Genes

@body

![Chromosome](assets/escape.png)
""",
	)
	(path.parent / "deck_tools.py").touch()
	(path.parent / "slide_lib").mkdir()
	outside = tmp_path / "outside.png"
	outside.write_bytes(b"outside asset")
	(path.parent / "assets" / "escape.png").symlink_to(outside)

	problems, _summary = slide_lib.djot_lint.lint_paths([path])

	assert problems[0].line == 7
	assert problems[0].message == "component image must be inside the repository: assets/escape.png"


#============================================
def test_hyperlink_lint_accepts_ignored_local_asset_and_course_token(tmp_path: pathlib.Path) -> None:
	"""Link validation uses local files and does not need private course configuration."""
	path = write_source(tmp_path,
		"=== layout: one-panel\n@body\n[Figure](assets/gene.png)\n"
		"[Course]({{course_url:homepage}})\n")
	assert slide_lib.djot_lint.hyperlink_problems(path) == []
	problems, _slides, _images = slide_lib.djot_lint.lint_source(path)
	assert problems == []


#============================================
def test_hyperlink_lint_reports_missing_local_target(tmp_path: pathlib.Path) -> None:
	"""Literal local hyperlinks must resolve within their repository tree."""
	path = write_source(tmp_path, "=== layout: one-panel\n@body\n[Missing](missing.pdf)\n")
	problems = slide_lib.djot_lint.hyperlink_problems(path)
	assert problems[0].line == 3
	assert problems[0].message == "local hyperlink target not found: missing.pdf"
