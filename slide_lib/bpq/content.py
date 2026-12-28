"""Convert a BPQ prose fragment or simple header table into editable Djot."""

import re

import lxml.html

import slide_lib.importers.djot_text


#============================================
def formula(node: lxml.html.HtmlElement) -> str:
	"""Linearize simple BPQ MathML fractions for editable choice lists."""
	tag = node.tag
	if tag in ("mi", "mn", "mo") and not len(node):
		token = (node.text or "").strip().replace("\u2013", "\u2212")
		text = slide_lib.importers.djot_text.djot_text(token)
		if tag == "mo" and token in ("=", "+", "\u2212") and node.getparent().tag == "math":
			return f" {text} "
		return text
	parts = [formula(child) for child in node]
	if tag in ("math", "mrow"):
		return "".join(parts)
	if tag == "mfenced" and not node.attrib:
		return "(" + "".join(parts) + ")"
	if len(parts) == 2:
		if tag == "mfrac":
			if all(part.startswith(r"\[") and part.endswith(r"\]") for part in parts):
				return f"{parts[0]} / {parts[1]}"
			return f"({parts[0]})/({parts[1]})"
		if tag in ("msub", "msup"):
			mark = "~" if tag == "msub" else "^"
			return parts[0] + mark + parts[1] + mark
	raise ValueError(f"Unsupported MathML {tag}. Check the equation manually.")


#============================================
def inline(node: lxml.html.HtmlElement) -> str:
	"""Use the presentation importer's escaping and text styles for HTML runs."""
	escape = slide_lib.importers.djot_text.djot_text
	marks = {"b": "*", "strong": "*", "em": "_", "i": "_", "sup": "^", "sub": "~"}
	text = escape(node.text or "")
	for child in node:
		if child.tag == "br":
			text += " "
		elif child.tag == "math":
			text += formula(child)
		elif child.tag == "code" and not len(child) and "`" not in (child.text or ""):
			text += "`" + (child.text or "") + "`"
		elif child.tag in marks or child.tag in ("span", "u"):
			text += inline(child)
		else:
			raise ValueError(f"Unsupported inline {child.tag}. Separate prose from artwork.")
		text += escape(child.tail or "")
	text = re.sub(r"[ \t\r\n]+", " ", text)
	if not text.strip():
		return text
	body = text.strip()
	if node.tag in marks:
		mark = marks[node.tag]
		body = f"{mark}{body}{mark}"
	if node.tag == "u":
		body = f"[{body}]{{underline=true}}"
	if node.get("style") and not re.fullmatch(r"font-family:\s*monospace;?", node.get("style")):
		color = re.fullmatch(r"\s*color\s*:\s*(#[0-9a-f]{6})\s*;?\s*", node.get("style"), re.I)
		if not color:
			raise ValueError("Only hex text colors are supported. Adapt other CSS manually.")
		body = f"[{body}]{{color={color[1]}}}"
	return text.replace(text.strip(), body, 1)


#============================================
def table(node: lxml.html.HtmlElement) -> str:
	"""Keep rectangular data editable. Layout tables need a visual treatment."""
	error = "Expected a rectangular table with a header row. Use bpq-figure for drawings."
	if node.xpath(".//table | .//*[@colspan or @rowspan] | .//img | .//svg | .//canvas"):
		raise ValueError(error)
	rows = node.xpath("./tr | ./thead/tr | ./tbody/tr | ./tfoot/tr")
	if len(rows) < 2 or not len(rows[0]) or any(cell.tag != "th" for cell in rows[0]):
		raise ValueError(error)
	width = len(rows[0])
	lines = []
	for row in rows:
		cells = row.xpath("./th | ./td")
		if len(cells) != width:
			raise ValueError(error)
		values = [inline(cell).replace("|", "&#124;") for cell in cells]
		lines.append("| " + " | ".join(values) + " |")
	lines.insert(1, "|" + " --- |" * width)
	return "\n".join(lines)


#============================================
def convert(fragment: str) -> str:
	"""Translate one field. Refuse unsupported content instead of dropping evidence."""
	if not fragment.strip():
		raise ValueError("Empty HTML fragment")
	root = lxml.html.fragment_fromstring(fragment, create_parent="div")
	if root.xpath(".//script | .//style | .//*[@hidden]"):
		raise ValueError("Extract only the visible question fields before converting.")
	if not root.xpath("./p | ./ul | ./ol | ./table"):
		return inline(root).strip()
	blocks = []
	for node in root:
		if (root.text or "").strip() or (node.tail or "").strip():
			raise ValueError("Wrap loose text in paragraphs first.")
		if node.tag == "p":
			blocks.append(inline(node).strip())
		elif node.tag in ("ul", "ol") and all(item.tag == "li" for item in node):
			if (node.text or "").strip() or any((item.tail or "").strip() for item in node):
				raise ValueError("Wrap all list content in list items.")
			if node.attrib or any(item.get("value") for item in node):
				raise ValueError("Preserve custom list numbering manually.")
			lines = []
			for number, item in enumerate(node, 1):
				prefix = "-" if node.tag == "ul" else f"{number}."
				lines.append(f"{prefix} {inline(item)}")
			blocks.append("\n".join(lines))
		elif node.tag == "table":
			if node.find("caption") is not None:
				raise ValueError("Convert the table caption separately.")
			blocks.append(table(node))
		else:
			raise ValueError(f"Unsupported block {node.tag}. Split the fragment first.")
	return "\n\n".join(blocks)
