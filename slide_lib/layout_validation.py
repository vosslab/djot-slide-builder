"""Presentation-source semantic validation for native slide layouts."""

# Standard Library
import urllib.parse

# Local Modules
import slide_lib.native_model
import slide_lib.math_render
import slide_lib.image_covers
import slide_lib.movie_odp


Component = slide_lib.native_model.Image


class LayoutError(ValueError):
	"""Report an expected source or native-layout validation failure."""


#============================================
def source_error(source: slide_lib.native_model.SourceLocation | slide_lib.native_model.Slide,
		message: str) -> ValueError:
	"""Attach a semantic layout failure to its canonical source location."""
	location = source.location if isinstance(source, slide_lib.native_model.Slide) else source
	return ValueError(f"{location.path}:{location.line}: {message}")


#============================================
def inline_text(inlines: tuple[slide_lib.native_model.Inline, ...]) -> str:
	"""Return visible authored text for semantic source validation."""
	parts: list[str] = []
	for inline in inlines:
		if isinstance(inline, (slide_lib.native_model.Text, slide_lib.native_model.InlineCode)):
			parts.append(inline.value)
		elif isinstance(inline, slide_lib.native_model.InlineMath):
			parts.append(inline.value)
		elif isinstance(inline, slide_lib.native_model.Break):
			parts.append(" ")
		else:
			parts.append(inline_text(inline.children))
	return "".join(parts).strip()


#============================================
def links(inlines: tuple[slide_lib.native_model.Inline, ...]) -> tuple[str, ...]:
	"""Return authored hyperlink targets, including links inside styled spans."""
	result: list[str] = []
	for inline in inlines:
		if isinstance(inline, slide_lib.native_model.Link):
			result.append(inline.url)
			result.extend(links(inline.children))
		elif hasattr(inline, "children"):
			result.extend(links(inline.children))
	return tuple(result)


#============================================
def validate_talking_points(source: slide_lib.native_model.Slide) -> None:
	"""Keep each student-facing talking-point setup slide complete and readable."""
	headings, items, images, tables = body_parts(source.blocks)
	if len(headings) != 1 or headings[0].level != 1 or not inline_text(headings[0].inlines) or \
			items or images or tables:
		raise source_error(source, "talking-points slides require one level-one topic title")
	summary = next(cell for cell in source.cells if cell.name == "summary")
	if len(summary.blocks) != 1 or not isinstance(summary.blocks[0], slide_lib.native_model.Paragraph) or \
			not inline_text(summary.blocks[0].inlines):
		raise source_error(summary.location, "talking-points summary requires one visible paragraph")
	questions = next(cell for cell in source.cells if cell.name == "questions")
	if len(questions.blocks) != 1 or not isinstance(questions.blocks[0], slide_lib.native_model.ListBlock) or \
			questions.blocks[0].ordered or not questions.blocks[0].items:
		raise source_error(questions.location, "talking-points questions require one nonempty bullet list")
	wikipedia = next(cell for cell in source.cells if cell.name == "wikipedia")
	if len(wikipedia.blocks) != 1 or not isinstance(wikipedia.blocks[0], slide_lib.native_model.Paragraph) or \
			not inline_text(wikipedia.blocks[0].inlines):
		raise source_error(wikipedia.location, "talking-points wikipedia requires one paragraph")
	urls = links(wikipedia.blocks[0].inlines)
	if len(urls) != 3 or len(set(urls)) != 3:
		raise source_error(wikipedia.location, "talking-points wikipedia requires three distinct Wikipedia links")
	for url in urls:
		parsed = urllib.parse.urlsplit(url)
		if parsed.scheme != "https" or parsed.netloc != "en.wikipedia.org" or \
				not parsed.path.startswith("/wiki/") or parsed.path == "/wiki/" or parsed.query:
			raise source_error(wikipedia.location,
				"talking-points wikipedia links must be English Wikipedia article URLs")


