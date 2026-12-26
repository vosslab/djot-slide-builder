"""Read artwork evidence and locate assets for the course artwork reports."""

# Standard Library
import re
import csv
import hashlib
import pathlib
import collections
import dataclasses

# Local Modules
import slide_lib.djot_sources
import slide_lib.native_model


EVIDENCE_FIELDS = ("sha256", "asset", "component", "origin", "creator", "title", "source",
	"license", "changes", "evidence", "action")
WRITING_STEM = re.compile(r"writing_(w[0-9]{2})_[a-z0-9_-]+")
DIGEST = re.compile(r"[0-9a-f]{64}")
# Masters whose public IDs differ from the standard lecture or writing number.
DECK_IDS = {
	"lect16b-cell_comm_4-response": "16B4",
	"lect16b-cell_comm_5-cell_death": "16B5",
	"writing_w00_intro_create_method": "W00-CREATE",
	"writing_w00_intro_parts_of_a_research_paper": "W00-PAPER",
	"writing_w01_w03_concept_maps": "W01-W03",
}


@dataclasses.dataclass(frozen=True)
class Evidence:
	"""One curated work or component of a composite."""
	sha256: str
	asset: str
	component: str
	origin: str
	creator: str
	title: str
	source: str
	license: str
	changes: str
	evidence: str
	action: str


#============================================
def writing_decks(course: pathlib.Path) -> list[pathlib.Path]:
	"""Find numbered writing masters, excluding their included chapter sources."""
	writing = [path for path in sorted(course.glob("WRITING_ASSIGN/djot/*.djot"))
		if WRITING_STEM.fullmatch(path.stem)]
	return slide_lib.djot_sources.root_sources(writing)


#============================================
def read_evidence(path: pathlib.Path) -> dict[str, list[Evidence]]:
	"""Reject malformed input before writing reports and collapse exact duplicate rows."""
	by_digest: dict[str, list[Evidence]] = collections.defaultdict(list)
	with path.open(encoding="utf-8-sig", newline="") as source_file:
		reader = csv.reader(source_file, delimiter="\t", strict=True)
		if tuple(next(reader, ())) != EVIDENCE_FIELDS:
			raise ValueError(f"{path}: expected evidence fields {' '.join(EVIDENCE_FIELDS)}")
		for values in reader:
			if len(values) != len(EVIDENCE_FIELDS) or any(re.search(r"[\x00-\x1f]", v) for v in values):
				raise ValueError(f"{path}:{reader.line_num}: expected single-line TSV fields")
			row = Evidence(*(value.strip() for value in values))
			if not DIGEST.fullmatch(row.sha256) or not safe_asset_name(row.asset):
				raise ValueError(f"{path}:{reader.line_num}: expected a SHA-256 and repository asset path")
			if row not in by_digest[row.sha256]:
				by_digest[row.sha256].append(row)
	return by_digest


#============================================
def safe_asset_name(value: str) -> bool:
	"""Recognize a stable repository-relative example path."""
	path = pathlib.PurePosixPath(value)
	return bool(path.parts and not path.is_absolute() and ".." not in path.parts
		and not re.search(r"[:\\]", value) and value == path.as_posix())


#============================================
def read_digest(path: pathlib.Path) -> tuple[str, str]:
	"""Fingerprint the same asset the builder uses and retain unavailable-asset diagnostics."""
	try:
		with path.open("rb") as source_file:
			return hashlib.file_digest(source_file, "sha256").hexdigest(), ""
	except FileNotFoundError:
		return "", "missing asset"
	except OSError:
		return "", "unreadable asset"


#============================================
def resolve_image(deck: slide_lib.native_model.Deck, image: slide_lib.native_model.Image,
		digests: dict[pathlib.Path, tuple[str, str]]) -> tuple[str, bool, str, str]:
	"""Resolve native local images, including a missing GIF's WebP source."""
	try:
		path, fallback = slide_lib.djot_sources.image_asset(deck, image)
	except ValueError:
		return image.source, False, "", "invalid image path"
	if not path.is_relative_to(deck.repo_root):
		return image.source, False, "", "asset outside repository"
	if path not in digests:
		digests[path] = read_digest(path)
	digest, problem = digests[path]
	return path.relative_to(deck.repo_root).as_posix(), fallback, digest, problem


#============================================
def deck_id(stem: str) -> str:
	"""Return the canonical lecture or writing ID for a master."""
	writing = WRITING_STEM.fullmatch(stem)
	short_id = writing[1] if writing else stem.split("-", 1)[0][4:]
	canonical_id = DECK_IDS.get(stem, short_id.upper())
	return canonical_id
