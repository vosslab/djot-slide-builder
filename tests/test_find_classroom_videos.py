"""Keep discovery additive across deck links, movie files and repeated searches."""

import json
import pathlib
import subprocess
import unittest.mock

import pytest

import slide_lib.find_classroom_videos as finder
import slide_lib.review_youtube_video as reviewer


def test_inventory_and_search_preserve_coverage(tmp_path: pathlib.Path,
		monkeypatch: pytest.MonkeyPatch) -> None:
	"""Local matches stay visible and repeated search results appear only once."""
	sources = tmp_path / "djot"
	sources.mkdir()
	(sources / "fragment.djot").write_text(
		"https://youtu.be/aaaaaaaaaaa?t=42\nhttps://www.youtube.com/watch?v=bbbbbbbbbbb\n")
	movies = tmp_path / "movies"
	movies.mkdir()
	(movies / "clip-ccccccccccc-norm.mkv").touch()
	(movies / "news-ddddddddddd.yt.mp4").touch()
	known = finder.inventory(tmp_path, movies)
	entries = [{"id": letter * 11, "title": letter, "duration": 950} for letter in "abcde"]
	response = "\n".join(json.dumps(entry) for entry in entries)
	run = unittest.mock.Mock(return_value=subprocess.CompletedProcess([], 0, stdout=response))
	monkeypatch.setattr(subprocess, "run", run)
	monkeypatch.setattr(finder.time, "sleep", lambda seconds: None)
	results = list(finder.candidates(["topic", "other angle"], known))
	assert run.call_count == 2
	for call in run.call_args_list:
		assert "--skip-download" in call.args[0]
		assert "--ignore-config" in call.args[0]
	assert [item["title"] for item in results] == list("abcde")
	assert [item["known_id"] for item in results] == [True, True, True, True, False]
	assert results[0]["seconds"] == 950
	assert results[0]["upload_date"] is None


def test_transcript_collapses_rolling_cues_but_keeps_later_repetition() -> None:
	"""Keep a later recap and strip cue IDs, inline timing, markup and settings."""
	vtt = """WEBVTT
Kind: captions

NOTE ignore this

1
00:00:01.000 --> 00:00:03.000 align:start
Compare <c>DNA &amp; RNA</c>

00:00:03.000 --> 00:00:03.010
Compare DNA &amp; RNA

00:00:03.010 --> 00:00:05.000
DNA &amp; RNA
in <00:00:04.000><c>cells.</c>

00:00:09.000 --> 00:00:10.000
in cells.
"""
	assert reviewer.transcript(vtt) == "[00:00:01.000] Compare DNA & RNA in cells.\n[00:00:09.000] in cells."
	assert reviewer.transcript("WEBVTT\n\nNOTE empty") == ""


def test_review_isolates_caption_files_and_skips_media(monkeypatch, capsys) -> None:
	"""A second candidate without subtitles must never inherit the first transcript."""
	def fake_run(command, *, cwd, **kwargs):
		assert "--skip-download" in command and "--no-playlist" in command
		assert command[-1].startswith("https://www.youtube.com/watch?v=")
		if command[-1].endswith("aaaaaaaaaaa"):
			captions = pathlib.Path(cwd) / "review.en.vtt"
			captions.write_text("WEBVTT\n\n00:00:01.000 --> 00:00:03.000\nExample cue")
		return subprocess.CompletedProcess(command, 0, stdout='{"duration": 120}')

	monkeypatch.setattr(subprocess, "run", fake_run)
	monkeypatch.setattr(finder.time, "sleep", lambda seconds: None)
	reviewer.review("https://youtu.be/aaaaaaaaaaa?t=5")
	first = capsys.readouterr().out
	assert "00:00:01.000" in first and "Example cue" in first
	reviewer.review("bbbbbbbbbbb")
	second = capsys.readouterr().out
	assert "No English captions" in second and "Example cue" not in second
