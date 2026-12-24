"""Protect literal weather snapshots and repeatable announcement insertion."""

import datetime
import io
import pathlib
import types

import PIL.Image
import pytest

import slide_lib.djot_parser
import slide_lib.layout_validation
import slide_lib.native_model
import slide_lib.refresh_weather as refresh_weather


def weather_html() -> bytes:
	"""Use the published page's active-story structure, with a second story."""
	return b'''<div id="tabs" class="c-tabs">
		<div class="c-tabs-nav__link is-active">A *cool* outlook</div>
		<div class="c-tabs-nav__link">Other story</div>
		<div class="c-tab is-active"><div class="graphicast">
		<div class="image"><img src="/images/lot/wxstory/Tab4FileL.png"></div>
		<div class="description">Some <strong>sun</strong> &amp; clouds.<br>Then *rain*.</div>
		</div></div>
		<div class="c-tab"><div class="graphicast">
		<div class="image"><img src="/images/lot/wxstory/Tab1FileL.png"></div>
		<div class="description">Unrelated forecast.</div></div></div></div>'''


def png_bytes(color: str = "blue") -> bytes:
	"""Make one tiny, valid test-owned graphic without a file fixture."""
	data = io.BytesIO()
	PIL.Image.new("RGB", (32, 18), color).save(data, format="PNG")
	return data.getvalue()


def test_all_stories_and_generated_caption_preserve_literal_forecast(tmp_path: pathlib.Path) -> None:
	stories = refresh_weather.weather_stories(weather_html())
	assert len(stories) == 2 and stories[1]["title"] == "Other story"
	assert stories[1]["caption"] == "Unrelated forecast."
	story = stories[0]
	assert story == {"title": "A *cool* outlook", "caption": "Some sun & clouds. Then *rain*.",
		"image_url": "https://www.weather.gov/images/lot/wxstory/Tab4FileL.png"}
	path = tmp_path / "weather.djot"
	path.write_text(refresh_weather.weather_slide(story, "saved.webp", datetime.date(2026, 11, 2)))
	slide = slide_lib.djot_parser.parse_deck(path).slides[0]
	caption = next(cell for cell in slide.cells if cell.name == "caption")
	assert slide.layout_class == "big-image"
	assert len(caption.blocks) == 1 and len(slide.citation) == 1
	assert slide_lib.layout_validation.inline_text(caption.blocks[0].inlines) == story["caption"]
	assert all(isinstance(inline, slide_lib.native_model.Text) for inline in caption.blocks[0].inlines)
	assert "retrieved Nov 02, 2026" in slide_lib.layout_validation.inline_text(slide.citation[0].inlines)
	link = next(inline for inline in slide.citation[0].inlines if isinstance(inline, slide_lib.native_model.Link))
	assert link.url == refresh_weather.PAGE_URL
	assert slide_lib.layout_validation.inline_text(link.children) == link.url


def test_story_requires_a_description() -> None:
	page = weather_html().replace(b'class="description"', b'class="missing"', 1)
	with pytest.raises(ValueError, match="weather image and its description"):
		refresh_weather.weather_stories(page)