#============================================
def flatten_list(
		block: slide_lib.native_model.ListBlock, level: int = 0,
	) -> list[tuple[tuple[slide_lib.native_model.Inline, ...], int, bool, bool, int]]:
	"""Flatten nested list items for visible-choice validation."""
	items: list[tuple[tuple[slide_lib.native_model.Inline, ...], int, bool, bool, int]] = []
	for offset, item in enumerate(block.items):
		items.append((item.inlines, level, block.ordered, False, block.start + offset))
		for child in item.children:
			items.extend(flatten_list(child, level + 1))
	return items


#============================================
def body_parts(
		blocks: tuple[slide_lib.native_model.Block, ...],
	) -> tuple[
		list[slide_lib.native_model.Heading],
		list[tuple[tuple[slide_lib.native_model.Inline, ...], int, bool, bool, int]],
		list[Component],
		list[slide_lib.native_model.Table],
	]:
	"""Classify supported semantic blocks for layout-contract checks."""
	headings: list[slide_lib.native_model.Heading] = []
	items: list[tuple[tuple[slide_lib.native_model.Inline, ...], int, bool, bool, int]] = []
	images: list[Component] = []
	tables: list[slide_lib.native_model.Table] = []
	for block in blocks:
		if isinstance(block, slide_lib.native_model.Heading):
			headings.append(block)
		elif isinstance(block, slide_lib.native_model.Paragraph):
			items.append((block.inlines, 0, False, True, 1))
		elif isinstance(block, slide_lib.native_model.ListBlock):
			items.extend(flatten_list(block))
		elif isinstance(block, slide_lib.native_model.Image):
			images.append(block)
		elif isinstance(block, slide_lib.native_model.Table):
			tables.append(block)
	return headings, items, images, tables


#============================================
def unsupported_block(blocks: tuple[slide_lib.native_model.Block, ...]) -> slide_lib.native_model.Block | None:
	"""Return the first semantic block without a native layout destination."""
	for block in blocks:
		if not isinstance(block, (slide_lib.native_model.Heading, slide_lib.native_model.Paragraph,
				slide_lib.native_model.Image, slide_lib.native_model.ImageArrow,
				slide_lib.native_model.ImageOutline,
				slide_lib.native_model.ListBlock, slide_lib.native_model.Table)):
			return block
	return None


#============================================
def validate_text_attributes(item: slide_lib.native_model.Block | slide_lib.native_model.ListItem,
		layout_name: str) -> None:
	"""Validate the one supported block attribute and recurse through lists."""
	attributes = item.attributes
	attribute_owner = isinstance(item, (slide_lib.native_model.Heading,
		slide_lib.native_model.Paragraph, slide_lib.native_model.ListBlock,
		slide_lib.native_model.ListItem, slide_lib.native_model.ImageArrow,
		slide_lib.native_model.ImageOutline))
	if attributes and (not attribute_owner or any(attribute.name != "color"
			for attribute in attributes)):
		raise source_error(item.location,
			f"{layout_name} slides cannot yet place attributes on {type(item).__name__}")
	colors = tuple(attribute for attribute in attributes if attribute.name == "color")
	if len(colors) > 1:
		raise source_error(item.location, "text content accepts one color attribute")
	if colors:
		name = colors[0].value
		if name is None:
			raise source_error(item.location, "text color requires a named value")
		color_names = tuple(color.value for color in slide_lib.native_model.TextColor)
		if name not in color_names:
			expected = ", ".join(color_names)
			raise source_error(item.location,
				f"unknown text color: {name}; expected one of: {expected}")
	if isinstance(item, slide_lib.native_model.ListBlock):
		for list_item in item.items:
			validate_text_attributes(list_item, layout_name)
	if isinstance(item, slide_lib.native_model.ListItem):
		for child in item.children:
			validate_text_attributes(child, layout_name)


def validate_source_attributes(source: slide_lib.native_model.Slide, layout_name: str) -> None:
	"""Validate attributes on every root and named-cell block."""
	for block in source.blocks:
		validate_text_attributes(block, layout_name)
	for cell in source.cells:
		for block in cell.blocks:
			validate_text_attributes(block, layout_name)


