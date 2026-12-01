"""Preview or refresh the NWS Chicago weather story before an announcement icebreaker."""

# Standard Library
import argparse
import datetime
import difflib
import io
import pathlib
import random
import re
import string
import tempfile
import time
import urllib.parse
import urllib.request
import zoneinfo

# Third-Party Modules
import lxml.html
import PIL.Image

# Local Modules
import slide_lib.djot_sources


PAGE_URL = "https://www.weather.gov/lot/weatherstory"
WEATHER_ASSET_PATH = "assets/weather_story/"
SHARED_WEATHER_ASSET_PATH = f"shared/{WEATHER_ASSET_PATH}"
STORY_CITATION = re.compile(rf"(?m)^@citation\n\nNWS Chicago, retrieved .*: {re.escape(PAGE_URL)}$")


def validate_url(url: str) -> None:
	"""Admit only the official HTTPS story page and Chicago PNG graphics."""
	parsed = urllib.parse.urlsplit(url)
	# ASVS 2.2.1/1.2.2: fetched markup cannot choose arbitrary hosts or local paths.
	if (parsed.scheme != "https" or parsed.netloc not in ("www.weather.gov", "weather.gov")
			or not (parsed.path == "/lot/weatherstory" or
				re.fullmatch(r"/images/lot/wxstory/[A-Za-z0-9_-]+\.png", parsed.path))):
		raise ValueError(f"Expected an official NWS Chicago weather-story URL: {url}")


class WeatherRedirectHandler(urllib.request.HTTPRedirectHandler):
	"""Keep redirect requests on the same approved public resources."""

	def redirect_request(
			self, request: object, response: object, code: int, message: str,
			headers: object, new_url: str,
		) -> object:
		validate_url(new_url)
		return super().redirect_request(request, response, code, message, headers, new_url)


def download(url: str, limit: int) -> bytes:
	"""Fetch one bounded official resource with certificate validation and a timeout."""
	validate_url(url)
	time.sleep(random.random())
	request = urllib.request.Request(url, headers={"User-Agent": "djot-slide-builder/1.0"})
	opener = urllib.request.build_opener(WeatherRedirectHandler())
	with opener.open(request, timeout=30) as response:
		validate_url(response.url)
		data = response.read(limit + 1)
	if len(data) > limit:
		raise ValueError(f"Weather resource exceeds {limit} bytes: {url}")
	return data


def weather_stories(data: bytes) -> list[dict[str, str]]:
	"""Read every published graphic and its own description, in tab order."""
	root = lxml.html.fromstring(data, parser=lxml.html.HTMLParser(no_network=True))
	tabs = root.xpath('//*[@id="tabs"]')
	if len(tabs) != 1:
		raise ValueError("Expected one NWS weather-story tab container; decks unchanged")
	panels = tabs[0].find_class("c-tab")
	titles = tabs[0].find_class("c-tabs-nav__link")
	if not panels or len(panels) != len(titles):
		raise ValueError("Expected matching NWS story titles and panels; decks unchanged")
	return [weather_story(panel, title.text_content()) for panel, title in zip(panels, titles)]


def weather_story(panel: object, title: str) -> dict[str, str]:
	"""Read one graphic and its complete description."""
	graphics = panel.find_class("graphicast")
	if len(graphics) != 1:
		raise ValueError("Expected one graphic in the displayed NWS story; decks unchanged")
	images = graphics[0].xpath('.//div[@class="image"]/img[@src]')
	descriptions = graphics[0].find_class("description")
	if len(images) != 1 or len(descriptions) != 1:
		raise ValueError("Expected a weather image and its description; decks unchanged")
	# A line break separates words even when the source HTML has no surrounding spaces.
	for line_break in descriptions[0].xpath(".//br"):
		line_break.tail = " " + (line_break.tail or "")
	title = " ".join(title.split())
	caption = " ".join(descriptions[0].text_content().split())
	if not title or not caption:
		raise ValueError("Weather story has an empty title or description; decks unchanged")
	image_url = urllib.parse.urljoin(PAGE_URL, images[0].attrib["src"])
	validate_url(image_url)
	story = {"title": title, "caption": caption, "image_url": image_url}
	return story


def djot_text(value: str) -> str:
	"""Keep fetched text literal, ASCII-authored, and separate from Djot structure."""
	value = value.translate(str.maketrans({"\u2018": "'", "\u2019": "'", "\u201c": '"', "\u201d": '"'}))
	encoded = "".join(char if char.isascii() and (char.isalnum() or char == " ")
		else f"&#{ord(char)};" for char in value)
	return encoded


def weather_slide(story: dict[str, str], image_name: str, retrieved_on: datetime.date) -> str:
	"""Keep the forecast in the caption and its dated source in the citation footer."""
	slide = "=== layout: big-image\n\n@image\n\n"
	slide += f"![{djot_text(story['title'])}](repo:{SHARED_WEATHER_ASSET_PATH}{image_name})\n\n"
	slide += f"@caption\n\n{djot_text(story['caption'])}\n\n"
	date = retrieved_on.strftime("%b %d, %Y")
	slide += f"@citation\n\nNWS Chicago, retrieved {date}: {PAGE_URL}\n\n"
	return slide


