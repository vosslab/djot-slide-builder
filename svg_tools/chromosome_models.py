"""Validated chromosome material models and bounded rearrangement operations."""

import dataclasses
import math
import pathlib
import re


__all__ = (
	'Centromere',
	'CentromereStyle',
	'Chromosome',
	'ChromosomeLayout',
	'Cytoband',
	'Segment',
	'SegmentAnchor',
	'delete_segments',
	'read_cytobands',
	'reciprocal_translocation',
)


#============================================
def _finite(value: float) -> bool:
	return (isinstance(value, (int, float)) and not isinstance(value, bool)
		and math.isfinite(value))


#============================================
def _positive(value: float) -> bool:
	return _finite(value) and value > 0


#============================================
@dataclasses.dataclass(frozen=True)
class Segment:
	"""An immutable colored region; biological bands are explicit regions."""

	label: str
	color: str
	length: float = 64

	def __post_init__(self) -> None:
		if (not isinstance(self.label, str) or not isinstance(self.color, str)
			or not re.fullmatch(r'#[0-9A-Fa-f]{6}', self.color)):
			raise ValueError('Regions need string labels and six-digit hex fills')
		if any((ord(char) < 32 and char not in '\t\n\r')
			or 0xD800 <= ord(char) <= 0xDFFF or ord(char) in (0xFFFE, 0xFFFF)
			for char in self.label):
			raise ValueError('Labels must contain XML-safe characters')
		if not _positive(self.length):
			raise ValueError('Segment length must be finite and positive')


#============================================
@dataclasses.dataclass(frozen=True)
class Centromere:
	"""A chromosome attachment site after a region; terminal sites are allowed."""

	after: int
	active: bool = True
	label: str | None = None


#============================================
@dataclasses.dataclass(frozen=True)
class CentromereStyle:
	"""Optional label and face color for a centromere collar."""

	label: str | None = None
	fill: str | None = None

	def __post_init__(self) -> None:
		if self.label is not None and not isinstance(self.label, str):
			raise ValueError('Centromere label must be a string')
		if self.fill is not None and (not isinstance(self.fill, str)
			or not re.fullmatch(r'#[0-9A-Fa-f]{6}', self.fill)):
			raise ValueError('Centromere fill must be a six-digit hex color')


#============================================
@dataclasses.dataclass(frozen=True)
class Chromosome:
	"""Ordered regions and their structurally independent centromere sites."""

	segments: tuple[Segment, ...]
	centromeres: tuple[Centromere, ...] = ()

	def __post_init__(self) -> None:
		object.__setattr__(self, 'segments', tuple(self.segments))
		if not self.segments or not all(isinstance(segment, Segment) for segment in self.segments):
			raise ValueError('Supply nonempty Segment values')
		if not math.isfinite(sum(segment.length for segment in self.segments)):
			raise ValueError('Total segment length must be finite')
		object.__setattr__(self, 'centromeres', tuple(self.centromeres))
		if (not all(isinstance(site, Centromere) for site in self.centromeres)
			or len({site.after for site in self.centromeres}) != len(self.centromeres)
			or any(type(site.after) is not int or not 0 <= site.after <= len(self.segments)
				or type(site.active) is not bool
				or site.label is not None and not isinstance(site.label, str)
				for site in self.centromeres)):
			raise ValueError('Centromere sites must be distinct valid boundaries')


#============================================
@dataclasses.dataclass(frozen=True)
class Cytoband:
	"""Original half-open source interval, linked to its immutable Segment by identity."""

	chromosome: str
	start: int
	end: int
	stain: str
	segment: Segment


@dataclasses.dataclass(frozen=True)
class SegmentAnchor:
	"""Page-coordinate centerline endpoints and conservative painted annotation bounds."""

	segment: Segment
	sister: int
	start: tuple[float, float]
	end: tuple[float, float]
	bounds: tuple[float, float, float, float]