#============================================
def revealed_list_item(
		item: slide_lib.native_model.ListItem,
	) -> slide_lib.native_model.ListItem | slide_lib.native_model.ListBlock | None:
	"""Return the first reveal attached to a list item or nested list."""
	if item.reveal is not None:
		return item
	for child in item.children:
		revealed = revealed_block(child)
		if revealed is not None:
			return revealed
	return None


#============================================
def revealed_block(
		block: slide_lib.native_model.Block,
	) -> slide_lib.native_model.ListItem | slide_lib.native_model.Block | None:
	"""Return the first reveal-bearing source block in reading order."""
	if block.reveal is not None:
		return block
	if isinstance(block, slide_lib.native_model.ListBlock):
		for item in block.items:
			revealed = revealed_list_item(item)
			if revealed is not None:
				return revealed
	return None


#============================================
def revealed_source(
		blocks: tuple[slide_lib.native_model.Block, ...],
	) -> slide_lib.native_model.ListItem | slide_lib.native_model.Block | None:
	"""Return the first reveal-bearing block in a source region."""
	for block in blocks:
		revealed = revealed_block(block)
		if revealed is not None:
			return revealed
	return None


#============================================
def invalid_cascade(
		blocks: tuple[slide_lib.native_model.Block, ...],
	) -> slide_lib.native_model.ListItem | slide_lib.native_model.Block | None:
	"""Return a reveal whose paragraph sequence cannot map to editable text."""
	for block in blocks:
		if isinstance(block, (slide_lib.native_model.Heading, slide_lib.native_model.Paragraph,
				slide_lib.native_model.Image, slide_lib.native_model.ListBlock, slide_lib.native_model.QuoteBlock)) and \
				block.reveal is not None and (block.reveal.sequence is
				slide_lib.native_model.RevealSequence.PARAGRAPHS and not isinstance(block,
				slide_lib.native_model.ListBlock)):
			return block
		if isinstance(block, slide_lib.native_model.ListBlock):
			for item in block.items:
				revealed = invalid_cascade_items(item)
				if revealed is not None:
					return revealed
	return None


#============================================
def invalid_cascade_items(item: slide_lib.native_model.ListItem) -> slide_lib.native_model.ListItem | None:
	"""Return a terminal cascade from an item or any nested list descendant."""
	if item.reveal is not None and item.reveal.sequence is slide_lib.native_model.RevealSequence.PARAGRAPHS:
		return item
	for child in item.children:
		for nested_item in child.items:
			revealed = invalid_cascade_items(nested_item)
			if revealed is not None:
				return revealed
	return None


#============================================
def has_visible_items(items: list[tuple[tuple[slide_lib.native_model.Inline, ...], int, bool, bool, int]]) -> bool:
	"""Return whether a text region has at least one visible authored item."""
	return any(inline_text(inlines) for inlines, _, _, _, _ in items)


#============================================
def is_implicit_answer_reveal(reveal: slide_lib.native_model.Reveal | None) -> bool:
	"""Recognize the sole whole-popup reveal the Djot parser adds."""
	return reveal == slide_lib.native_model.Reveal(
		slide_lib.native_model.RevealEffect.APPEAR,
		slide_lib.native_model.RevealSequence.OBJECT,
	)


