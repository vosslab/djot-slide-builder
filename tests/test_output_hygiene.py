"""Protect source decks from deletion during output cleanup."""

import pathlib

import pytest


def test_output_contains_no_djot_files() -> None:
	"""Scan the local output tree, including generated files ignored by version control."""
	root = pathlib.Path(__file__).resolve().parents[1]
	drift = sorted(path.relative_to(root).as_posix() for path in (root / "output").rglob("*")
		if path.suffix.lower() == ".djot" and path.is_file())
	if drift:
		pytest.fail("Djot files in disposable output/. Move sources and their assets to the "
			"course or prototype/ before cleanup and fix the writer's destination.\n"
			+ "\n".join(drift), pytrace=False)