def test_refresh_previews_then_replaces_snapshots_without_changing_other_slides(
		tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> None:
	path = tmp_path / "lect09a-2026_announcements.djot"
	(tmp_path / "deck_tools.py").touch()
	(tmp_path / "slide_lib").mkdir()
	source = ("=== layout: one-panel\n# Today's Agenda\n@body\nAgenda.\n\n"
		"=== layout: one-panel\n# [Breakout Room Chat]{color=red}\n@body\nQuestion.\n\n"
		"=== include: repo:evergreen/youtube_channel.djot\n\n"
		"=== layout: one-panel\nhidden: true\n# Later\n@body\nKeep this.\n"
		"@speaker-notes\n# Ice Breaker\n")
	path.write_text(source)
	(tmp_path / "lect09c-topic.djot").write_text("Not an announcement.")
	assert refresh_weather.announcement_paths([str(tmp_path), str(path)]) == [path.resolve()]
	images = {"Tab4FileL.png": png_bytes(), "Tab1FileL.png": png_bytes("gold")}
	monkeypatch.setattr(refresh_weather, "download",
		lambda url, limit: weather_html() if url == refresh_weather.PAGE_URL else images[url.rsplit("/", 1)[-1]])
	date = datetime.date(2026, 11, 2)
	refresh_weather.refresh([path], False, date)
	assert path.read_text() == source and not (tmp_path / "shared").exists()
	refresh_weather.refresh([path], True, date)
	first = path.read_text()
	assert (first.index("Today's Agenda") < first.index("20261102a.webp")
		< first.index("20261102b.webp") < first.index("Breakout Room Chat"))
	assert first.endswith(source[source.index("=== layout: one-panel\n# [Breakout"):])
	refresh_weather.refresh([path], True, date)
	assert path.read_text() == first
	assets = tmp_path / "shared/assets/weather_story"
	old_image = assets / "20261102a.webp"
	old_bytes = old_image.read_bytes()
	with PIL.Image.open(old_image) as saved:
		assert saved.format == "WEBP" and saved.size == (32, 18)
		red, green, blue = saved.getpixel((16, 9))
		assert blue > red and blue > green
	images["Tab4FileL.png"] = png_bytes("red")
	refresh_weather.refresh([path], True, date)
	updated = path.read_text()
	assert "20261102a.webp" not in updated
	assert updated.index("20261102c.webp") < updated.index("20261102b.webp")
	assert old_image.read_bytes() == old_bytes
	assert len(list(assets.glob("*.webp"))) == 3
	refresh_weather.refresh([path], True, date + datetime.timedelta(days=1))
	assert "20261103a.webp" in path.read_text() and "20261103b.webp" in path.read_text()


def test_refresh_writes_one_shared_snapshot_for_two_courses(
		tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> None:
	"""Legacy local weather slides become shared references for every selected deck."""
	(tmp_path / "deck_tools.py").touch()
	(tmp_path / "slide_lib").mkdir()
	paths = []
	for course in ("genetics", "biotech"):
		path = tmp_path / course / "lect01a-announcements.djot"
		path.parent.mkdir()
		path.write_text("=== layout: big-image\n@image\n"
			"![Old](repo:genetics/LECT11/djot/assets/weather_story/old.webp)\n\n"
			"=== layout: one-panel\n# Icebreaker\n@body\nTalk.\n")
		paths.append(path)
	image = png_bytes()
	monkeypatch.setattr(refresh_weather, "download",
		lambda url, limit: weather_html() if url == refresh_weather.PAGE_URL else image)
	refresh_weather.refresh(paths, True, datetime.date(2026, 11, 2))
	asset_dir = tmp_path / "shared/assets/weather_story"
	snapshot, = asset_dir.glob("*.webp")
	reference = f"repo:{snapshot.relative_to(tmp_path).as_posix()}"
	for path in paths:
		updated = path.read_text()
		assert reference in updated and "old.webp" not in updated


def test_refresh_replaces_text_and_table_weather_snapshot() -> None:
	"""A story with a dated citation is managed even without an image asset."""
	agenda = "=== layout: one-panel\n# Agenda\n@body\nRead the forecast online.\n\n"
	weather = ("=== layout: stacked-panels\n# Chicago Weather Outlook\n"
		f"@citation\n\nNWS Chicago, retrieved Dec 01, 2026: {refresh_weather.PAGE_URL}\n\n")
	icebreaker = "=== layout: one-panel\n# Icebreaker\n@body\nTalk.\n"
	replacement = "=== layout: big-image\n# New forecast\n\n"
	assert refresh_weather.update_source(agenda + weather + icebreaker, replacement) == (
		agenda + replacement + icebreaker)


@pytest.mark.parametrize(("second_title", "second_format", "error"), (
	("Today's Agenda", "PNG", "Expected one icebreaker slide, found 0"),
	("Ice Breaker", "JPEG", "weather graphic must be a PNG"),
), ids=("missing-second-icebreaker", "second-graphic-jpeg"))
def test_invalid_graphic_or_missing_icebreaker_blocks_all_refresh_writes(
		tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch,
		second_title: str, second_format: str, error: str) -> None:
	(tmp_path / "deck_tools.py").touch()
	(tmp_path / "slide_lib").mkdir()
	first = tmp_path / "lect09a-2026_announcements.djot"
	second = tmp_path / "lect10a-2026_announcements.djot"
	first.write_text("=== layout: one-panel\n# Ice Breaker\n@body\nTalk.\n")
	second.write_text(f"=== layout: one-panel\n# {second_title}\n@body\nRead.\n")
	before = first.read_bytes(), second.read_bytes()
	second_image = io.BytesIO()
	PIL.Image.new("RGB", (32, 18), "gold").save(second_image, format=second_format)
	images = {"Tab4FileL.png": png_bytes(), "Tab1FileL.png": second_image.getvalue()}
	monkeypatch.setattr(refresh_weather, "download",
		lambda url, limit: weather_html() if url == refresh_weather.PAGE_URL else images[url.rsplit("/", 1)[-1]])
	with pytest.raises(ValueError, match=error):
		refresh_weather.refresh([first, second], True, datetime.date(2026, 11, 2))
	assert (first.read_bytes(), second.read_bytes()) == before
	assert not (tmp_path / "shared/assets/weather_story").exists()


def test_download_bounds_and_redirects_keep_remote_input_on_official_resources(monkeypatch: pytest.MonkeyPatch) -> None:
	for url in ("http://www.weather.gov/lot/weatherstory", "https://example.test/graphic.png",
		"https://www.weather.gov/images/lot/wxstory/../../private.png"):
		with pytest.raises(ValueError, match="official"):
			refresh_weather.WeatherRedirectHandler().redirect_request(None, None, 302, "", {}, url)
	response = io.BytesIO(b"oversized")
	response.url = refresh_weather.PAGE_URL
	opener = types.SimpleNamespace(open=lambda request, timeout: response)
	monkeypatch.setattr(refresh_weather.urllib.request, "build_opener", lambda handler: opener)
	monkeypatch.setattr(refresh_weather.time, "sleep", lambda delay: None)
	with pytest.raises(ValueError, match="exceeds"):
		refresh_weather.download(refresh_weather.PAGE_URL, 3)