#============================================
def validate_multiple_choice(source: slide_lib.native_model.Slide) -> None:
	"""Enforce the focused source contract for the automatic answer popup."""
	if source.blocks:
		raise source_error(source.blocks[0].location,
			"multiple-choice slides do not accept source-global title, subtitle, or body blocks")
	question = next(cell for cell in source.cells if cell.name == "question")
	answer = next(cell for cell in source.cells if cell.name == "answer")
	choice_list = next((block for block in question.blocks
		if isinstance(block, slide_lib.native_model.ListBlock) and has_visible_items(flatten_list(block))), None)
	if choice_list is None:
		offending = next((block.location for block in question.blocks
			if isinstance(block, slide_lib.native_model.ListBlock)),
			question.blocks[0].location if question.blocks else question.location)
		raise source_error(offending,
			"multiple-choice question requires at least one visible editable choice ListBlock")
	question_headings, _, question_images, question_tables = body_parts(question.blocks)
	if question_headings or question_tables:
		offending = next(block.location for block in question.blocks
			if isinstance(block, (slide_lib.native_model.Heading,
				slide_lib.native_model.Table)))
		raise source_error(offending,
			"multiple-choice question supports an optional prompt paragraph and visible choice ListBlock only")
	if len(question_images) > 1:
		raise source_error(question_images[1].location,
			"multiple-choice question supports one optional top component image")
	if question_images and not isinstance(question.blocks[0], slide_lib.native_model.Image):
		raise source_error(question_images[0].location,
			"multiple-choice component image must be the first question block")
	question_reveal = revealed_source(question.blocks)
	if question_reveal is not None:
		raise source_error(question_reveal.location,
			"multiple-choice question content is visible when the slide opens and cannot have a reveal")
	# ASVS 2.2.1: retain the parser's bounded, typed popup contract at render entry.
	if not 1 <= len(answer.blocks) <= 2:
		offending = answer.blocks[2].location if len(answer.blocks) > 2 else answer.location
		raise source_error(offending,
			"multiple-choice answer requires one or two editable text paragraphs")
	for index, answer_block in enumerate(answer.blocks):
		if not isinstance(answer_block, slide_lib.native_model.Paragraph):
			raise source_error(answer_block.location,
				"multiple-choice answer accepts editable text paragraphs only")
		if not inline_text(answer_block.inlines):
			raise source_error(answer_block.location, "multiple-choice answer requires visible editable text")
		# Imported and authored Djot without reveal intent still
		# means the layout-owned popup behavior. Djot supplies the typed form.
		if index == 0 and answer_block.reveal is not None and not is_implicit_answer_reveal(answer_block.reveal):
			raise source_error(answer_block.location,
				"multiple-choice answer only accepts its implicit on-click object appear reveal")
		if index and answer_block.reveal is not None:
			raise source_error(answer_block.location,
				"multiple-choice answer only accepts its implicit on-click object appear reveal on the first paragraph")


#============================================
def validate_table(table: slide_lib.native_model.Table) -> None:
	"""Require a rectangular, non-empty native table surface (ASVS 2.2.1)."""
	column_count = table.column_count
	if column_count == 0:
		raise source_error(table.location, "tables require at least one column and one row")
	for row in table.rows:
		if sum(cell.column_span for cell in row) != column_count:
			raise source_error(table.location, "table rows must have the same number of columns")


#============================================
def validate_table_region(blocks: tuple[slide_lib.native_model.Block, ...],
		location: slide_lib.native_model.SourceLocation, context: str) -> slide_lib.native_model.Table | None:
	"""Validate one table alongside the compiler's supported ordered-flow blocks."""
	tables = [block for block in blocks if isinstance(block, slide_lib.native_model.Table)]
	if not tables:
		return None
	if len(tables) > 1:
		raise source_error(tables[1].location,
			f"{context} supports one table; place the second table in a separate slot or use a one-table slide")
	table = tables[0]
	for block in blocks:
		if block is table or isinstance(block, (slide_lib.native_model.Heading,
				slide_lib.native_model.Paragraph, slide_lib.native_model.ListBlock,
				slide_lib.native_model.Image)):
			continue
		raise source_error(block.location,
			f"{context} table cannot mix with {type(block).__name__}; place it in a separate slot or use a one-table slide")
	validate_table(table)
	return table


#============================================
def validate_flow_region(blocks: tuple[slide_lib.native_model.Block, ...],
		location: slide_lib.native_model.SourceLocation, context: str) -> None:
	"""Allow ordered text/list, image, and single-table flow with a leading heading."""
	headings = tuple(block for block in blocks if isinstance(block, slide_lib.native_model.Heading))
	if headings and blocks[0] is not headings[0]:
		raise source_error(headings[0].location,
			f"{context} local level-two heading must be the first cell block")
	non_headings = tuple(block for block in blocks if not isinstance(block, slide_lib.native_model.Heading))
	tables = tuple(block for block in non_headings if isinstance(block, slide_lib.native_model.Table))
	if tables:
		validate_table_region(blocks, location, context)


