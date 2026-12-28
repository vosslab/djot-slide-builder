"""Refresh one classroom vote from a single trusted Blackboard MC record."""

import difflib
import pathlib
import re
import tempfile

import lxml.html

import slide_lib.bpq.content
import slide_lib.bpq.figure


#============================================
def record(bank: pathlib.Path, number: int) -> tuple[str, str, list[str], int]:
	"""Keep the exact row, displayed order and sole correct index together."""
	rows = [line for line in bank.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
	if not 1 <= number <= len(rows):
		raise ValueError(f"Choose a record from 1 to {len(rows)}.")
	row = rows[number - 1]
	fields = row.split("\t")
	if fields[0] != "MC" or len(fields) % 2 or not 6 <= len(fields) <= 54:
		raise ValueError("Expected a BPQ MC record with 2 to 26 choices.")
	flags = fields[3::2]
	if flags.count("Correct") != 1 or set(flags) != {"Correct", "Incorrect"}:
		raise ValueError("Expected exactly one Correct choice and remaining Incorrect choices.")
	return row, fields[1], fields[2::2], flags.index("Correct")


#============================================
def replace_tables(deck: str, node: lxml.html.HtmlElement) -> str:
	"""Distribute a data table across the existing paired panels in reading order."""
	for cell in node.xpath(".//td | .//th | .//span"):
		style = cell.get("style", "")
		properties = {rule.partition(":")[0].strip() for rule in style.split(";") if rule.strip()}
		if properties - {"padding", "border", "font-size", "font-family"}:
			raise ValueError("Review table CSS before simplifying the data.")
		cell.attrib.pop("style", None)
	lines = slide_lib.bpq.content.table(node).replace("&#160;", "").splitlines()
	if len(node.xpath(".//tr")[0]) != 2:
		raise ValueError("Check the headings before changing the two-column table.")
	mid = 2 + (len(lines) - 1) // 2
	for side, rows in (("left", lines[2:mid]), ("right", lines[mid:])):
		pattern = rf'(?m)^(\{{[^\n]*table-group="bpq-{side}"\}}\n(?:\|[^\n]*\n){{2}})(?:\|[^\n]*\n)+'
		block = "\n".join(rows) + "\n"
		deck, count = re.subn(pattern, lambda match: match[1] + block, deck)
		if count != 1 or not rows:
			raise ValueError("Expected a paired bpq-left and bpq-right data workspace.")
	return deck


#============================================
def update_vote(deck: str, stem: str, choices: list[str], key: int) -> str:
	"""Update only the vote, preserving instructor notes, attribution and follow-up."""
	root = lxml.html.fragment_fromstring(stem, create_parent="div")
	if len(root) and root[0].tag == "p" and re.fullmatch(
			r"[0-9a-fA-F]{4}_[0-9a-fA-F]{4}", root[0].text_content()):
		root.remove(root[0])
	tables = root.xpath(".//table")
	has_data = 'table-group="bpq-left"' in deck
	image = re.search(r"(?m)^@question\n\n(!\[.*?\]\(.*?\))$", deck)
	if len(tables) != int(has_data) + int(bool(image)) or len(tables) > 1:
		raise ValueError("The record and subdeck must agree on a single data table or drawing.")
	if tables:
		if has_data:
			deck = replace_tables(deck, tables[0])
		tables[0].drop_tree()
	# These table records start with context followed by a separate question.
	if tables:
		paragraphs = root.xpath("./p")
		if not paragraphs or any(child.tag not in ("p", "br") for child in root):
			raise ValueError("Expected a question paragraph after the table.")
		for intro in paragraphs[:-1]:
			print("Review context on the evidence slide:", intro.text_content())
		prompt = slide_lib.bpq.content.inline(paragraphs[-1])
	else:
		prompt = slide_lib.bpq.content.convert((root.text or "") +
			"".join(lxml.html.tostring(child, encoding="unicode") for child in root))
	if has_data:
		prompt = prompt.replace("table (_above_)", "preceding table")
	items = [slide_lib.bpq.content.convert(field) for field in choices]
	if not prompt.strip() or len(set(items)) != len(items) or any(
			not item or "\n" in item for item in items):
		raise ValueError("Check the prompt and choice formatting before refreshing.")
	letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
	lines = [f"- {letters[i]}. {item}" for i, item in enumerate(items)]
	content = (image[1] + "\n\n" if image else "") + prompt.strip() + "\n\n" + "\n".join(lines)
	answer = f"{letters[key]}. {items[key]}"
	pattern = r"(?ms)^@question\n(?:(?!^@|^=== ).)*^@answer\n.*?(?=^@|^=== |\Z)"
	if deck.count("=== layout: multiple-choice") != 1 or len(re.findall(pattern, deck)) != 1:
		raise ValueError("Expected one multiple-choice vote with @question and @answer.")
	return re.sub(pattern, lambda match: f"@question\n\n{content}\n\n@answer\n\n{answer}\n\n", deck)


#============================================
def refresh(deck: pathlib.Path, bank: pathlib.Path, number: int, write: bool,
		checkout: pathlib.Path) -> None:
	"""Preview a replacement in scratch storage, or install the reviewed content."""
	if deck.suffix != ".djot" or deck.parent.name != "bpq":
		raise ValueError("Specify one lecture-local bpq/<name>.djot subdeck.")
	row, stem, choices, key = record(bank, number)
	before = deck.read_text(encoding="utf-8")
	after = update_vote(before, stem, choices, key)
	scratch = pathlib.Path("_temp")
	scratch.mkdir(exist_ok=True)
	stage = pathlib.Path(tempfile.mkdtemp(prefix=f"{deck.stem}-", dir=scratch))
	print(f"Review files: {stage}")
	(stage / deck.name).write_text(after, encoding="utf-8")
	print("".join(difflib.unified_diff(before.splitlines(True), after.splitlines(True),
		fromfile=str(deck), tofile=str(stage / deck.name))))
	files = []
	drawing = re.search(r"(?m)^@question\n\n!\[.*?\]\((.*?)\)$", after)
	if drawing:
		name = pathlib.Path(drawing[1])
		if name.parent != pathlib.Path("assets/bpq") / deck.stem or not name.name.endswith(".drawn.svg"):
			raise ValueError("Use a dedicated assets/bpq/<problem>/<name>.drawn.svg drawing.")
		html = stage / "stem.html"
		html.write_text(stem, encoding="utf-8")
		target = deck.parent.parent / name
		if not target.resolve().is_relative_to(deck.parent.parent.resolve()):
			raise ValueError("The drawing must stay within this lecture.")
		slide_lib.bpq.figure.capture(html, "table", stage / target.name, checkout)
		files.append(target)
	snapshot = deck.with_suffix(".bbq.txt")
	(stage / snapshot.name).write_text(row + "\n", encoding="utf-8")
	if write:
		for target in [*files, snapshot, deck]:
			if target.exists():
				(stage / ("previous-" + target.name)).write_bytes(target.read_bytes())
		for target in [*files, snapshot, deck]:
			(stage / target.name).replace(target)
		print(f"Updated {deck}. Check the reasoning and lint the lecture master.")
