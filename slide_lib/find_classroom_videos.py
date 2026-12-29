"""Inventory classroom video references and optionally search YouTube for uncovered topics."""

# Standard Library
import re
import sys
import json
import time
import random
import pathlib
import argparse
import subprocess
import collections.abc

VIDEO_LINK = re.compile(
	r"(?:youtu\.be/|youtube\.com/(?:watch\?[^\s)]*?\bv=|shorts/|embed/|live/))"
	r"([A-Za-z0-9_-]{11})(?![A-Za-z0-9_-])"
)
MOVIE_ID = re.compile(r"-([A-Za-z0-9_-]{11})(?:-norm)?(?:\.yt\d*)?$")
MEDIA = {".mkv", ".mp4", ".mov", ".m4v", ".mpg", ".mpeg", ".avi", ".webm"}


#============================================
def inventory(lecture: pathlib.Path, movies: pathlib.Path | None) -> set:
	"""Print local evidence for review and collect known IDs without network access."""
	folder = lecture / "djot"
	sources = sorted(folder.rglob("*.djot"))
	if not sources:
		raise ValueError(f"No Djot sources found under {folder}")
	known = set()
	for source in sources:
		heading = ""
		for number, line in enumerate(source.read_text(encoding="utf-8").splitlines(), 1):
			if line.startswith("# "):
				heading = line[2:]
			ids = set(VIDEO_LINK.findall(line))
			known.update(ids)
			if ids or re.search(r"\b(?:videos?|movies?|vimeo|youtube|films?)\b|youtube_", line, re.I):
				print(f"{source}:{number} {heading} | {line.strip()}")
	if movies is not None:
		if not movies.is_dir():
			raise NotADirectoryError(movies)
		for path in sorted(movies.rglob("*")):
			if path.suffix.lower() in MEDIA and path.is_file() and not path.name.startswith("._"):
				print(f"Local movie: {path.relative_to(movies)}")
				match = MOVIE_ID.search(path.stem)
				if match:
					known.add(match[1])
	return known


#============================================
def search(query: str) -> list:
	"""Fetch only the first page of metadata for an explicit public search phrase."""
	time.sleep(random.random())
	command = [
		sys.executable, "-m", "yt_dlp", "--ignore-config", "--no-cache-dir",
		"--flat-playlist", "--skip-download", "--dump-json", "--", f"ytsearch10:{query}",
	]
	result = subprocess.run(command, check=True, stdout=subprocess.PIPE,
		encoding="utf-8", timeout=90)
	entries = [json.loads(line) for line in result.stdout.splitlines() if line.strip()]
	return entries


#============================================
def candidates(queries: list, known: set) -> collections.abc.Iterator:
	"""Report each result once. A local match alone says nothing about classroom use."""
	seen = set()
	for query in queries:
		for item in search(query):
			identifier = item["id"]
			if identifier in seen or not re.fullmatch(r"[A-Za-z0-9_-]{11}", identifier):
				continue
			seen.add(identifier)
			yield {
				"query": query, "title": item["title"], "channel": item.get("channel"),
				"url": f"https://www.youtube.com/watch?v={identifier}",
				"known_id": identifier in known,
				"seconds": item.get("duration"), "upload_date": item.get("upload_date"),
			}


#============================================
def parse_args() -> argparse.Namespace:
	"""Require a lecture folder even when searching, so existing coverage comes first."""
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("lecture", type=pathlib.Path, help="Lecture folder containing djot/")
	parser.add_argument("--movies", type=pathlib.Path, help="Optional local movie directory")
	parser.add_argument("--query", action="append", help="Public YouTube search phrase (repeatable)")
	return parser.parse_args()


#============================================
def main() -> None:
	"""List coverage first and search only on explicit request."""
	args = parse_args()
	known = inventory(args.lecture, args.movies)
	print(f"Known YouTube IDs: {len(known)}. Check titles and topics for other overlaps.")
	if args.query:
		print("Unverified search metadata:")
		for item in candidates(args.query, known):
			print(json.dumps(item))


if __name__ == "__main__":
	main()
