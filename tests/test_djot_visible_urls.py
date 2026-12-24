"""Keep clickable web addresses visible in lecture announcements and shared slides."""

import collections.abc
import pathlib
import urllib.parse

import slide_lib.djot_parser
import slide_lib.native_model as model
import slide_lib.presentation_theme


ROOT = pathlib.Path(__file__).resolve().parents[1]


#============================================
def rendered_links(node: object, location: model.SourceLocation
		) -> collections.abc.Iterator[tuple[model.SourceLocation, model.Link]]:
	"""Yield hyperlinks and their nearest source locations from visible slide content."""
	match node:
		case model.Link():
			yield location, node
			return
		case model.Slide(blocks=blocks, cells=cells, citation=citations):
			children = (*blocks, *cells, *citations)
		case model.Cell(blocks=children) | model.QuoteBlock(blocks=children):
			location = node.location
		case model.Heading(inlines=children) | model.Paragraph(inlines=children):
			location = node.location
		case model.ListBlock(items=children):
			location = node.location
		case model.ListItem(inlines=inlines, children=lists):
			location = node.location
			children = (*inlines, *lists)
		case model.Table(headers=headers, rows=rows):
			location = node.location
			children = (*headers, *(cell for row in rows for cell in row))
		case model.TableCell(inlines=children):
			pass
		case model.Strong(children=children) | model.Emphasis(children=children) | model.StyledSpan(children=children):
			pass
		case _:
			return
	for child in children:
		yield from rendered_links(child, location)


#============================================
def complete_url_label(label: str, target: str) -> bool:
	"""Require an address with a host and no visible truncation marker."""
	if "..." in label or "\u2026" in label:
		return False
	if not slide_lib.presentation_theme.is_visible_url(label) and label != target.split("://", 1)[1]:
		return False
	address = label if label.lower().startswith(("http://", "https://")) else f"https://{label}"
	try:
		host = urllib.parse.urlsplit(address).hostname
	except ValueError:
		return False
	return bool(host and host != "www.")


#============================================
def hidden_web_links(sources: collections.abc.Iterable[pathlib.Path]
		) -> collections.abc.Iterator[tuple[model.SourceLocation, str, str]]:
	"""Scan every visible source slide once without resolving private course links."""
	seen = set()
	for source in sources:
		deck = slide_lib.djot_parser.parse_deck(source, expand_course_links=False)
		for slide in deck.slides:
			if slide.hidden or slide.location in seen:
				continue
			seen.add(slide.location)
			for location, link in rendered_links(slide, slide.location):
				if not link.url.lower().startswith(("http://", "https://")):
					continue
				label = slide_lib.djot_parser.visible_text(link.children)
				if not complete_url_label(label, link.url):
					yield location, label, link.url


#============================================
def test_announcement_links_display_web_addresses() -> None:
	sources = sorted((*ROOT.glob("*/LECT*/djot/*announcements.djot"),
		*ROOT.glob("shared/stump_the_vibe_coder/*.djot"),
		ROOT / "biotech/LECT14/djot/lect14b-2026_group_presentations.djot"))
	problems = []
	for location, label, target in hidden_web_links(sources):
		path = location.path.relative_to(ROOT).as_posix()
		if target == "https://example.invalid/course":
			target = "the course URL token"
		problems.append(f"{path}:{location.line}: show {target} next to {label!r} as a visible, clickable URL")
	assert not problems, "\n".join(problems)


#============================================
def test_hidden_web_links_follow_visible_slide_content(tmp_path: pathlib.Path) -> None:
	master = tmp_path / "lecture.djot"
	fragment = tmp_path / "fragment.djot"
	master.write_text("=== include: fragment.djot\n=== include: fragment.djot\n", encoding="utf-8")
	source = (
		"=== layout: one-panel\n# Links\n@body\n"
		"- [https://example.org/short](https://example.net/long)\n"
		"- [example.org/read](https://example.org/read)\n"
		"- [Local handout](handout.pdf)\n"
		"- [{{course_url:test_join}}]({{course_url:test_join}})\n"
		"  - [*Join online*]({{course_url:test_join}})\n"
		"- [https://example.org/...](https://example.org/full-address)\n\n"
		"@citation\n[Source](https://example.org/citation)\n\n"
		"@speaker-notes\n[Notes](https://example.org/notes)\n\n"
		"=== layout: one-panel\nhidden: true\n# Hidden\n@body\n"
		"[Archived](https://example.org/archive)\n"
	)
	fragment.write_text(source, encoding="utf-8")
	findings = list(hidden_web_links([master]))
	assert sorted((label, target) for _, label, target in findings) == [
		("Join online", "https://example.invalid/course"),
		("Source", "https://example.org/citation"),
		("https://example.org/...", "https://example.org/full-address"),
	]
	lines = source.splitlines()
	for location, label, _ in findings:
		assert location.path == fragment
		assert label in lines[location.line - 1]
