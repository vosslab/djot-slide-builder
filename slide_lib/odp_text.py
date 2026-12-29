"""Project resolved text, lists, links, and tables into editable ODF content."""

# PIP3 modules
import lxml.etree

# Local Modules
import slide_lib.layout_content
import slide_lib.layout_model
import slide_lib.layout_primitives
import slide_lib.presentation_theme


DRAW_NS = "urn:oasis:names:tc:opendocument:xmlns:drawing:1.0"
OFFICE_NS = "urn:oasis:names:tc:opendocument:xmlns:office:1.0"
STYLE_NS = "urn:oasis:names:tc:opendocument:xmlns:style:1.0"
TEXT_NS = "urn:oasis:names:tc:opendocument:xmlns:text:1.0"
FO_NS = "urn:oasis:names:tc:opendocument:xmlns:xsl-fo-compatible:1.0"
XLINK_NS = "http://www.w3.org/1999/xlink"
TABLE_NS = "urn:oasis:names:tc:opendocument:xmlns:table:1.0"
XML_NS = "http://www.w3.org/XML/1998/namespace"
_FOREGROUND = "172033"

#============================================
class TableStyleRegistry:
	"""Share table styles by their serialized native formatting within one document."""

	def __init__(self, automatic: lxml.etree._Element) -> None:
		self.automatic = automatic
		self.names: dict[bytes, str] = {}

	def intern(self, style: lxml.etree._Element) -> str:
		"""Return the shared name for formatting, excluding its proposed object-based name."""
		style.attrib.pop(_qname(STYLE_NS, "name"))
		key = lxml.etree.tostring(style)
		if key not in self.names:
			self.names[key] = f"DjotTableStyle{len(self.names) + 1}"
			style.set(_qname(STYLE_NS, "name"), self.names[key])
			self.automatic.append(style)
		return self.names[key]


#============================================
def _register_style(automatic: lxml.etree._Element,
		style: lxml.etree._Element,
		registry: TableStyleRegistry | None) -> str:
	"""Publish one style, reusing table formatting independently of object identity."""
	if registry is not None:
		return registry.intern(style)
	automatic.append(style)
	return style.attrib[_qname(STYLE_NS, "name")]


#============================================
def _qname(namespace: str, local_name: str) -> str:
	"""Build an expanded ODF name."""
	result = f"{{{namespace}}}{local_name}"
	return result


#============================================
def _points(value: float) -> str:
	"""Format one exact point-valued layout fact for ODF."""
	result = f"{value:.4f}pt"
	return result


#============================================
def _centimeters_x(value: float, deck: slide_lib.layout_model.LayoutDeck,
		theme: slide_lib.presentation_theme.PresentationTheme) -> str:
	"""Convert a horizontal logical measurement to native centimeters."""
	result = f"{value * theme.slide_width_cm / deck.canvas.width:.6f}cm"
	return result


#============================================
def _centimeters_y(value: float, deck: slide_lib.layout_model.LayoutDeck,
		theme: slide_lib.presentation_theme.PresentationTheme) -> str:
	"""Convert a vertical logical measurement to native centimeters."""
	result = f"{value * theme.slide_height_cm / deck.canvas.height:.6f}cm"
	return result


#============================================
def _text_alignment(value: slide_lib.layout_primitives.HorizontalAlignment) -> str:
	"""Map neutral paragraph alignment to ODF values."""
	result = {
		slide_lib.layout_primitives.HorizontalAlignment.START: "start",
		slide_lib.layout_primitives.HorizontalAlignment.CENTER: "center",
		slide_lib.layout_primitives.HorizontalAlignment.END: "end",
		slide_lib.layout_primitives.HorizontalAlignment.JUSTIFY: "justify",
	}[value]
	return result