#============================================
def validate_layout_source(source: slide_lib.native_model.Slide, spec: object) -> None:
	"""Prove every supported source block has a native destination in ``spec``."""
	if spec.name == "movie-odp":
		slide_lib.movie_odp.source_reference(source)
		return
	source, _covers = slide_lib.image_covers.extract(source)
	validate_citation(source)
	source = slide_lib.math_render.lower_display_math(source)
	slide_lib.math_render.validate_equation_blocks(
		source.blocks + tuple(block for cell in source.cells for block in cell.blocks))
	if spec.name != "multiple-choice":
		for blocks in (source.blocks,) + tuple(cell.blocks for cell in source.cells):
			cascade = invalid_cascade(blocks)
			if cascade is not None:
				raise source_error(cascade.location,
					"paragraph cascade reveals require a prefix ListBlock and cannot be terminal")
	for blocks, location in ((source.blocks, source.location),) + tuple(
		(cell.blocks, cell.location) for cell in source.cells):
		if any(isinstance(block, slide_lib.native_model.Table) for block in blocks):
			validate_table_region(blocks, location, "table region")
	unsupported = unsupported_block(source.blocks)
	if unsupported is not None:
		raise source_error(unsupported.location,
			f"{spec.name} slides cannot yet place {type(unsupported).__name__} blocks")
	for cell in source.cells:
		unsupported = unsupported_block(cell.blocks)
		if unsupported is not None:
			raise source_error(unsupported.location,
				f"{spec.name} slides cannot yet place {type(unsupported).__name__} blocks")
	validate_source_attributes(source, spec.name)
	overlay = next((block for blocks in (source.blocks,) + tuple(
		cell.blocks for cell in source.cells) for block in blocks if isinstance(block,
			(slide_lib.native_model.ImageArrow, slide_lib.native_model.ImageOutline))), None)
	if overlay is not None and spec.name != "big-image":
		raise source_error(overlay.location,
			"image overlays are supported only in the big-image image slot")
	headings, items, images, root_tables = body_parts(source.blocks)
	cells = source.cells
	if spec.cell_count != len(spec.slot_names):
		raise LayoutError(f"{spec.name} has inconsistent cell and slot counts")
	if spec.slot_names:
		if len(cells) != len(spec.slot_names):
			offending = cells[-1].location if cells else source.location
			raise source_error(offending,
				f"{spec.name} slides require exactly one cell for each named slot: {', '.join(spec.slot_names)}")
		cell_names = [cell.name for cell in cells]
		unnamed = next((cell for cell in cells if cell.name is None), None)
		if unnamed is not None:
			raise source_error(unnamed.location, f"{spec.name} cells must name a declared slot")
		unknown = next((cell for cell in cells if cell.name not in spec.slot_names), None)
		if unknown is not None:
			raise source_error(unknown.location, f"{spec.name} cell names unknown slot: {unknown.name}")
		duplicate = next((name for name in spec.slot_names if cell_names.count(name) > 1), None)
		if duplicate is not None:
			offending = next(cell for cell in cells if cell.name == duplicate)
			raise source_error(offending.location, f"{spec.name} contains duplicate cell slot: {duplicate}")
		missing = next((name for name in spec.slot_names if name not in cell_names), None)
		if missing is not None:
			raise source_error(source.location, f"{spec.name} is missing required cell slot: {missing}")
	elif cells:
		raise source_error(cells[0].location, f"{spec.name} slides do not accept component cells")
	if spec.name == "movie-panel":
		poster = next(cell for cell in cells if cell.name == "poster")
		if len(poster.blocks) != 1 or not isinstance(poster.blocks[0], slide_lib.native_model.Image):
			raise source_error(poster.location, "movie-panel poster requires exactly one component image")
	if spec.name == "blank":
		if source.blocks or cells:
			offending = source.blocks[0].location if source.blocks else cells[0].location
			raise source_error(offending, "blank slides must be empty")
		return
	if spec.name == "multiple-choice":
		validate_multiple_choice(source)
		return
	if spec.name == "question-ask":
		if len(source.blocks) != 1 or len(headings) != 1 or headings[0].level != 1 or \
				not inline_text(headings[0].inlines):
			raise source_error(source, "question-ask slides require one visible level-one question heading")
		return
	if spec.name == "talking-points":
		validate_talking_points(source)
		return
	if spec.name == "prompt":
		prompt = next(cell for cell in cells if cell.name == "prompt")
		if len(prompt.blocks) != 1 or not isinstance(prompt.blocks[0],
				slide_lib.native_model.Paragraph) or not inline_text(prompt.blocks[0].inlines):
			raise source_error(prompt.location, "prompt slot requires one visible question paragraph")
		examples = next(cell for cell in cells if cell.name == "examples")
		for block in examples.blocks:
			if not isinstance(block, (slide_lib.native_model.Paragraph, slide_lib.native_model.ListBlock)):
				raise source_error(block.location, "prompt examples support editable paragraphs and lists")
		if not has_visible_items(body_parts(examples.blocks)[1]):
			raise source_error(examples.location, "prompt requires visible examples or suggestions")
	if spec.name == "image-comparison":
		for cell in cells:
			if cell.name.startswith("top-"):
				if len(cell.blocks) != 1 or not isinstance(cell.blocks[0], slide_lib.native_model.Image):
					raise source_error(cell.location, "image-comparison top slots require one image")
			elif not 1 <= len(cell.blocks) <= 2 or any(not isinstance(block,
					slide_lib.native_model.Paragraph) for block in cell.blocks):
				raise source_error(cell.location, "image-comparison bottom slots require one or two paragraphs")
	if spec.name == "big-image":
		if source.blocks:
			raise source_error(source.blocks[0].location,
				"big-image slides place content in the image and caption slots")
		image_cell = next(cell for cell in cells if cell.name == "image")
		caption_cell = next(cell for cell in cells if cell.name == "caption")
		if not image_cell.blocks or not isinstance(image_cell.blocks[0],
				slide_lib.native_model.Image) or any(not isinstance(block,
					(slide_lib.native_model.ImageArrow, slide_lib.native_model.ImageOutline))
				for block in image_cell.blocks[1:]):
			raise source_error(image_cell.location,
				"big-image image slot requires one component image followed by optional overlays")
		if not 1 <= len(caption_cell.blocks) <= 2 or any(not isinstance(
				block, slide_lib.native_model.Paragraph) for block in caption_cell.blocks):
			raise source_error(caption_cell.location,
				"big-image caption slot requires one or two editable text paragraphs")
		return
	if spec.name == "theend":
		if len(headings) != 1 or headings[0].level != 1 or \
				inline_text(headings[0].inlines) != "THE END":
			raise source_error(source, "theend slides require exactly one '# THE END' heading")
		if len(source.blocks) not in (1, 2) or source.blocks[0] is not headings[0] or \
				(len(source.blocks) == 2 and not isinstance(source.blocks[1],
					slide_lib.native_model.Image)):
			raise source_error(source, "theend slides accept only '# THE END' and one optional component image")
		return
	if spec.name in ("title-slide", "section", "subsection", "subsubsection", "gallery") and root_tables:
		raise source_error(root_tables[0].location, f"{spec.name} slides do not have a native table destination")
	if spec.cell_count and not spec.allows_root_body and spec.name != "gallery":
		if items or images or root_tables or any(heading.level != 1 for heading in headings):
			offending = next((block.location for block in source.blocks if not isinstance(block,
				slide_lib.native_model.Heading) or block.level != 1), source.location)
			raise source_error(offending, f"{spec.name} slides support a title and blockquote cells only")
		if not spec.allows_title and headings:
			raise source_error(headings[0].location, f"{spec.name} slides do not accept a title")
		if spec.allows_title and (len(headings) > 1 or any(heading.level != 1 for heading in headings)):
			offending = next((heading.location for heading in headings if heading.level != 1),
				headings[1].location if len(headings) > 1 else source.location)
			raise source_error(offending, f"{spec.name} slides accept zero or one level-one title")
		for index, slot_name in enumerate(spec.slot_names, start=1):
			cell = next(cell for cell in cells if cell.name == slot_name)
			cell_headings, cell_items, cell_images, cell_tables = body_parts(cell.blocks)
			if len(cell_headings) > 1 or any(heading.level != 2 for heading in cell_headings):
				offending = next((block.location for block in cell.blocks if isinstance(block,
					slide_lib.native_model.Heading) and block.level != 2), cell.location)
				raise source_error(offending, f"{spec.name} cell {index} supports one optional level-two heading")
			validate_flow_region(cell.blocks, cell.location, f"{spec.name} cell {index}")
			if cell_tables:
				continue
			if not cell_headings and not cell_items and not cell_images:
				raise source_error(cell.location, f"{spec.name} cell {index} requires editable text or component images")
		return
	if spec.name in ("title-slide", "section", "subsection", "subsubsection"):
		if not headings or headings[0].level != 1 or items or images:
			raise source_error(source, f"{spec.name} slides support a title and level-two subtitle lines only")
		if any(heading.level != 2 for heading in headings[1:]):
			raise source_error(source, f"{spec.name} subtitle lines must use level-two Markdown")
		return
	if spec.name == "title-only":
		if len(headings) != 1 or headings[0].level != 1 or source.blocks[0] is not headings[0]:
			raise source_error(source, "title-only slides begin with one level-one title")
		validate_flow_region(source.blocks[1:], source.location, "title-only body")
		return
	if spec.name == "gallery":
		gallery = next(cell for cell in cells if cell.name == "gallery")
		_, gallery_items, gallery_images, gallery_tables = body_parts(gallery.blocks)
		if (
			len(headings) > 1 or any(heading.level != 1 for heading in headings)
			or items or images or root_tables or gallery_items or gallery_tables
			or not 2 <= len(gallery_images) <= 6
		):
			raise source_error(source, "gallery slides support an optional title and two through six component images")
		return
	if not spec.allows_title and headings:
		raise source_error(headings[0].location, f"{spec.name} slides do not accept a title")
	if spec.allows_title and (len(headings) > 1 or any(heading.level != 1 for heading in headings)):
		offending = next((heading.location for heading in headings if heading.level != 1),
			headings[1].location if len(headings) > 1 else source.location)
		raise source_error(offending, f"{spec.name} slides accept zero or one level-one title")
	body = next(cell for cell in cells if cell.name == "body")
	body_headings, body_items, body_images, body_tables = body_parts(body.blocks)
	if len(body_headings) > 1 or any(heading.level != 2 for heading in body_headings):
		offending = next((heading.location for heading in body_headings if heading.level != 2),
			body_headings[1].location if len(body_headings) > 1 else body.location)
		raise source_error(offending, f"{spec.name} body supports one optional level-two heading")
	validate_flow_region(body.blocks, body.location, f"{spec.name} body")
	if body_tables:
		return
	if not spec.allows_root_body:
		offending = next((block.location for block in body.blocks if isinstance(block,
			slide_lib.native_model.Image)), body.location)
		raise source_error(offending, f"{spec.name} slides require one body mode: editable text or component images")
	if not body_headings and not body_items and not body_images:
		raise source_error(body.location, f"{spec.name} slides require editable body text or one component image")
	if len(body_images) > 6:
		raise source_error(body_images[6].location,
			f"{spec.name} slides support at most six contained component images")


def citation_has_math(inlines: tuple[slide_lib.native_model.Inline, ...]) -> bool:
	"""Keep footer citations native text rather than equation images."""
	for inline in inlines:
		if isinstance(inline, slide_lib.native_model.InlineMath):
			return True
		if hasattr(inline, "children") and citation_has_math(inline.children):
			return True
	return False


def validate_citation(source: slide_lib.native_model.Slide) -> None:
	"""Share the citation text contract between lint and native compilation."""
	for block in source.citation:
		if not isinstance(block, slide_lib.native_model.Paragraph) or block.reveal is not None:
			raise source_error(
				block.location,
				"@citation supports plain or formatted text paragraphs and links, without reveals")
		validate_text_attributes(block, source.layout_class)
		if citation_has_math(block.inlines):
			raise source_error(
				block.location,
				"@citation uses native text; write mathematical names with native sub/superscripts")
