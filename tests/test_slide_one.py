"""Enforce cover and agenda-only contracts on standalone tracked Djot decks."""

import pathlib
import re

import pytest

import file_utils
import slide_lib.djot_parser
import slide_lib.djot_sources
import slide_lib.native_model


REPORT_NAME = file_utils.report_name(__file__)
FILES = [str(path) for path in slide_lib.djot_sources.root_sources([
	pathlib.Path(path) for path in file_utils.discover_files(
		extensions=(".djot",), test_key="slide_one")])]
VIOLATIONS_BY_FILE: dict[str, list[str]] = {}
LECTURE = r"Lecture \d+[A-Za-z]\d*"
COURSE = r"[A-Z]{2,5} \d{3,4}(?: Lab)?"
CHAPTER = r"Chapters? [1-9][0-9]*(?:\s*(?:-|,|and)\s*[1-9][0-9]*)*"
DATE = (r"(?:(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
	r"Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
	r"\.? \d{1,2}, \d{4}|\d{4}-\d{2}-\d{2})")
INSTRUCTOR = "Dr. Neil Voss"


def cover_violations(slide: slide_lib.native_model.Slide, headings: list[str]) -> list[str]:
	"""Check one ordered set of cover fields regardless of the source path."""
	problems = []
	if slide.layout_class != "title-slide" or slide.hidden:
		problems.append("Slide 1 must be a visible title-slide.")
	if slide.cells or len(headings) != len(slide.blocks):
		problems.append("Cover content must be headings; move teaching content to slide 2.")
	if any("|" in heading or "\n" in heading for heading in headings):
		problems.append("Use separate metadata headings; vertical bars are never acceptable.")
	if not 3 <= len(headings) <= 5 or not all(headings):
		problems.append("Use an identifier, topic, optional chapter, instructor, and date when applicable.")
		return problems

	identifier, topic, *metadata = headings
	numbered_lecture = bool(re.fullmatch(LECTURE, identifier))
	if not numbered_lecture and not re.fullmatch(COURSE, identifier):
		problems.append("Start with a lecture number and letter or a course code.")
	announcements = bool(re.search(r"\bannouncements\b", topic, flags=re.IGNORECASE))
	if re.fullmatch(DATE, metadata[-1]):
		metadata.pop()
	elif numbered_lecture or announcements:
		problems.append("End the cover with a lecture date including the year.")
	if len(metadata) not in (1, 2) or metadata[-1] != INSTRUCTOR:
		problems.append("Follow the topic and optional chapter with Dr. Neil Voss, then any date.")
		return problems

	chapter = metadata[0] if len(metadata) == 2 else None
	if announcements:
		if chapter or topic != "Announcements":
			problems.append("Announcements require topic exactly 'Announcements' and no chapter.")
	elif chapter:
		if not re.fullmatch(CHAPTER, chapter) or topic.startswith("Chapter"):
			problems.append("Use topic then Chapter N (or a chapter range) on separate lines.")
	elif topic.startswith("Chapter") and not re.fullmatch(CHAPTER + r": \S.*", topic):
		problems.append("A combined chapter/topic line must read Chapter N: Slide Deck Topic.")
	return problems


def check_file(relative_path: str) -> list[str]:
	"""Resolve includes before checking the first slide of an authored deck."""
	path = pathlib.Path(file_utils.get_repo_root()) / relative_path
	deck = slide_lib.djot_parser.parse_deck(path)
	if not deck.slides:
		return ["Deck has no slide 1."]
	first = deck.slides[0]
	headings = [slide_lib.djot_parser.visible_text(block.inlines).strip()
		for block in first.blocks if isinstance(block, slide_lib.native_model.Heading)]
	if headings == ["Today's Agenda"]:
		problems = []
		if len(deck.slides) != 1 or first.hidden:
			problems.append("An agenda-only source must contain exactly one visible slide.")
		if not any(slide_lib.djot_parser.visible_text(item.inlines).strip()
				for cell in first.cells for block in cell.blocks
				if isinstance(block, slide_lib.native_model.ListBlock) for item in block.items):
			problems.append("An agenda-only source must contain nonempty topic bullets.")
	else:
		problems = cover_violations(first, headings)
	return [f"{first.location.path}:{first.location.line}: {problem}" for problem in problems]


@pytest.fixture(scope="module", autouse=True)
def collect_report() -> None:
	"""Write one complete repair list before individual deck assertions run."""
	file_utils.clear_stale_reports()
	VIOLATIONS_BY_FILE.clear()
	VIOLATIONS_BY_FILE.update(file_utils.collect_file_violations(FILES, check_file))
	lines = file_utils.format_violation_report("Slide 1 violations:", VIOLATIONS_BY_FILE)
	if lines:
		file_utils.write_report_lines(REPORT_NAME, lines)


@pytest.mark.parametrize("path", FILES, ids=file_utils.rel_id)
def test_slide_one(path: str) -> None:
	"""Every standalone deck follows HG; included teaching chapters are not covers."""
	relative_path = file_utils.rel_to_root(path)
	message = file_utils.format_violation_assert_message(
		relative_path, VIOLATIONS_BY_FILE.get(relative_path, []), REPORT_NAME)
	assert relative_path not in VIOLATIONS_BY_FILE, message


def test_reusable_cover_needs_no_special_directory(tmp_path: pathlib.Path) -> None:
	"""Recognize an undated course cover using only the slide fields."""
	source = tmp_path / "workshop.djot"
	source.write_text("=== layout: title-slide\n\n# BIOL 301 Lab\n\n"
		"## Write Your Own Research Paper\n## Dr. Neil Voss\n", encoding="utf-8")
	assert check_file(str(source)) == []
