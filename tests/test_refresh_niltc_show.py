"""Behavior checks for the NILTC announcement refresh."""

import datetime
import pathlib

import PIL.Image
import pytest

import slide_lib.refresh_niltc_show as refresh


SCHEDULE = b"""<article><h2>Glenside Library</h2>
<p>December 12, 2026 - 9:00a - 5:00p<br>December 13, 2026 &mdash; 1:00p &ndash; 5:00p</p>
<p>25 E Fullerton Ave<br>Glendale Heights, IL 60139</p>
<h2>Glenside Library</h2><p>December 12, 2027</p><p>25 E Fullerton Ave<br>Glendale Heights, IL 60139</p></article>"""


def test_same_venue_rollover_preserves_older_flyer(tmp_path: pathlib.Path, monkeypatch: pytest.MonkeyPatch) -> None:
	(tmp_path / "deck_tools.py").touch()
	(tmp_path / "slide_lib").mkdir()
	deck = tmp_path / "lect13a-announcements.djot"
	source = "=== layout: section\n\n# General Announcements\n\n=== layout: theend\n\n# THE END\n"
	deck.write_text(source)
	flyer = tmp_path / "poster.png"
	PIL.Image.new("RGB", (10, 10), "red").save(flyer)
	monkeypatch.setattr(refresh, "download", lambda url, limit: SCHEDULE)
	monkeypatch.setattr(refresh, "public_flyer", lambda show: None)
	last_day = datetime.date(2026, 12, 13)
	refresh.refresh([deck], False, flyer, last_day)
	assert deck.read_text() == source
	assert not (tmp_path / refresh.ASSETS).exists()
	refresh.refresh([deck], True, flyer, last_day)
	first = deck.read_text()
	snapshot, = (tmp_path / refresh.ASSETS).glob("*.webp")
	assert "*Sat, Dec 12* from 9am to 5pm" in first
	assert "*Sun, Dec 13* from 1pm to 4pm" in first
	assert refresh.PAGE_URL in first.splitlines()
	assert "@speaker-notes\n\nDecember 12, 2026\nDecember 13, 2026" in first
	assert snapshot.name in first
	assert first.index("General Announcements") < first.index(refresh.TITLE) < first.index("THE END")
	refresh.refresh([deck], True, None, last_day)
	assert deck.read_text() == first
	refresh.refresh([deck], True, None, last_day + datetime.timedelta(days=1))
	assert snapshot.name not in deck.read_text()
	assert snapshot.is_file()
	assert "2027" in deck.read_text()


def test_public_flyer_requires_venue_and_date_for_one_image() -> None:
	show = refresh.next_show(SCHEDULE, datetime.date(2026, 12, 12))
	url = "https://scontent.xx.fbcdn.net/show.jpg"
	page = f'<div><img alt="Glenside Library 12/12 LEGO show" src="{url}"></div>'
	assert refresh.facebook_flyer_url(page.encode(), show) == url
	assert refresh.facebook_flyer_url(page.replace("12/12", "11/12").encode(), show) is None
	assert refresh.facebook_flyer_url(page.replace("xx.fbcdn.net", "evilfbcdn.net").encode(), show) is None
