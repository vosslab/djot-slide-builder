"""Protect literal weather snapshots and repeatable announcement insertion."""

import datetime
import io
import pathlib
import types
import urllib.error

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
	image = tmp_path / "shared/assets/weather_story/saved.png"
	image.parent.mkdir(parents=True)
	image.write_bytes(png_bytes())
	path = tmp_path / "weather.djot"
	path.write_text(refresh_weather.weather_slide(story, image.name, datetime.date(2026, 11, 2)))
	slide = slide_lib.djot_parser.parse_deck(path).slides[0]
	caption = next(cell for cell in slide.cells if cell.name == "caption")
	assert slide.layout_class == "big-image" and not slide.notes
	assert len(caption.blocks) == 1 and len(slide.citation) == 1
	assert slide_lib.layout_validation.inline_text(caption.blocks[0].inlines) == story["caption"]
	assert all(isinstance(inline, slide_lib.native_model.Text) for inline in caption.blocks[0].inlines)
	assert "retrieved Nov 02, 2026" in slide_lib.layout_validation.inline_text(slide.citation[0].inlines)
	link = next(inline for inline in slide.citation[0].inlines if isinstance(inline, slide_lib.native_model.Link))
	assert link.url == refresh_weather.PAGE_URL
	assert slide_lib.layout_validation.inline_text(link.children) == link.url


def test_refresh_previews_then_replaces_snapshots_without_changing_other_slides(
		tmp_path: object, monkeypatch: object) -> None:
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
	assert not list(assets.glob("*.png"))
	images["Tab4FileL.png"] = png_bytes("red")
	refresh_weather.refresh([path], True, date)
	updated = path.read_text()
	assert "20261102a.webp" not in updated
	assert updated.index("20261102c.webp") < updated.index("20261102b.webp")
	assert old_image.read_bytes() == old_bytes
	refresh_weather.refresh([path], True, date)
	assert path.read_text() == updated
	assert len(list(assets.glob("*.webp"))) == 3
	refresh_weather.refresh([path], True, date + datetime.timedelta(days=1))
	assert "20261103a.webp" in path.read_text() and "20261103b.webp" in path.read_text()


def test_full_date_preserves_deck_and_existing_weather_snapshots(
		tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> None:
	(tmp_path / "deck_tools.py").touch()
	(tmp_path / "slide_lib").mkdir()
	path = tmp_path / "lect01a-announcements.djot"
	path.write_text("=== layout: one-panel\n# Icebreaker\n@body\nTalk.\n")
	date = datetime.date(2026, 11, 2)
	image = png_bytes("red")
	monkeypatch.setattr(refresh_weather, "download",
		lambda url, limit: weather_html() if url == refresh_weather.PAGE_URL else image)
	asset_dir = tmp_path / refresh_weather.SHARED_WEATHER_ASSET_PATH
	asset_dir.mkdir(parents=True)
	for suffix in "abcdefghijklmnopqrstuvwxyz":
		PIL.Image.new("RGB", (32, 18), "blue").save(asset_dir / f"20261102{suffix}.webp")
	original_deck = path.read_bytes()
	original_images = {asset.name: asset.read_bytes() for asset in asset_dir.iterdir()}
	with pytest.raises(ValueError, match="All weather snapshot names for 2026-11-02 are in use"):
		refresh_weather.refresh([path], True, date)
	assert path.read_bytes() == original_deck
	assert {asset.name: asset.read_bytes() for asset in asset_dir.iterdir()} == original_images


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
	assets = list((tmp_path / refresh_weather.SHARED_WEATHER_ASSET_PATH).glob("*.webp"))
	assert len(assets) == 1
	assert all(refresh_weather.SHARED_WEATHER_ASSET_PATH in path.read_text() for path in paths)


def test_refresh_replaces_text_and_table_weather_snapshot() -> None:
	"""A story with a dated citation is managed even without an image asset."""
	agenda = "=== layout: one-panel\n# Agenda\n@body\nRead the forecast online.\n\n"
	weather = ("=== layout: stacked-panels\n# Chicago Weather Outlook\n"
		f"@citation\n\nNWS Chicago, retrieved Dec 01, 2026: {refresh_weather.PAGE_URL}\n\n")
	icebreaker = "=== layout: one-panel\n# Icebreaker\n@body\nTalk.\n"
	replacement = "=== layout: big-image\n# New forecast\n\n"
	assert refresh_weather.update_source(agenda + weather + icebreaker, replacement) == (
		agenda + replacement + icebreaker)


@pytest.mark.parametrize("failure", ["network", "image", "caption", "anchor"])
def test_failed_refresh_preserves_every_selected_deck_and_saved_image(
		tmp_path: object, monkeypatch: object, failure: str) -> None:
	source = "=== layout: one-panel\n# Ice Breaker\n@body\nTalk.\n"
	first = tmp_path / "lect09a-2026_announcements.djot"
	second = tmp_path / "lect10a-2026_announcements.djot"
	first.write_text(source)
	second.write_text(source if failure != "anchor" else "=== layout: one-panel\n# No Anchor\n")
	before = [path.read_bytes() for path in (first, second)]
	asset = tmp_path / "assets/weather_story/earlier.png"
	asset.parent.mkdir(parents=True)
	asset.write_bytes(png_bytes("gold"))
	old_image = asset.read_bytes()

	def download(url: str, limit: int) -> bytes:
		if failure == "network":
			raise urllib.error.URLError("Test outage")
		if url == refresh_weather.PAGE_URL:
			return weather_html().replace(b'class="description"', b'class="missing"') if failure == "caption" else weather_html()
		return b"not an image" if failure == "image" else png_bytes()

	monkeypatch.setattr(refresh_weather, "download", download)
	with pytest.raises((ValueError, urllib.error.URLError, PIL.UnidentifiedImageError)):
		refresh_weather.refresh([first, second], True, datetime.date(2026, 11, 2))
	assert [path.read_bytes() for path in (first, second)] == before
	assert asset.read_bytes() == old_image
	assert list(asset.parent.iterdir()) == [asset]


def test_download_bounds_and_redirects_keep_remote_input_on_official_resources(monkeypatch: object) -> None:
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