#============================================
def add_list_styles(automatic: lxml.etree._Element,
		deck: slide_lib.layout_model.LayoutDeck,
		theme: slide_lib.presentation_theme.PresentationTheme) -> None:
	"""Write native ordered and unordered list levels from the shared theme.

	Args:
		automatic: ODF automatic-styles element that receives the list styles.
		deck: Compiled physical deck defining the logical canvas.
		theme: Validated presentation theme defining list geometry.
	"""
	for kind, style_name in (
			(slide_lib.layout_primitives.ListKind.UNORDERED, "DjotBullets"),
			(slide_lib.layout_primitives.ListKind.ORDERED, "DjotNumbers")):
		list_style = lxml.etree.SubElement(automatic, _qname(TEXT_NS, "list-style"), {
			_qname(STYLE_NS, "name"): style_name,
		})
		for level, level_theme in enumerate(theme.list_levels, start=1):
			if kind is slide_lib.layout_primitives.ListKind.ORDERED:
				level_style = lxml.etree.SubElement(list_style,
					_qname(TEXT_NS, "list-level-style-number"), {
						_qname(TEXT_NS, "level"): str(level),
						_qname(STYLE_NS, "num-format"): "1",
						# Keep a gap when a full-size number fills the label width.
						_qname(STYLE_NS, "num-suffix"): ".\u202f",
					})
			else:
				level_style = lxml.etree.SubElement(list_style,
					_qname(TEXT_NS, "list-level-style-bullet"), {
						_qname(TEXT_NS, "level"): str(level),
						_qname(TEXT_NS, "bullet-char"): level_theme.bullet_character,
					})
			properties = lxml.etree.SubElement(level_style,
				_qname(STYLE_NS, "list-level-properties"), {
					_qname(TEXT_NS, "space-before"): _centimeters_x(
						level_theme.bullet_position, deck, theme),
					_qname(TEXT_NS, "min-label-width"): _centimeters_x(
						level_theme.text_position - level_theme.bullet_position, deck, theme),
				})
			properties.set(_qname(TEXT_NS, "min-label-distance"), "0cm")
			# Markers stay dark over pale panels even when the page background is dark.
			marker_properties = lxml.etree.SubElement(level_style, _qname(STYLE_NS, "text-properties"), {
				_qname(FO_NS, "color"): f"#{_FOREGROUND}",
				_qname(STYLE_NS, "font-name"): slide_lib.presentation_theme.odf_font_face_name(
					slide_lib.presentation_theme.ORDINARY_FONT_FAMILY, False, False),
				_qname(FO_NS, "font-family"): slide_lib.presentation_theme.odf_font_family(
					slide_lib.presentation_theme.ORDINARY_FONT_FAMILY, False, False),
			})
			if kind is slide_lib.layout_primitives.ListKind.ORDERED:
				# Impress defaults to a reduced marker size when this is omitted.
				marker_properties.set(_qname(FO_NS, "font-size"), "100%")


#============================================
def write_text(parent: lxml.etree._Element,
		automatic: lxml.etree._Element,
		content: slide_lib.layout_content.TextContent, slide_index: int,
		object_index: int, target_ids: dict[str, str],
		reveal_targets: tuple[slide_lib.layout_model.RevealTarget, ...],
		registry: TableStyleRegistry | None = None) -> None:
	"""Write editable paragraphs, native lists, styled runs, and links.

	Args:
		parent: ODF text container that receives paragraphs or lists.
		automatic: ODF automatic-styles element that receives generated styles.
		content: Compiler-resolved editable text content.
		slide_index: Zero-based physical slide index used for deterministic names.
		object_index: Zero-based object index used for deterministic names.
		target_ids: Mapping from plan reveal targets to ODF XML identifiers.
		reveal_targets: Reveal targets attached to the containing object.
		registry: Document style sharing for native table text, when supplied.
	"""
	paragraph_targets = {target.paragraph_indexes[0]: target_ids[target.target_id]
		for target in reveal_targets if target.paragraph_indexes}
	list_stack: list[tuple[slide_lib.layout_primitives.ListKind,
		lxml.etree._Element, lxml.etree._Element]] = []
	for paragraph_index, paragraph in enumerate(content.paragraphs):
		if not paragraph.display:
			continue
		style_name = f"DjotParagraph{slide_index + 1}_{object_index + 1}_{paragraph_index + 1}"
		style_name = _add_paragraph_style(automatic, style_name, paragraph, registry)
		attributes = {_qname(TEXT_NS, "style-name"): style_name}
		if paragraph_index in paragraph_targets:
			attributes[_qname(XML_NS, "id")] = paragraph_targets[paragraph_index]
			attributes[_qname(TEXT_NS, "id")] = paragraph_targets[paragraph_index]
		metadata = paragraph.list_metadata
		if metadata is None:
			list_stack = []
			paragraph_parent = parent
		else:
			paragraph_parent, list_stack = _append_list_item(parent, metadata, list_stack)
		paragraph_element = lxml.etree.SubElement(paragraph_parent,
			_qname(TEXT_NS, "p"), attributes)
		_write_inlines(paragraph_element, automatic, paragraph, slide_index,
			object_index, paragraph_index, registry)


