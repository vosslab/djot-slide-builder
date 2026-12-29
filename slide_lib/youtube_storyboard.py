"""Sample YouTube timeline images without fetching audio or video."""

import io
import json
import math
import subprocess
import sys
import urllib.parse
import urllib.request

import PIL.Image

import slide_lib.make_youtube_slide


#============================================
def metadata(identifier: str) -> dict:
	"""Read fresh signed thumbnail URLs. Ignore user download settings."""
	url = f"https://www.youtube.com/watch?v={identifier}"
	result = subprocess.run([sys.executable, "-m", "yt_dlp", "--ignore-config",
		"--no-cache-dir", "--skip-download", "--no-playlist", "--dump-single-json", url],
		text=True, capture_output=True, timeout=90, check=True)
	info = json.loads(result.stdout)
	if info["id"] != identifier:
		raise ValueError("Unexpected YouTube ID")
	return info


#============================================
def samples(board: dict, start: int, stop: int) -> list:
	"""Return up to nine distinct tile indices and approximate seconds in [start, stop)."""
	# yt-dlp averages over the partial last sheet. Recover the usual whole-second cadence.
	step = max(1, round(1 / board["fps"]))
	count = round(sum(item["duration"] for item in board["fragments"]) * board["fps"])
	first = math.ceil(start / step)
	last = min(count - 1, (stop - 1) // step)
	size = min(9, last - first + 1)
	indices = [first + round(k * (last - first) / max(1, size - 1)) for k in range(size)]
	return [(index, index * step) for index in indices]


#============================================
def validate_sheet_url(url: str) -> None:
	"""Only accept YouTube storyboard images, never media streams."""
	parts = urllib.parse.urlsplit(url)
	if (parts.scheme != "https" or not parts.hostname or not parts.hostname.endswith(".ytimg.com")
			or not parts.path.startswith("/sb/")):
		raise ValueError("Unexpected storyboard host or path")


class StoryboardRedirect(urllib.request.HTTPRedirectHandler):
	"""Apply the same storyboard restrictions before following each redirect."""

	def redirect_request(self, request: object, response: object, code: int, message: str,
			headers: object, new_url: str) -> object:
		validate_sheet_url(new_url)
		return super().redirect_request(request, response, code, message, headers, new_url)


#============================================
def fetch_sheet(url: str) -> PIL.Image.Image:
	"""Fetch a bounded storyboard image."""
	validate_sheet_url(url)
	opener = urllib.request.build_opener(StoryboardRedirect())
	with opener.open(url, timeout=15) as response:
		data = response.read(8_000_001)
	if len(data) > 8_000_000:
		raise ValueError("Oversized storyboard sheet")
	return PIL.Image.open(io.BytesIO(data))


#============================================
def tiles(board: dict, start: int, stop: int) -> list:
	"""Fetch each needed sheet once and crop its row-major tiles, including partial sheets."""
	width, height = board["width"], board["height"]
	cols, rows = board["columns"], board["rows"]
	frames = []
	current = -1
	for index, seconds in samples(board, start, stop):
		number, offset = divmod(index, rows * cols)
		if number != current:
			sheet = fetch_sheet(board["fragments"][number]["url"])
			current = number
		row, col = divmod(offset, cols)
		box = (col * width, row * height, (col + 1) * width, (row + 1) * height)
		if box[2] > sheet.width or box[3] > sheet.height:
			raise ValueError("Storyboard dimensions do not match metadata")
		buffer = io.BytesIO()
		sheet.crop(box).convert("RGB").save(buffer, "JPEG", quality=92)
		frames.append((seconds, buffer.getvalue()))
	return frames


#============================================
def preview(identifier: str, start: int, stop: int) -> list:
	"""Leave an explicit gap when timeline images are unavailable."""
	identifier = slide_lib.make_youtube_slide.video_id(identifier)
	if not 0 <= start < stop:
		raise ValueError("Invalid excerpt interval")
	try:
		info = metadata(identifier)
		boards = [item for item in info["formats"] if item.get("protocol") == "mhtml"
			and item.get("format_note") == "storyboard" and item.get("fragments")
			and item.get("fps") and item["width"] >= 120]
		if boards:
			return tiles(max(boards, key=lambda item: item["width"]), start, stop)
	except (subprocess.SubprocessError, OSError, ValueError) as error:
		print(f"{identifier}: storyboard unavailable ({error})", file=sys.stderr)
	return []