@dataclasses.dataclass(frozen=True)
class ChromosomeLayout:
	"""Filled envelope and annotation geometry; caller reserves outline stroke margins."""

	svg: str
	width: float
	height: float
	boundaries: tuple[tuple[float, float], ...]
	segments: tuple[SegmentAnchor, ...]
	centromere: tuple[float, float] | None
	marker_bounds: tuple[float, float, float, float] | None
	bounds: tuple[float, float, float, float]


#============================================
def read_cytobands(path: pathlib.Path) -> tuple[Chromosome, tuple[Cytoband, ...]]:
	"""Read one intact UCSC full map, starting at zero, with adjacent p/q acen rows.

	G-positive stains darken monotonically; acen is lavender, gvar pale blue and
	stalk teal. These last fills indicate stain categories, not extra anatomy.
	"""
	fills = {'gneg': '#FFFFFF', 'gpos25': '#C0C0C0', 'gpos50': '#808080',
		'gpos75': '#404040', 'gpos100': '#151515', 'acen': '#D9C9EF',
		'gvar': '#C1E7EE', 'stalk': '#72B9A5'}
	records = []
	addresses = set()
	previous = 0
	for line in path.read_text(encoding='ascii').splitlines():
		fields = line.split('\t')
		if len(fields) != 5:
			raise ValueError('Cytobands require five tab-separated fields')
		chromosome, start_text, end_text, address, stain = fields
		if (not re.fullmatch(r'chr[A-Za-z0-9]+', chromosome)
			or not start_text.isdecimal() or not end_text.isdecimal()
			or not re.fullmatch(r'[pq][1-9][0-9]*(?:\.[1-9][0-9]*)?', address)
			or stain not in fills or address in addresses):
			raise ValueError('Unsupported cytoband chromosome, interval, address or stain')
		start, end = int(start_text), int(end_text)
		if (start != previous or end <= start
			or records and chromosome != records[0].chromosome):
			raise ValueError('Cytobands must be contiguous ordered intervals on one chromosome')
		segment = Segment(address, fills[stain], end-start)
		records.append(Cytoband(chromosome, start, end, stain, segment))
		addresses.add(address)
		previous = end
	acen = [index for index, record in enumerate(records) if record.stain == 'acen']
	if (len(acen) != 2 or acen[1] != acen[0]+1
		or any(not row.segment.label.startswith('p') for row in records[:acen[1]])
		or any(not row.segment.label.startswith('q') for row in records[acen[1]:])):
		raise ValueError('An intact map needs p then q arms and adjacent p/q acen rows')
	model = Chromosome(tuple(record.segment for record in records), (Centromere(acen[1]),))
	return model, tuple(records)


#============================================
def delete_segments(chromosome: Chromosome, start: int, stop: int) -> Chromosome:
	"""Remove an internal half-open range within one arm, retaining segment identity."""
	if type(start) is not int or type(stop) is not int or not 0 < start < stop < len(chromosome.segments):
		raise ValueError('Deletion must be a nonempty internal segment range')
	if any(start < site.after < stop for site in chromosome.centromeres):
		raise ValueError('Deletion cannot cross the centromere')
	sites = tuple(Centromere(site.after-(stop-start) if stop <= site.after else site.after,
		site.active, site.label) for site in chromosome.centromeres)
	return Chromosome(chromosome.segments[:start] + chromosome.segments[stop:], sites)


#============================================
def reciprocal_translocation(left: Chromosome, left_cut: int,
	right: Chromosome, right_cut: int) -> tuple[Chromosome, Chromosome]:
	"""Exchange ordered right tails distal to each known centromere."""
	for parent, cut in ((left, left_cut), (right, right_cut)):
		if (not parent.centromeres or type(cut) is not int
			or not all(site.after < cut for site in parent.centromeres)):
			raise ValueError('Tail cuts must be internal and distal to a known centromere')
	products = (
		Chromosome(left.segments[:left_cut] + right.segments[right_cut:], left.centromeres),
		Chromosome(right.segments[:right_cut] + left.segments[left_cut:], right.centromeres),
	)
	return products