#============================================
def _append_list_item(parent: lxml.etree._Element,
		metadata: slide_lib.layout_content.ListMetadata,
		stack: list[tuple[slide_lib.layout_primitives.ListKind,
			lxml.etree._Element,
			lxml.etree._Element]]) -> tuple[lxml.etree._Element,
		list[tuple[slide_lib.layout_primitives.ListKind,
			lxml.etree._Element, lxml.etree._Element]]]:
	"""Append one item to a persistent, genuinely hierarchical native ODF list."""
	level = metadata.level
	if level > len(stack):
		raise ValueError("native list level cannot skip its parent")
	style_name = "DjotNumbers" if metadata.kind is \
		slide_lib.layout_primitives.ListKind.ORDERED else "DjotBullets"
	if level == len(stack):
		list_parent = parent if level == 0 else stack[-1][2]
		list_element = lxml.etree.SubElement(list_parent, _qname(TEXT_NS, "list"), {
			_qname(TEXT_NS, "style-name"): style_name,
		})
		stack.append((metadata.kind, list_element, list_element))
	else:
		stack = stack[:level + 1]
		kind, list_element, _previous_item = stack[level]
		if kind is not metadata.kind:
			list_parent = parent if level == 0 else stack[level - 1][2]
			list_element = lxml.etree.SubElement(list_parent,
				_qname(TEXT_NS, "list"), {_qname(TEXT_NS, "style-name"): style_name})
	item_attributes = {}
	if metadata.kind is slide_lib.layout_primitives.ListKind.ORDERED:
		item_attributes[_qname(TEXT_NS, "start-value")] = str(metadata.start)
	item = lxml.etree.SubElement(list_element, _qname(TEXT_NS, "list-item"),
		item_attributes)
	stack[level] = (metadata.kind, list_element, item)
	return item, stack


#============================================
def _add_paragraph_style(automatic: lxml.etree._Element, style_name: str,
		paragraph: slide_lib.layout_content.TextParagraph,
		registry: TableStyleRegistry | None = None) -> str:
	"""Serialize compiler-resolved paragraph spacing without choosing new values."""
	style = lxml.etree.Element(_qname(STYLE_NS, "style"), {
		_qname(STYLE_NS, "name"): style_name,
		_qname(STYLE_NS, "family"): "paragraph",
	})
	properties = paragraph.properties
	attributes = {
		_qname(FO_NS, "text-align"): _text_alignment(properties.horizontal_alignment),
		_qname(FO_NS, "margin-top"): _points(properties.space_before_pt),
		_qname(FO_NS, "margin-bottom"): _points(properties.space_after_pt),
		_qname(FO_NS, "line-height"): _points(properties.line_spacing_pt),
	}
	if paragraph.list_metadata is None:
		attributes[_qname(FO_NS, "margin-left")] = _points(properties.indent_start_pt)
		attributes[_qname(FO_NS, "margin-right")] = _points(properties.indent_end_pt)
		attributes[_qname(FO_NS, "text-indent")] = _points(properties.first_line_indent_pt)
	paragraph_properties = lxml.etree.SubElement(style,
		_qname(STYLE_NS, "paragraph-properties"), attributes)
	if properties.tab_stops_pt:
		tabs = lxml.etree.SubElement(paragraph_properties,
			_qname(STYLE_NS, "tab-stops"))
		for position in properties.tab_stops_pt:
			lxml.etree.SubElement(tabs, _qname(STYLE_NS, "tab-stop"), {
				_qname(STYLE_NS, "position"): _points(position),
			})
	return _register_style(automatic, style, registry)


#============================================
def _write_inlines(parent: lxml.etree._Element,
		automatic: lxml.etree._Element,
		paragraph: slide_lib.layout_content.TextParagraph, slide_index: int,
		object_index: int, paragraph_index: int,
		registry: TableStyleRegistry | None = None) -> None:
	"""Write styled text, line breaks, and hyperlink semantics."""
	for inline_index, inline in enumerate(paragraph.inlines):
		if isinstance(inline, slide_lib.layout_content.LineBreak):
			if inline.automatic:
				# Impress can wrap terminal ASCII space spans before the generated break.
				while len(parent) and parent[-1].text == " ":
					parent.remove(parent[-1])
			lxml.etree.SubElement(parent, _qname(TEXT_NS, "line-break"))
			continue
		style_name = (f"DjotText{slide_index + 1}_{object_index + 1}_"
			f"{paragraph_index + 1}_{inline_index + 1}")
		style_name = _add_text_style(automatic, style_name, inline.style,
			inline.style.size_pt if inline.style.size_pt is not None else slide_lib.presentation_theme.inline_size_pt(
				paragraph.typography.selected_size_pt, inline.style.literal_url), registry)
		span = lxml.etree.SubElement(parent, _qname(TEXT_NS, "span"), {
			_qname(TEXT_NS, "style-name"): style_name,
		})
		container = span
		if inline.style.link_url is not None:
			container = lxml.etree.SubElement(span, _qname(TEXT_NS, "a"), {
				_qname(XLINK_NS, "href"): inline.style.link_url,
				_qname(XLINK_NS, "type"): "simple",
			})
		# ASVS 1.1.2: retain canonical text here; ElementTree performs final XML escaping.
		container.text = inline.text