def update_source(source: str, slide: str) -> str:
	"""Replace managed weather slides immediately before the icebreaker."""
	parts = re.split(r"(?m)(?=^===\s+(?:layout|include):)", source)
	parts = [part for part in parts if WEATHER_ASSET_PATH not in part and not STORY_CITATION.search(part)]
	anchors = [index for index, part in enumerate(parts) if re.search(
		r"(?im)^# .*\b(?:breakout room chat|ice[ -]?breaker)\b",
		re.split(r"(?m)^@speaker-notes\r?$", part, maxsplit=1)[0])]
	if len(anchors) != 1:
		raise ValueError(f"Expected one icebreaker slide, found {len(anchors)}; decks unchanged")
	parts.insert(anchors[0], slide)
	return "".join(parts)


def announcement_paths(selectors: list[str]) -> list[pathlib.Path]:
	"""Select explicit announcement files or matching files below lecture folders."""
	paths = set()
	for selector in selectors:
		path = pathlib.Path(selector)
		if not path.exists():
			raise ValueError(f"Path does not exist: {path}")
		candidates = path.rglob("*.djot") if path.is_dir() else [path]
		matches = [item for item in candidates if re.match(r"lect\d+a[-_]", item.name)
			and "announcements" in item.stem and item.suffix == ".djot"]
		if not matches:
			raise ValueError(f"No lect##a announcement decks found: {path}")
		paths.update(item.resolve() for item in matches)
	return sorted(paths)


def snapshot_names(asset_dir: pathlib.Path, images: list[bytes],
		retrieved_on: datetime.date) -> dict[bytes, str]:
	"""Reuse identical snapshots for the date and assign free letters in story order."""
	names = {}
	free_names = []
	for suffix in string.ascii_lowercase:
		path = asset_dir / f"{retrieved_on:%Y%m%d}{suffix}.webp"
		try:
			existing = path.read_bytes()
		except FileNotFoundError:
			free_names.append(path.name)
		else:
			if existing in images:
				names.setdefault(existing, path.name)
	available_names = iter(free_names)
	for image_data in images:
		if image_data in names:
			continue
		name = next(available_names, None)
		if name is None:
			raise ValueError(f"All weather snapshot names for {retrieved_on} are in use; decks unchanged")
		names[image_data] = name
	return names


def refresh(paths: list[pathlib.Path], write: bool, retrieved_on: datetime.date) -> None:
	"""Validate the forecast and every insertion point before saving any selected deck."""
	stories = weather_stories(download(PAGE_URL, 2_000_000))
	images = []
	for story in stories:
		image_data = download(story["image_url"], 10_000_000)
		with PIL.Image.open(io.BytesIO(image_data)) as image:
			if image.format != "PNG":
				raise ValueError("NWS weather graphic must be a PNG; decks unchanged")
			image.verify()
		# ASVS 5.2.2: validate the downloaded PNG before re-encoding the saved snapshot.
		with PIL.Image.open(io.BytesIO(image_data)) as image:
			encoded = io.BytesIO()
			image.save(encoded, format="WEBP", quality=90)
		images.append(encoded.getvalue())
	decks_by_asset_dir = {}
	for path in paths:
		asset_dir = slide_lib.djot_sources.repository_root(path) / SHARED_WEATHER_ASSET_PATH
		decks_by_asset_dir.setdefault(asset_dir, []).append(path)
	snapshots = {}
	updates = []
	for asset_dir, decks in decks_by_asset_dir.items():
		names = snapshot_names(asset_dir, images, retrieved_on)
		snapshots[asset_dir] = names
		slide = "".join(weather_slide(story, names[image_data], retrieved_on)
			for story, image_data in zip(stories, images))
		for path in decks:
			source = path.read_text(encoding="utf-8")
			updated = update_source(source, slide)
			updates.append((path, updated))
			print(f"{path.name}: {len(stories)} weather stories (retrieved {retrieved_on})")
			print("".join(difflib.unified_diff(source.splitlines(keepends=True),
				updated.splitlines(keepends=True), fromfile=str(path), tofile=str(path))), end="")
	if not write:
		print("Preview only. Run again with --write to save the weather story and graphic.")
		return
	for asset_dir, names in snapshots.items():
		asset_dir.mkdir(parents=True, exist_ok=True)
		with tempfile.TemporaryDirectory(dir=asset_dir) as directory:
			for image_data, image_name in names.items():
				staged = pathlib.Path(directory) / image_name
				staged.write_bytes(image_data)
				destination = asset_dir / image_name
				try:
					destination.hardlink_to(staged)
				except FileExistsError:
					if destination.read_bytes() != image_data:
						raise ValueError(f"Weather snapshot name collision: {destination}; decks unchanged")
	for path, updated in updates:
		path.write_text(updated, encoding="utf-8")
		print(f"Updated {path}")


def parse_args() -> argparse.Namespace:
	"""Read announcement selectors and the explicit save flag."""
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("decks", nargs="+", help="lect##a Djot files or lecture folders")
	parser.add_argument("--write", action="store_true", help="save changes (default: show diff)")
	return parser.parse_args()


def main() -> None:
	"""Capture today's published weather story only when explicitly invoked."""
	args = parse_args()
	retrieved_on = datetime.datetime.now(zoneinfo.ZoneInfo("America/Chicago")).date()
	refresh(announcement_paths(args.decks), args.write, retrieved_on)


if __name__ == "__main__":
	main()
