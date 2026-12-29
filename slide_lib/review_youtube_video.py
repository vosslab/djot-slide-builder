"""Print metadata and timestamped English captions for one agent-selected YouTube video."""

# Standard Library
import re
import sys
import html
import time
import random
import pathlib
import argparse
import tempfile
import subprocess

# Local modules
import slide_lib.make_youtube_slide


#============================================
def seconds(timestamp: str) -> float:
	"""Read either minutes or hours from a WebVTT timestamp."""
	total = 0.0
	for part in timestamp.split(":"):
		total = total * 60 + float(part)
	return total


#============================================
def transcript(vtt: str) -> str:
	"""Consolidate rolling YouTube captions into short timestamped paragraphs."""
	paragraphs = []
	paragraph_start = 0.0
	timestamp = r"((?:\d+:)?\d{2}:\d{2}\.\d{3})"
	cue = re.compile(timestamp + r"\s+-->\s+" + timestamp)
	previous = []
	last_end = -1
	for block in re.split(r"\n[ \t]*\n", vtt.replace("\r\n", "\n").strip()):
		lines = block.splitlines()
		if not lines or lines[0].startswith(("WEBVTT", "NOTE", "STYLE", "REGION")):
			continue
		if "-->" not in lines[0]:
			lines = lines[1:]  # Optional cue identifier.
		if not lines:
			continue
		timing = cue.match(lines[0])
		if not timing:
			continue
		start, end = timing.groups()
		text = re.sub(r"<[^>]+>", "", " ".join(lines[1:]))
		words = html.unescape(text).split()
		if not words:
			continue
		# Adjacent rolling cues carry the end of the last cue into the next one.
		start_time = seconds(start)
		gap = start_time - last_end
		new_words = words
		if gap <= 0.05:
			for size in range(min(len(previous), len(words)), 0, -1):
				if previous[-size:] == words[:size]:
					new_words = words[size:]
					break
		previous = words
		last_end = seconds(end)
		if not new_words:
			continue
		if not paragraphs or gap >= 2 or start_time - paragraph_start >= 30:
			paragraph_start = start_time
			paragraphs.append([f"[{start}]"])
		paragraphs[-1].extend(new_words)
	result = "\n".join(" ".join(line) for line in paragraphs)
	return result


#============================================
def review(video: str) -> None:
	"""Use an isolated directory so an old transcript cannot be mistaken for a new one."""
	identifier = slide_lib.make_youtube_slide.video_id(video)
	url = f"https://www.youtube.com/watch?v={identifier}"
	scratch = pathlib.Path(__file__).resolve().parents[1] / "_temp"
	scratch.mkdir(exist_ok=True)
	with tempfile.TemporaryDirectory(prefix="video_review_", dir=scratch) as directory:
		command = [
			sys.executable, "-m", "yt_dlp", "--ignore-config", "--no-cache-dir",
			"--no-playlist", "--skip-download", "--no-simulate",
			"--write-subs", "--write-auto-subs", "--sub-langs", "en", "--sub-format", "vtt",
			"--output", "review.%(ext)s",
			"--print", "%(.{id,title,channel,duration,upload_date,webpage_url})j", "--", url,
		]
		time.sleep(random.random())
		result = subprocess.run(command, cwd=directory, check=True, stdout=subprocess.PIPE,
			encoding="utf-8", timeout=90)
		print(result.stdout.strip())
		captions = pathlib.Path(directory) / "review.en.vtt"
		content = transcript(captions.read_text(encoding="utf-8")) if captions.is_file() else ""
		if content:
			print("English captions (possibly automatic):")
			print(content)
		else:
			print("No English captions returned. Review playback before recommending.")


#============================================
def main() -> None:
	"""Accept the same single-video references as the slide generator."""
	parser = argparse.ArgumentParser(description=__doc__)
	parser.add_argument("video", help="YouTube ID, watch URL or youtu.be link")
	args = parser.parse_args()
	review(args.video)


if __name__ == "__main__":
	main()