#============================================
def _add_text_style(automatic: lxml.etree._Element, style_name: str,
		style_value: slide_lib.layout_content.RunStyle, size_pt: float,
		registry: TableStyleRegistry | None = None) -> str:
	"""Define one resolved run style with no host-font substitution."""
	style = lxml.etree.Element(_qname(STYLE_NS, "style"), {
		_qname(STYLE_NS, "name"): style_name,
		_qname(STYLE_NS, "family"): "text",
	})
	color = style_value.foreground if len(style_value.foreground) == 6 else _FOREGROUND
	attributes = {
		_qname(STYLE_NS, "font-name"): slide_lib.presentation_theme.odf_font_face_name(
			style_value.font_family, style_value.bold, style_value.italic),
		_qname(FO_NS, "font-family"): slide_lib.presentation_theme.odf_font_family(
			style_value.font_family, style_value.bold, style_value.italic),
		_qname(FO_NS, "font-size"): _points(size_pt),
		_qname(FO_NS, "color"): f"#{color}",
		_qname(FO_NS, "font-weight"): "bold" if style_value.bold else "normal",
		_qname(FO_NS, "font-style"): "italic" if style_value.italic else "normal",
	}
	if style_value.underline:
		attributes[_qname(STYLE_NS, "text-underline-style")] = "solid"
		attributes[_qname(STYLE_NS, "text-underline-width")] = "auto"
	if style_value.background is not None:
		attributes[_qname(FO_NS, "background-color")] = f"#{style_value.background}"
	if style_value.strikethrough:
		attributes[_qname(STYLE_NS, "text-line-through-style")] = "solid"
		attributes[_qname(STYLE_NS, "text-line-through-type")] = "single"
	if style_value.position is not None:
		attributes[_qname(STYLE_NS, "text-position")] = f"{style_value.position} 70%"
	lxml.etree.SubElement(style, _qname(STYLE_NS, "text-properties"), attributes)
	return _register_style(automatic, style, registry)


#============================================
def write_table(parent: lxml.etree._Element,
		automatic: lxml.etree._Element, object_id: str,
		content: slide_lib.layout_content.TableContent, deck: slide_lib.layout_model.LayoutDeck,
		theme: slide_lib.presentation_theme.PresentationTheme,
		slide_index: int, object_index: int, registry: TableStyleRegistry) -> None:
	"""Write one editable native ODF table, including row and column spans.

	Args:
		parent: Existing ODF frame that receives the table.
		automatic: ODF automatic-styles element that receives table styles.
		object_id: Stable plan object identity used as the table name.
		content: Compiler-resolved table content and geometry.
		deck: Compiled physical deck defining the logical canvas.
		theme: Validated presentation theme defining physical page size.
		slide_index: Zero-based physical slide index used for deterministic names.
		object_index: Zero-based object index used for deterministic names.
		registry: Document-scoped sharing of native table formatting.
	"""
	table = lxml.etree.SubElement(parent, _qname(TABLE_NS, "table"), {
		_qname(TABLE_NS, "name"): object_id,
	})
	for column_index, width in enumerate(content.column_widths):
		column_style = f"DjotColumn{slide_index + 1}_{object_index + 1}_{column_index + 1}"
		column_style = _add_dimension_style(automatic, column_style, "table-column", "column-width",
			_centimeters_x(width, deck, theme), registry)
		lxml.etree.SubElement(table, _qname(TABLE_NS, "table-column"), {
			_qname(TABLE_NS, "style-name"): column_style,
		})
	rows = content.header_rows + content.body_rows
	grid = _table_grid(content)
	for row_index, _row in enumerate(rows):
		row_style = f"DjotRow{slide_index + 1}_{object_index + 1}_{row_index + 1}"
		row_style = _add_dimension_style(automatic, row_style, "table-row", "row-height",
			_centimeters_y(content.row_heights[row_index], deck, theme), registry)
		row_element = lxml.etree.SubElement(table, _qname(TABLE_NS, "table-row"), {
			_qname(TABLE_NS, "style-name"): row_style,
		})
		for column_index, cell in enumerate(grid[row_index]):
			if cell is None:
				lxml.etree.SubElement(row_element,
					_qname(TABLE_NS, "covered-table-cell"))
				continue
			cell_style = (
				f"DjotCell{slide_index + 1}_{object_index + 1}_"
				f"{row_index + 1}_{column_index + 1}")
			cell_style = _add_cell_style(automatic, cell_style, cell, deck, theme, registry)
			attributes = {
				_qname(TABLE_NS, "style-name"): cell_style,
				_qname(OFFICE_NS, "value-type"): "string",
			}
			if cell.column_span > 1:
				attributes[_qname(TABLE_NS, "number-columns-spanned")] = str(cell.column_span)
			if cell.row_span > 1:
				attributes[_qname(TABLE_NS, "number-rows-spanned")] = str(cell.row_span)
			cell_element = lxml.etree.SubElement(row_element,
				_qname(TABLE_NS, "table-cell"), attributes)
			write_text(cell_element, automatic,
				slide_lib.layout_content.TextContent(cell.paragraphs), slide_index,
				object_index, {}, (), registry)


#============================================
def _table_grid(content: slide_lib.layout_content.TableContent) -> list[
		list[slide_lib.layout_content.TableCell | None]]:
	"""Expand a validated spanned table into start cells and covered positions."""
	rows = content.header_rows + content.body_rows
	grid: list[list[slide_lib.layout_content.TableCell | None]] = [
		[None for _column in content.column_widths] for _row in rows]
	occupied = [[False for _column in content.column_widths] for _row in rows]
	for row_index, row in enumerate(rows):
		column_index = 0
		for cell in row.cells:
			while occupied[row_index][column_index]:
				column_index += 1
			grid[row_index][column_index] = cell
			for y in range(row_index, row_index + cell.row_span):
				for x in range(column_index, column_index + cell.column_span):
					occupied[y][x] = True
			column_index += cell.column_span
	return grid


#============================================
def _add_dimension_style(automatic: lxml.etree._Element, name: str,
		family: str, property_name: str, value: str, registry: TableStyleRegistry) -> str:
	"""Define one table row or column dimension selected by the compiler."""
	style = lxml.etree.Element(_qname(STYLE_NS, "style"), {
		_qname(STYLE_NS, "name"): name,
		_qname(STYLE_NS, "family"): family,
	})
	properties = {
		_qname(STYLE_NS, property_name): value,
	}
	if family == "table-row":
		properties[_qname(STYLE_NS, "use-optimal-row-height")] = "false"
	lxml.etree.SubElement(style, _qname(STYLE_NS, f"{family}-properties"),
		properties)
	return _register_style(automatic, style, registry)


#============================================
def _add_cell_style(automatic: lxml.etree._Element, name: str,
		cell: slide_lib.layout_content.TableCell,
		deck: slide_lib.layout_model.LayoutDeck,
		theme: slide_lib.presentation_theme.PresentationTheme,
		registry: TableStyleRegistry) -> str:
	"""Define native table fill, border, and compiler-measured padding."""
	style = lxml.etree.Element(_qname(STYLE_NS, "style"), {
		_qname(STYLE_NS, "name"): name,
		_qname(STYLE_NS, "family"): "table-cell",
	})
	# Impress cell fills inherit drawing properties independently of FO backgrounds.
	lxml.etree.SubElement(style, _qname(STYLE_NS, "graphic-properties"), {
		_qname(DRAW_NS, "fill"): "solid",
		_qname(DRAW_NS, "fill-color"): f"#{cell.fill_color}",
		_qname(DRAW_NS, "opacity"): "100%",
	})
	properties = {
		_qname(FO_NS, "background-color"): f"#{cell.fill_color}",
		_qname(FO_NS, "padding-left"): _centimeters_x(cell.padding.left, deck, theme),
		_qname(FO_NS, "padding-top"): _centimeters_y(cell.padding.top, deck, theme),
		_qname(FO_NS, "padding-right"): _centimeters_x(cell.padding.right, deck, theme),
		_qname(FO_NS, "padding-bottom"): _centimeters_y(cell.padding.bottom, deck, theme),
		_qname(STYLE_NS, "vertical-align"): cell.vertical_alignment.value,
	}
	for side, border in zip(("top", "right", "bottom", "left"), cell.borders):
		properties[_qname(FO_NS, f"border-{side}")] = "none" if border.style == "none" else (
			f"{_points(border.width_pt)} {border.style} #{border.color}")
	lxml.etree.SubElement(style, _qname(STYLE_NS, "table-cell-properties"), properties)
	return _register_style(automatic, style, registry)
