"""Build immutable physical objects from resolved layout contracts and measurements."""

import dataclasses
import math

import slide_lib.layout_table_measurement
import slide_lib.layout_size_selection
import slide_lib.capacity_report
import slide_lib.layout_measurement
import slide_lib.layout_flow_measurement
import slide_lib.layout_source_facts
import slide_lib.layout_registry
import slide_lib.layout_validation
import slide_lib.editable_text
import slide_lib.layout_content
import slide_lib.layout_model
import slide_lib.layout_object_builders
import slide_lib.layout_primitives
import slide_lib.layout_specialty_builders
import slide_lib.multiple_choice_layout
import slide_lib.native_model
import slide_lib.presentation_theme
import slide_lib.comparison_layout


ANSWER = "7B1E2B"

def compile_slide(deck: slide_lib.native_model.Deck, source: slide_lib.native_model.Slide,
		theme: slide_lib.presentation_theme.PresentationTheme, index: int,
		session: slide_lib.layout_measurement.MeasurementSession | None = None) -> slide_lib.layout_model.LayoutSlide:
	"""Compile one validated semantic slide without publishing a partial deck."""
	slide_lib.layout_model.reject_unsupported_source_facts(
		slide_lib.layout_source_facts.unsupported_facts(source))
	session = session or slide_lib.layout_measurement.MeasurementSession(theme)
	contract = slide_lib.layout_registry.contract_for(source.layout_class)
	if source.layout_class == "multiple-choice":
		return _multiple_choice(deck, source, theme, index, contract, session)
	if source.layout_class == "talking-points":
		slide_lib.layout_validation.validate_layout_source(source, contract)
		return _talking_points_slide(source, theme, index, contract, session)
	if source.layout_class in ("prompt", "movie-panel"):
		# Validate specialized slots at direct compiler entry too.
		slide_lib.layout_validation.validate_layout_source(source, contract)
	if source.layout_class == "prompt":
		return _prompt_slide(deck, source, theme, index, contract, session)
	if source.layout_class == "gallery":
		return _gallery(deck, source, theme, index, contract, session)
	if source.layout_class == "big-image":
		components = slide_lib.layout_specialty_builders.big_image_components(
			deck, source, theme, contract, session)
		return _slide(source, index, contract, list(components.slots),
			list(components.objects), components.surface)
	if source.layout_class == "title-only":
		return _title_only_slide(deck, source, theme, index, contract, session)
	if source.layout_class == "theend":
		components = slide_lib.layout_specialty_builders.theend_components(
			deck, source, theme, contract, session)
		return _slide(source, index, contract, list(components.slots),
			list(components.objects), components.surface)
	if not contract.slot_names:
		return _heading_slide(source, theme, index, contract, session)
	return _standard_slide(deck, source, theme, index, contract, session)


def _prompt_slide(deck: slide_lib.native_model.Deck, source: slide_lib.native_model.Slide,
		theme: slide_lib.presentation_theme.PresentationTheme, index: int,
		contract: slide_lib.layout_primitives.LayoutContract,
		session: slide_lib.layout_measurement.MeasurementSession) -> slide_lib.layout_model.LayoutSlide:
	"""Give an icebreaker a colored prompt and room for required examples."""
	title = _root_title(source)
	prompt_rectangle = slide_lib.layout_primitives.LogicalRectangle(
		155, 190 if title else 155, 970, 165 if title else 200)
	examples_rectangle = slide_lib.layout_primitives.LogicalRectangle(155, 390, 970, 315)
	prompt_color = ANSWER
	card_style = slide_lib.layout_content.ShapeStyle(slide_lib.layout_primitives.StyleRole.ULTRA_LIGHT,
		slide_lib.layout_primitives.StyleRole.ULTRA_LIGHT, 1,
		slide_lib.layout_primitives.LinePattern.NONE, 22)
	if theme.color_theme_name == "genetics":
		# Palette Red Dark needs a white surface to meet the 5.5:1 house target.
		prompt_color = "D40000"
		card_style = slide_lib.layout_content.ShapeStyle(slide_lib.layout_primitives.StyleRole.DECORATION,
			slide_lib.layout_primitives.StyleRole.SUBSUBSECTION, 2,
			slide_lib.layout_primitives.LinePattern.SOLID, 22)
	panel = slide_lib.layout_content.ShapeContent(slide_lib.layout_primitives.ShapeKind.ROUNDED_RECTANGLE,
		card_style,
		slide_lib.layout_primitives.ObjectAccessibility(decorative=True))
	objects = [slide_lib.layout_model.LayoutObject("prompt-card",
		slide_lib.layout_primitives.PresentationRole.GRAPHIC,
		slide_lib.layout_primitives.StyleRole.DECORATION,
		slide_lib.layout_primitives.LogicalRectangle(105, 140, 1070, 605),
		slide_lib.layout_primitives.ObjectLayer.DECORATION, 0, 0, panel,
		origin=slide_lib.layout_primitives.LayoutObjectOrigin.THEME)]
	slots = []
	regions = []
	if title is not None:
		regions.append(("title", (title,),
			slide_lib.layout_primitives.LogicalRectangle(110, 55, 1060, 70), 36.0, "172033", True))
	for name, rectangle, preferred, color, bold in (
			("prompt", prompt_rectangle, 40.0, prompt_color, True),
			("examples", examples_rectangle, 26.0, "333333", False)):
		cell = next(cell for cell in source.cells if cell.name == name)
		regions.append((name, cell.blocks, rectangle, preferred, color, bold))
	for name, blocks, rectangle, preferred, color, bold in regions:
		location = blocks[0].location
		frame = _frame_text()
		measurement = slide_lib.layout_measurement.text_frame_measurement(rectangle)
		size = slide_lib.layout_size_selection.select_size(
			slide_lib.layout_measurement.items_for(blocks), measurement, preferred,
			theme.body_floor_size_pt, theme, location, contract.name, name, session, bold=bold)
		text_role = slide_lib.layout_primitives.StyleRole.TITLE if name == "title" \
			else slide_lib.layout_primitives.StyleRole.BODY
		text = slide_lib.layout_object_builders.text_content(blocks, size,
			theme.body_floor_size_pt, text_role, color,
			measurement.wrapping_extent, theme, bold=bold, session=session)
		if name != "examples":
			frame = dataclasses.replace(frame,
				vertical_alignment=slide_lib.layout_primitives.VerticalAlignment.MIDDLE)
			text = dataclasses.replace(text, paragraphs=tuple(dataclasses.replace(paragraph,
				properties=dataclasses.replace(paragraph.properties,
					horizontal_alignment=slide_lib.layout_primitives.HorizontalAlignment.CENTER))
				for paragraph in text.paragraphs))
		placeholder = slide_lib.layout_primitives.PlaceholderKind.TITLE if name == "title" \
			else slide_lib.layout_primitives.PlaceholderKind.OUTLINE
		role = slide_lib.layout_primitives.PresentationRole.TITLE if name == "title" \
			else slide_lib.layout_primitives.PresentationRole.OUTLINE
		order = len(slots)
		slots.append(_slot(name, placeholder, role, rectangle, order, frame, text_role))
		objects.append(slide_lib.layout_model.LayoutObject(name, role, text_role, rectangle,
			slide_lib.layout_primitives.ObjectLayer.LAYOUT, order + 1, order, text, frame,
			name, name, placeholder, location,
			slide_lib.layout_object_builders.reveal_targets(name, blocks, order)))
	return _slide(source, index, contract, slots, objects)


#============================================
def _talking_points_slide(source: slide_lib.native_model.Slide,
		theme: slide_lib.presentation_theme.PresentationTheme, index: int,
		contract: slide_lib.layout_primitives.LayoutContract,
		session: slide_lib.layout_measurement.MeasurementSession) -> slide_lib.layout_model.LayoutSlide:
	"""Place a topic summary, its full questions, and three student readings separately."""
	title = _root_title(source)
	title_theme = dataclasses.replace(theme, standard_title_size_pt=32.0)
	content, title_object = _content_area(source, title, title_theme, contract, index, session)
	summary = next(cell for cell in source.cells if cell.name == "summary")
	questions = next(cell for cell in source.cells if cell.name == "questions")
	wikipedia = next(cell for cell in source.cells if cell.name == "wikipedia")
	width = content.width
	summary_inset = 20.0
	summary_text_width = width - 2 * summary_inset
	summary_size = slide_lib.layout_size_selection.select_size(
		slide_lib.layout_measurement.items_for(summary.blocks),
		slide_lib.layout_measurement.TextFrameMeasurement(summary_text_width, content.height),
		theme.body_floor_size_pt, theme.body_floor_size_pt, theme, summary.location,
		contract.name, "summary", session)
	summary_height = slide_lib.layout_measurement.text_height(
		slide_lib.layout_measurement.items_for(summary.blocks), summary_size, summary_text_width,
		theme, session) + 10
	summary_card_height = max(summary_height + 24, 58)
	wikipedia_size = 20.0
	wikipedia_height = slide_lib.layout_measurement.text_height(
		slide_lib.layout_measurement.items_for(wikipedia.blocks), wikipedia_size, width, theme, session) + 10
	wikipedia_bottom = 757.0
	if summary_card_height + wikipedia_height + 36 >= wikipedia_bottom - content.y:
		raise slide_lib.capacity_report.PhysicalCapacityError(source.location, contract.name,
			"questions", theme.body_floor_size_pt,
			slide_lib.capacity_report.CapacityCause.PARAGRAPH_LIST,
			slide_lib.layout_primitives.MIN_SERIALIZABLE_FONT_SIZE_PT)
	summary_card_rectangle = slide_lib.layout_primitives.LogicalRectangle(
		content.x, content.y, width, summary_card_height)
	summary_rectangle = slide_lib.layout_primitives.LogicalRectangle(
		content.x + summary_inset, content.y + 12, summary_text_width, summary_height)
	wikipedia_rectangle = slide_lib.layout_primitives.LogicalRectangle(
		content.x, wikipedia_bottom - wikipedia_height, width, wikipedia_height)
	questions_rectangle = slide_lib.layout_primitives.LogicalRectangle(
		content.x, summary_card_rectangle.y + summary_card_rectangle.height + 18, width,
		wikipedia_rectangle.y - (summary_card_rectangle.y + summary_card_rectangle.height + 36))
	frame = _frame_text()
	slots: list[slide_lib.layout_model.LayoutSlot] = []
	objects: list[slide_lib.layout_model.LayoutObject] = []
	if title_object is not None:
		slots.append(_slot("title", slide_lib.layout_primitives.PlaceholderKind.TITLE,
			slide_lib.layout_primitives.PresentationRole.TITLE, title_object.rectangle, 0,
			title_object.frame_text, slide_lib.layout_primitives.StyleRole.TITLE))
		objects.append(title_object)
	card = slide_lib.layout_content.ShapeContent(
		slide_lib.layout_primitives.ShapeKind.ROUNDED_RECTANGLE,
		slide_lib.layout_content.ShapeStyle(slide_lib.layout_primitives.StyleRole.ULTRA_LIGHT,
			slide_lib.layout_primitives.StyleRole.ULTRA_LIGHT, 1,
			slide_lib.layout_primitives.LinePattern.NONE, 12),
		slide_lib.layout_content.ObjectAccessibility(decorative=True))
	objects.append(slide_lib.layout_model.LayoutObject("summary-card",
		slide_lib.layout_primitives.PresentationRole.GRAPHIC,
		slide_lib.layout_primitives.StyleRole.DECORATION, summary_card_rectangle,
		slide_lib.layout_primitives.ObjectLayer.DECORATION, len(objects), len(objects), card,
		origin=slide_lib.layout_primitives.LayoutObjectOrigin.THEME))
	for name, cell, rectangle, size, floor in (
			("summary", summary, summary_rectangle, summary_size, theme.body_floor_size_pt),
			("questions", questions, questions_rectangle, theme.ordinary_body_size_pt, theme.body_floor_size_pt),
			("wikipedia", wikipedia, wikipedia_rectangle, wikipedia_size, wikipedia_size)):
		order = len(slots)
		slots.append(_slot(name, slide_lib.layout_primitives.PlaceholderKind.OUTLINE,
			slide_lib.layout_primitives.PresentationRole.OUTLINE, rectangle, order, frame,
			slide_lib.layout_primitives.StyleRole.OUTLINE))
		if name == "questions":
			# Keep the last question clear when Impress wraps a line earlier.
			measurement = slide_lib.layout_measurement.TextFrameMeasurement(
				rectangle.width - 20, rectangle.height - 24)
			size = slide_lib.layout_size_selection.select_size(
				slide_lib.layout_measurement.items_for(cell.blocks), measurement,
				size, floor, theme, cell.location, contract.name, name, session)
		# Let Impress wrap these editable paragraphs using its own line metrics.
		item = slide_lib.layout_object_builders.text_object(name, cell.blocks, rectangle,
			size, floor, slide_lib.layout_primitives.StyleRole.OUTLINE, frame, name,
			len(objects), slide_lib.layout_primitives.PlaceholderKind.OUTLINE, theme,
			session=session, balance=False)
		if name == "wikipedia":
			text = dataclasses.replace(item.content, paragraphs=tuple(
				dataclasses.replace(paragraph, inlines=tuple(
					dataclasses.replace(run, style=dataclasses.replace(run.style, size_pt=wikipedia_size))
					if isinstance(run, slide_lib.layout_content.TextRun) else run
					for run in paragraph.inlines)) for paragraph in item.content.paragraphs))
			item = dataclasses.replace(item, content=text)
		objects.append(item)
	decorations = slide_lib.layout_specialty_builders.teaching_decorations(theme, len(objects))
	objects = [*decorations, *(dataclasses.replace(item, z_index=item.z_index + len(decorations))
		for item in objects)]
	return _slide(source, index, contract, slots, objects)


def _standard_slide(deck: slide_lib.native_model.Deck, source: slide_lib.native_model.Slide,
		theme: slide_lib.presentation_theme.PresentationTheme, index: int,
		contract: slide_lib.layout_primitives.LayoutContract,
		session: slide_lib.layout_measurement.MeasurementSession) -> slide_lib.layout_model.LayoutSlide:
	"""Measure title/body capacity, select once, then construct one physical slide."""
	title_size = _title_size_for_source(deck, source, theme, contract, session)
	return _standard_slide_at_theme(deck, source,
		dataclasses.replace(theme, standard_title_size_pt=title_size), index, contract, session)

def _title_size_for_source(deck: slide_lib.native_model.Deck, source: slide_lib.native_model.Slide,
		theme: slide_lib.presentation_theme.PresentationTheme,
		contract: slide_lib.layout_primitives.LayoutContract,
		session: slide_lib.layout_measurement.MeasurementSession) -> float:
	"""Select a physically fitting title before independent body recovery."""
	title = _root_title(source)
	if title is None:
		return theme.standard_title_size_pt
	def content_geometry(size: float) -> slide_lib.layout_primitives.LogicalRectangle | None:
		geometry = _title_geometry(title, size, theme, contract, session)
		return geometry[1] if geometry is not None else None
	size = slide_lib.layout_size_selection.largest_fitting_size(
		theme.standard_title_size_pt, theme.title_floor_size_pt,
		lambda candidate: content_geometry(candidate) is not None)
	if size is not None:
		return size
	return slide_lib.layout_size_selection.select_title_size(
		theme.standard_title_size_pt, theme.title_floor_size_pt,
		content_geometry,
		lambda _content: False, title.location, contract.name, "title", session)
def _title_geometry(title: slide_lib.native_model.Heading, size: float,
		theme: slide_lib.presentation_theme.PresentationTheme,
		contract: slide_lib.layout_primitives.LayoutContract,
		session: slide_lib.layout_measurement.MeasurementSession
		) -> tuple[slide_lib.layout_primitives.LogicalRectangle,
			slide_lib.layout_primitives.LogicalRectangle] | None:
	"""Return the final title frame and remaining body area for one measured candidate."""
	title_rectangle = slide_lib.layout_primitives.LogicalRectangle(60, 52, 1160, 672)
	measure = slide_lib.layout_measurement.text_frame_measurement(title_rectangle)
	height = slide_lib.layout_measurement.paragraph_height(title.inlines, size, measure.wrapping_extent,
		theme, bold=True, session=session)
	reserved_height = height + 8
	if not slide_lib.layout_measurement.text_frame_fits(reserved_height + 24, measure, theme):
		return None
	title_rectangle = slide_lib.layout_primitives.LogicalRectangle(60, 52, 1160, reserved_height)
	content = slide_lib.layout_primitives.LogicalRectangle(60, 52 + reserved_height + 24, 1160,
		slide_lib.layout_measurement.CONTENT_BOTTOM - (52 + reserved_height + 24))
	return title_rectangle, content

def _body_fits_floor(deck: slide_lib.native_model.Deck, source: slide_lib.native_model.Slide,
		contract: slide_lib.layout_primitives.LayoutContract,
		content: slide_lib.layout_primitives.LogicalRectangle,
		theme: slide_lib.presentation_theme.PresentationTheme,
		session: slide_lib.layout_measurement.MeasurementSession) -> bool:
	cells = {cell.name: cell for cell in source.cells}
	if contract.name == "image-comparison":
		return slide_lib.comparison_layout.rectangles(source, content, theme, session) is not None
	return all(_cell_fits_floor(deck, cells[name], rectangle, theme, session)
		for name, rectangle in zip(contract.slot_names,
			slide_lib.layout_measurement.slot_rectangles(contract.name, content)))

def _cell_fits_floor(deck: slide_lib.native_model.Deck, cell: slide_lib.native_model.Cell,
		rectangle: slide_lib.layout_primitives.LogicalRectangle,
		theme: slide_lib.presentation_theme.PresentationTheme,
		session: slide_lib.layout_measurement.MeasurementSession) -> bool:
	blocks = cell.blocks
	images = tuple(block for block in blocks if isinstance(block, slide_lib.native_model.Image))
	tables = tuple(block for block in blocks if isinstance(block, slide_lib.native_model.Table))
	text = tuple(block for block in blocks if isinstance(block,
		(slide_lib.native_model.Heading, slide_lib.native_model.Paragraph, slide_lib.native_model.ListBlock)))
	if tables and len(blocks) == 1:
		return slide_lib.layout_measurement.text_frame_fits(slide_lib.layout_table_measurement.table_height(
			tables[0], theme.body_floor_size_pt, rectangle.width, theme, session),
			slide_lib.layout_measurement.text_frame_measurement(rectangle), theme)
	if tables or images and text or any(isinstance(block, slide_lib.native_model.Heading) for block in text) or (
		len(text) > 1 and any(slide_lib.editable_text.has_reveal(block) for block in text)):
		return slide_lib.layout_flow_measurement.mixed_flow_allocation(deck, text + tables, images, rectangle,
			theme.body_floor_size_pt, theme, session) is not None
	if text:
		measure = slide_lib.layout_measurement.text_frame_measurement(rectangle)
		return slide_lib.layout_measurement.text_frame_fits(slide_lib.layout_measurement.text_height(
			slide_lib.layout_measurement.items_for(text), theme.body_floor_size_pt,
			measure.wrapping_extent, theme, session), measure, theme)
	return True
def _standard_slide_at_theme(deck: slide_lib.native_model.Deck, source: slide_lib.native_model.Slide,
		theme: slide_lib.presentation_theme.PresentationTheme, index: int,
		contract: slide_lib.layout_primitives.LayoutContract,
		session: slide_lib.layout_measurement.MeasurementSession) -> slide_lib.layout_model.LayoutSlide:
	"""Build title, named cells, local headings, text, tables, and component images."""
	title = _root_title(source)
	content, title_object = _content_area(source, title, theme, contract, index, session)
	if contract.name == "image-comparison":
		rectangles = slide_lib.comparison_layout.rectangles(source, content, theme, session)
		if rectangles is None:
			raise ValueError(f"{source.location}: image-comparison captions leave no diagram space")
	else:
		rectangles = slide_lib.layout_measurement.slot_rectangles(contract.name, content)
	slots: list[slide_lib.layout_model.LayoutSlot] = []
	objects: list[slide_lib.layout_model.LayoutObject] = []
	if title_object is not None:
		slots.append(_slot("title", slide_lib.layout_primitives.PlaceholderKind.TITLE,
			slide_lib.layout_primitives.PresentationRole.TITLE, title_object.rectangle, 0,
			title_object.frame_text, slide_lib.layout_primitives.StyleRole.TITLE))
		objects.append(title_object)
	for order, (name, rectangle) in enumerate(zip(contract.slot_names, rectangles), start=len(slots)):
		frame = _frame_text()
		cell = next(cell for cell in source.cells if cell.name == name)
		cell_objects = _cell_objects(deck, cell, rectangle, theme, contract, name, len(objects), frame,
			session, occupy_placeholder=False)
		if contract.name == "one-panel" and title is None and len(cell_objects) == 1 \
				and all(isinstance(block, (slide_lib.native_model.Paragraph,
					slide_lib.native_model.ListBlock)) for block in cell.blocks):
			# Center the text vertically without changing its authored horizontal alignment.
			item = cell_objects[0]
			cell_objects[0] = dataclasses.replace(item, frame_text=dataclasses.replace(
				item.frame_text, vertical_alignment=slide_lib.layout_primitives.VerticalAlignment.MIDDLE))
		slots.append(_occupy_primary_slot(name, rectangle, order, cell_objects))
		objects.extend(cell_objects)
	if contract.name in ("bookend", "definitions"):
		decorations = slide_lib.layout_specialty_builders.teaching_decorations(
			theme, len(objects))
		objects = [*decorations, *(dataclasses.replace(item, z_index=item.z_index + len(decorations))
			for item in objects)]
	if contract.name == "reference":
		border, label = slide_lib.layout_specialty_builders.reference_decorations(
			source, theme, len(objects), session)
		objects = [border, *(dataclasses.replace(item, z_index=item.z_index + 1)
			for item in objects), dataclasses.replace(label, z_index=label.z_index + 1)]
	return _slide(source, index, contract, slots, objects)
def _heading_slide(source: slide_lib.native_model.Slide,
		theme: slide_lib.presentation_theme.PresentationTheme, index: int,
		contract: slide_lib.layout_primitives.LayoutContract,
		session: slide_lib.layout_measurement.MeasurementSession) -> slide_lib.layout_model.LayoutSlide:
	"""Build title-only, title-slide, section, and blank slide physical frames."""
	headings = tuple(block for block in source.blocks if isinstance(block, slide_lib.native_model.Heading))
	if contract.name == "theend":
		components = slide_lib.layout_specialty_builders.theend_components(
			headings[0], theme, contract, session)
		return _slide(source, index, contract, list(components.slots),
			list(components.objects), components.surface)
	if contract.name in ("section", "subsection", "subsubsection", "question-ask"):
		components = slide_lib.layout_specialty_builders.section_components(
			headings, theme, contract, session)
		return _slide(source, index, contract, list(components.slots),
			list(components.objects), components.surface)
	slots: list[slide_lib.layout_model.LayoutSlot] = []
	objects: list[slide_lib.layout_model.LayoutObject] = []
	is_title_slide = contract.name == "title-slide"
	text_order = 2 if is_title_slide and len(headings) > 1 else 0
	if headings:
		title = headings[0]
		rectangle = _master_rectangle(theme.title_frame, theme) if is_title_slide else \
			slide_lib.layout_primitives.LogicalRectangle(110, 180, 1060, 250)
		frame = dataclasses.replace(_frame_text(),
			vertical_alignment=slide_lib.layout_primitives.VerticalAlignment.MIDDLE) if is_title_slide else _frame_text()
		size = slide_lib.layout_size_selection.select_fixed_heading_size((title,), rectangle,
			theme.standard_title_size_pt, theme.title_floor_size_pt, theme, contract.name, "title",
			slide_lib.capacity_report.CapacityCause.TITLE, True, session)
		slots.append(_slot("title", slide_lib.layout_primitives.PlaceholderKind.TITLE,
			slide_lib.layout_primitives.PresentationRole.TITLE, rectangle, 0, frame,
			slide_lib.layout_primitives.StyleRole.TITLE))
		objects.append(slide_lib.layout_object_builders.text_object("title", title, rectangle, size,
			theme.title_floor_size_pt, slide_lib.layout_primitives.StyleRole.TITLE, frame, "title",
			text_order,
			slide_lib.layout_primitives.PlaceholderKind.TITLE, theme, bold=True, session=session))
	if len(headings) > 1:
		rectangle = _master_rectangle(theme.outline_frame, theme)
		frame = dataclasses.replace(_frame_text(),
			vertical_alignment=slide_lib.layout_primitives.VerticalAlignment.MIDDLE)
		size = slide_lib.layout_size_selection.select_fixed_heading_size(headings[1:], rectangle,
			theme.ordinary_body_size_pt, theme.body_floor_size_pt, theme, contract.name, "subtitle",
			slide_lib.capacity_report.CapacityCause.LOCAL_HEADING, False, session)
		slots.append(_slot("subtitle", slide_lib.layout_primitives.PlaceholderKind.SUBTITLE,
			slide_lib.layout_primitives.PresentationRole.SUBTITLE, rectangle, len(slots), frame,
			slide_lib.layout_primitives.StyleRole.SUBTITLE))
		objects.append(slide_lib.layout_object_builders.text_object("subtitle", headings[1:], rectangle, size,
			theme.body_floor_size_pt, slide_lib.layout_primitives.StyleRole.SUBTITLE, frame, "subtitle",
			text_order + 1, slide_lib.layout_primitives.PlaceholderKind.SUBTITLE, theme,
			session=session))
	if is_title_slide and len(headings) > 1:
		objects = list(slide_lib.layout_specialty_builders.title_slide_decorations(theme)) + objects
	return _slide(source, index, contract, slots, objects)

def _title_only_slide(deck: slide_lib.native_model.Deck, source: slide_lib.native_model.Slide, theme: slide_lib.presentation_theme.PresentationTheme, index: int,
		contract: slide_lib.layout_primitives.LayoutContract,
		session: slide_lib.layout_measurement.MeasurementSession) -> slide_lib.layout_model.LayoutSlide:
	"""Place ordinary root body objects below Title Only's native title member."""
	title = _root_title(source)
	if title is None:
		raise ValueError("title-only requires its validated leading title")
	title_rectangle = slide_lib.layout_primitives.LogicalRectangle(110, 180, 1060, 250)
	frame = _frame_text()
	title_size = slide_lib.layout_size_selection.select_fixed_heading_size((title,), title_rectangle,
		theme.standard_title_size_pt, theme.title_floor_size_pt, theme, contract.name, "title", slide_lib.capacity_report.CapacityCause.TITLE, True, session)
	slots = [_slot("title", slide_lib.layout_primitives.PlaceholderKind.TITLE,
		slide_lib.layout_primitives.PresentationRole.TITLE, title_rectangle, 0, frame, slide_lib.layout_primitives.StyleRole.TITLE)]
	objects = [slide_lib.layout_object_builders.text_object("title", title, title_rectangle, title_size, theme.title_floor_size_pt,
		slide_lib.layout_primitives.StyleRole.TITLE, frame, "title", 0, slide_lib.layout_primitives.PlaceholderKind.TITLE, theme, bold=True, session=session)]
	body = tuple(block for block in source.blocks if block is not title)
	if body:
		content = slide_lib.layout_primitives.LogicalRectangle(60, 454, 1160,
			slide_lib.layout_measurement.CONTENT_BOTTOM - 454)
		cell = slide_lib.native_model.Cell(source.location, body, "body")
		slots.append(_slot("body", slide_lib.layout_primitives.PlaceholderKind.NONE,
			slide_lib.layout_primitives.PresentationRole.CONTENT, content, 1, frame, slide_lib.layout_primitives.StyleRole.BODY))
		objects.extend(_cell_objects(deck, cell, content, theme, contract, "body", len(objects), frame,
			session, occupy_placeholder=False))
	return _slide(source, index, contract, slots, objects)

def _master_rectangle(frame: slide_lib.presentation_theme.FrameGeometry,
		theme: slide_lib.presentation_theme.PresentationTheme) -> slide_lib.layout_primitives.LogicalRectangle:
	"""Convert an authoritative master-frame fact to compiler logical geometry."""
	logical_per_cm = 360000.0 / theme.emu_per_logical_pixel
	return slide_lib.layout_primitives.LogicalRectangle(
		frame.x_cm * logical_per_cm, frame.y_cm * logical_per_cm,
		frame.width_cm * logical_per_cm, frame.height_cm * logical_per_cm)


def _content_area(source: slide_lib.native_model.Slide, title: slide_lib.native_model.Heading | None,
		theme: slide_lib.presentation_theme.PresentationTheme, contract: slide_lib.layout_primitives.LayoutContract,
		index: int, session: slide_lib.layout_measurement.MeasurementSession) -> tuple[slide_lib.layout_primitives.LogicalRectangle, slide_lib.layout_model.LayoutObject | None]:
	"""Reserve a title at a bounded point size and return remaining body area."""
	if title is None:
		top = 52 if contract.name == "one-panel" else 82
		return slide_lib.layout_primitives.LogicalRectangle(60, top, 1160,
			slide_lib.layout_measurement.CONTENT_BOTTOM - top), None
	geometry = _title_geometry(title, theme.standard_title_size_pt, theme, contract, session)
	size = theme.standard_title_size_pt
	if geometry is None:
		size = slide_lib.layout_size_selection.largest_fitting_size(
			theme.standard_title_size_pt,
			slide_lib.layout_primitives.MIN_SERIALIZABLE_FONT_SIZE_PT,
			lambda candidate: _title_geometry(title, candidate, theme, contract, session) is not None)
		if size is None:
			raise slide_lib.capacity_report.PhysicalCapacityError(title.location, contract.name,
				"title", theme.title_floor_size_pt,
				slide_lib.capacity_report.CapacityCause.TITLE,
				slide_lib.layout_primitives.MIN_SERIALIZABLE_FONT_SIZE_PT)
		if size < theme.title_floor_size_pt:
			session.record_capacity(title.location, contract.name, "title", size,
				theme.title_floor_size_pt, slide_lib.capacity_report.CapacityCause.TITLE)
		geometry = _title_geometry(title, size, theme, contract, session)
	if geometry is None:
		raise slide_lib.capacity_report.PhysicalCapacityError(title.location, contract.name,
			"title", theme.title_floor_size_pt, slide_lib.capacity_report.CapacityCause.TITLE,
			slide_lib.layout_primitives.MIN_SERIALIZABLE_FONT_SIZE_PT)
	rectangle, content = geometry
	frame = _frame_text()
	title_object = slide_lib.layout_object_builders.text_object("title", title, rectangle, size,
		theme.title_floor_size_pt, slide_lib.layout_primitives.StyleRole.TITLE, frame, "title", 0,
		slide_lib.layout_primitives.PlaceholderKind.TITLE, theme, bold=True, session=session)
	return content, title_object

def _cell_objects(deck: slide_lib.native_model.Deck, cell: slide_lib.native_model.Cell,
		rectangle: slide_lib.layout_primitives.LogicalRectangle,
		theme: slide_lib.presentation_theme.PresentationTheme, contract: slide_lib.layout_primitives.LayoutContract,
		slot_name: str, order: int, frame: slide_lib.layout_primitives.FrameTextProperties,
		session: slide_lib.layout_measurement.MeasurementSession, occupy_placeholder: bool = True) -> list[slide_lib.layout_model.LayoutObject]:
	"""Build source-ordered content inside one named layout slot."""
	objects: list[slide_lib.layout_model.LayoutObject] = []
	blocks = cell.blocks
	content_blocks = blocks
	images = tuple(block for block in content_blocks if isinstance(block,
		slide_lib.native_model.Image))
	tables = tuple(block for block in content_blocks if isinstance(block, slide_lib.native_model.Table))
	text_blocks = tuple(block for block in content_blocks if isinstance(block,
		(slide_lib.native_model.Heading, slide_lib.native_model.Paragraph, slide_lib.native_model.ListBlock)))
	if tables and len(content_blocks) == 1:
		objects.append(slide_lib.layout_object_builders.table_object(
			f"{slot_name}-table", tables[0], rectangle, theme, contract.name,
			slot_name, order, frame, session=session))
		return objects
	if tables or images and text_blocks or any(isinstance(block, slide_lib.native_model.Heading) for block in text_blocks):
		return _ordered_flow(deck, content_blocks, rectangle, theme, contract.name, slot_name, order, frame, session)
	if images:
		width = (rectangle.width - 12 * (len(images) - 1)) / len(images)
		for image_index, image in enumerate(images):
			allocation = slide_lib.layout_primitives.LogicalRectangle(rectangle.x + image_index * (width + 12), rectangle.y, width, rectangle.height)
			objects.append(slide_lib.layout_object_builders.picture_object(
				f"{slot_name}-image-{image_index}", deck, image, allocation, slot_name,
				order + len(objects)))
		return objects
	if text_blocks:
		if occupy_placeholder and len(text_blocks) > 1 and any(slide_lib.editable_text.has_reveal(block)
				for block in text_blocks):
			flow = _ordered_flow(deck, text_blocks, rectangle, theme, contract.name, slot_name,
				order + len(objects), frame, session)
			first = flow[0]
			flow[0] = dataclasses.replace(first,
				layer=slide_lib.layout_primitives.ObjectLayer.LAYOUT,
				presentation_member_id=slot_name,
				placeholder_kind=slide_lib.layout_primitives.PlaceholderKind.OUTLINE)
			return objects + flow
		items = slide_lib.layout_measurement.items_for(text_blocks)
		size = slide_lib.layout_size_selection.select_size(items, slide_lib.layout_measurement.text_frame_measurement(rectangle), theme.ordinary_body_size_pt,
			theme.body_floor_size_pt, theme, text_blocks[0].location, contract.name, slot_name, session,
			slide_lib.capacity_report.CapacityCause.PARAGRAPH_LIST)
		objects.append(slide_lib.layout_object_builders.text_object(
			slot_name, _paragraph_block(text_blocks), rectangle, size,
			theme.body_floor_size_pt, slide_lib.layout_primitives.StyleRole.OUTLINE, frame, slot_name,
			order + len(objects), slide_lib.layout_primitives.PlaceholderKind.OUTLINE if occupy_placeholder else
			slide_lib.layout_primitives.PlaceholderKind.NONE, theme, session=session))
	return objects

def _ordered_flow(deck: slide_lib.native_model.Deck, blocks: tuple[slide_lib.native_model.Block, ...],
		rectangle: slide_lib.layout_primitives.LogicalRectangle,
		theme: slide_lib.presentation_theme.PresentationTheme, layout: str, slot: str, order: int,
		frame: slide_lib.layout_primitives.FrameTextProperties,
		session: slide_lib.layout_measurement.MeasurementSession) -> list[slide_lib.layout_model.LayoutObject]:
	"""Plan mixed paragraph/list/table/image source in its authored vertical order."""
	images = tuple(block for block in blocks if isinstance(block, slide_lib.native_model.Image))
	text = tuple(block for block in blocks if not isinstance(block, slide_lib.native_model.Image))
	selected = _select_mixed_flow_allocation(deck, text, images, rectangle, theme, layout, slot, session)
	size, heights = selected.size_pt, selected.heights
	objects: list[slide_lib.layout_model.LayoutObject] = []
	y = rectangle.y
	for block, height in zip(selected.blocks, heights):
		allocation = slide_lib.layout_primitives.LogicalRectangle(rectangle.x, y, rectangle.width, height)
		object_id = f"{slot}-{len(objects)}"
		if isinstance(block, (slide_lib.native_model.Heading, slide_lib.native_model.Paragraph, slide_lib.native_model.ListBlock)):
			is_heading = isinstance(block, slide_lib.native_model.Heading)
			role = (slide_lib.layout_primitives.StyleRole.LOCAL_HEADING if is_heading
				else slide_lib.layout_primitives.StyleRole.OUTLINE)
			objects.append(slide_lib.layout_object_builders.text_object(
				object_id, block, allocation, size, theme.body_floor_size_pt,
				role, frame, slot, order + len(objects),
				slide_lib.layout_primitives.PlaceholderKind.NONE, theme, bold=is_heading, session=session))
		elif isinstance(block, slide_lib.native_model.Table):
			objects.append(slide_lib.layout_object_builders.table_object(
				object_id, block, allocation, theme, layout, slot, order + len(objects), frame,
				selected_size=size, session=session))
		elif isinstance(block, slide_lib.native_model.Image):
			objects.append(slide_lib.layout_object_builders.picture_object(
				object_id, deck, block, allocation, slot, order + len(objects)))
		else:
			raise ValueError(f"{block.location.path}:{block.location.line}: unsupported ordered flow block")
		y += height + 12
	return objects

def _select_mixed_flow_allocation(deck: slide_lib.native_model.Deck,
		text_blocks: tuple[slide_lib.native_model.Block, ...], images: tuple[slide_lib.native_model.Image, ...],
		rectangle: slide_lib.layout_primitives.LogicalRectangle,
		theme: slide_lib.presentation_theme.PresentationTheme, layout: str, slot: str,
		session: slide_lib.layout_measurement.MeasurementSession) -> slide_lib.layout_flow_measurement.MixedFlowAllocation:
	"""Maximize font sizes plus displayed image widths, preserving readability before review fallback."""
	cause = (slide_lib.capacity_report.CapacityCause.MIXED_READABILITY if images
		else slide_lib.capacity_report.CapacityCause.MIXED_FLOW)
	for review in (False, True):
		best = None
		for half_point in range(math.floor(theme.ordinary_body_size_pt * 2),
				math.ceil(theme.body_floor_size_pt * 2) - 1, -1):
			allocation = slide_lib.layout_flow_measurement.mixed_flow_allocation(deck, text_blocks,
				images, rectangle, half_point / 2, theme, session, review=review)
			if allocation is not None and (best is None or
					(allocation.score, allocation.size_pt) > (best.score, best.size_pt)):
				best = allocation
		if best is not None:
			if review:
				session.record_capacity(text_blocks[0].location, layout, slot, best.size_pt,
					theme.body_floor_size_pt, cause)
			return best
	minimum = slide_lib.layout_primitives.MIN_SERIALIZABLE_FONT_SIZE_PT
	def fits(value: float) -> bool:
		"""Find physical geometry only for the explicitly marked review artifact."""
		return slide_lib.layout_flow_measurement.mixed_flow_allocation(deck, text_blocks, images,
			rectangle, value, theme, session, review=True) is not None
	size = next((half_point / 2 for half_point in range(
		math.floor(theme.ordinary_body_size_pt * 2), math.ceil(minimum * 2) - 1, -1)
		if fits(half_point / 2)), None)
	if size is None:
		raise slide_lib.capacity_report.PhysicalCapacityError(text_blocks[0].location, layout, slot,
			theme.body_floor_size_pt, cause, minimum)
	allocation = slide_lib.layout_flow_measurement.mixed_flow_allocation(deck, text_blocks, images,
		rectangle, size, theme, session, review=True)
	if allocation is None:
		raise ValueError("mixed-flow selection lost its exact final allocation")
	session.record_capacity(text_blocks[0].location, layout, slot, size,
		theme.body_floor_size_pt, cause)
	return allocation

def _gallery(deck: slide_lib.native_model.Deck, source: slide_lib.native_model.Slide,
		theme: slide_lib.presentation_theme.PresentationTheme, index: int,
		contract: slide_lib.layout_primitives.LayoutContract,
		session: slide_lib.layout_measurement.MeasurementSession) -> slide_lib.layout_model.LayoutSlide:
	"""Build contained gallery pictures inside the single gallery allocation."""
	title = _root_title(source)
	content, title_object = _content_area(source, title, theme, contract, index, session)
	gallery = next(cell for cell in source.cells if cell.name == "gallery")
	images = tuple(block for block in gallery.blocks if isinstance(block,
		slide_lib.native_model.Image))
	objects = [] if title_object is None else [title_object]
	pictures: list[slide_lib.layout_model.LayoutObject] = []
	width = (content.width - 18 * (len(images) - 1)) / len(images)
	for image_index, image in enumerate(images):
		allocation = slide_lib.layout_primitives.LogicalRectangle(content.x + image_index * (width + 18), content.y, width, content.height)
		pictures.append(slide_lib.layout_object_builders.picture_object(
			f"gallery-image-{image_index}", deck, image, allocation,
			"gallery", len(objects) + len(pictures)))
	slot = _occupy_primary_slot("gallery", content, 1 if title else 0, pictures)
	objects.extend(pictures)
	slots = ([ _slot("title", slide_lib.layout_primitives.PlaceholderKind.TITLE,
		slide_lib.layout_primitives.PresentationRole.TITLE, title_object.rectangle, 0, title_object.frame_text,
		slide_lib.layout_primitives.StyleRole.TITLE)] if title_object else []) + [slot]
	return _slide(source, index, contract, slots, objects)

def _multiple_choice(deck: slide_lib.native_model.Deck, source: slide_lib.native_model.Slide,
		theme: slide_lib.presentation_theme.PresentationTheme, index: int,
		contract: slide_lib.layout_primitives.LayoutContract,
		session: slide_lib.layout_measurement.MeasurementSession) -> slide_lib.layout_model.LayoutSlide:
	"""Build one visible adaptive question and its on-click answer popup."""
	question = next(cell for cell in source.cells if cell.name == "question")
	answer = next(cell for cell in source.cells if cell.name == "answer")
	question_rect = slide_lib.layout_primitives.LogicalRectangle(60, 36, 1160,
		slide_lib.layout_measurement.CONTENT_BOTTOM - 36)
	frame = _frame_text()
	column_gap = 42.0
	answer_frame = dataclasses.replace(frame,
		padding=slide_lib.layout_primitives.Insets(18, 10, 18, 10),
		vertical_alignment=slide_lib.layout_primitives.VerticalAlignment.MIDDLE)
	objects, popup_column, left_width, answer_size, answer_height, answer_y = \
		_multiple_choice_question(deck, question, answer, question_rect,
			theme, frame, session)
	right_width = question_rect.width - column_gap - left_width
	popup_width = left_width if popup_column == 0 else right_width
	answer_rect = slide_lib.layout_primitives.LogicalRectangle(
		question_rect.x if popup_column == 0 else question_rect.x + left_width + column_gap,
		answer_y, popup_width, answer_height)
	slots = [_slot("question", slide_lib.layout_primitives.PlaceholderKind.OUTLINE,
		slide_lib.layout_primitives.PresentationRole.OUTLINE, question_rect, 0, frame,
		slide_lib.layout_primitives.StyleRole.OUTLINE), _slot("answer",
		slide_lib.layout_primitives.PlaceholderKind.OBJECT, slide_lib.layout_primitives.PresentationRole.OBJECT,
		answer_rect, 1, answer_frame, slide_lib.layout_primitives.StyleRole.ANSWER)]
	text = slide_lib.layout_object_builders.text_content(
		answer.blocks, answer_size, theme.body_floor_size_pt,
		slide_lib.layout_primitives.StyleRole.ANSWER, ANSWER, popup_width - 36, theme,
		bold=True, session=session)
	accessibility = slide_lib.layout_primitives.ObjectAccessibility("Answer", "Multiple-choice answer popup")
	style = slide_lib.layout_content.ShapeStyle(slide_lib.layout_primitives.StyleRole.PANEL,
		slide_lib.layout_primitives.StyleRole.ANSWER, 2.5,
		slide_lib.layout_primitives.LinePattern.SOLID, 16)
	shape = slide_lib.layout_content.ShapeContent(slide_lib.layout_primitives.ShapeKind.ROUNDED_RECTANGLE,
		style, accessibility, text)
	objects.append(slide_lib.layout_model.LayoutObject("answer", slide_lib.layout_primitives.PresentationRole.OBJECT,
		slide_lib.layout_primitives.StyleRole.ANSWER, answer_rect, slide_lib.layout_primitives.ObjectLayer.CONTENT,
		len(objects), len(objects), shape, answer_frame, "answer", "answer",
		slide_lib.layout_primitives.PlaceholderKind.OBJECT, answer.location,
		slide_lib.layout_object_builders.reveal_targets("answer", answer.blocks, len(objects))))
	return _slide(source, index, contract, slots, objects)

def _multiple_choice_question(deck: slide_lib.native_model.Deck,
		question: slide_lib.native_model.Cell,
		answer: slide_lib.native_model.Cell,
		rectangle: slide_lib.layout_primitives.LogicalRectangle,
		theme: slide_lib.presentation_theme.PresentationTheme,
		frame: slide_lib.layout_primitives.FrameTextProperties,
		session: slide_lib.layout_measurement.MeasurementSession
		) -> tuple[list[slide_lib.layout_model.LayoutObject], int, float, float, float, float]:
	"""Keep all final-state question text outside the adaptive answer popup."""
	answer_items = slide_lib.layout_measurement.items_for(answer.blocks)
	content_gap = 12.0
	parts = slide_lib.multiple_choice_layout.question_parts(question)
	image_height = 0.0
	if parts.image is not None:
		# ASVS 5.3.2: image_size retains the existing repository-containment check.
		width, height = slide_lib.layout_flow_measurement.image_size(deck, parts.image)
		image_height = min(rectangle.width * height / width, rectangle.height * .30)
	column_gap = 42.0
	adaptive_result = slide_lib.multiple_choice_layout.select_adaptive_choice_geometry(parts,
		answer_items, answer, rectangle, image_height, content_gap, column_gap, theme, session)
	if parts.image is not None:
		# Enlarge the figure when the question and answer still meet the body-size floor.
		larger_height = min(rectangle.width * height / width, rectangle.height * .50)
		larger_result = slide_lib.multiple_choice_layout.select_adaptive_choice_geometry(parts,
			answer_items, answer, rectangle, larger_height, content_gap, column_gap, theme, session)
		if larger_result.selection is not None and min(larger_result.selection.question_size_pt,
				larger_result.selection.answer_size_pt) >= theme.body_floor_size_pt:
			image_height, adaptive_result = larger_height, larger_result
	if adaptive_result.selection is None:
		raise slide_lib.multiple_choice_layout.physical_capacity_error(question, answer,
			adaptive_result.answer_has_serializer_fit, theme)
	selected = adaptive_result.selection
	size, left_height, right_height, split, popup_column, left_width, \
		answer_size, answer_height = (selected.question_size_pt, selected.left_height,
			selected.right_height, selected.split, selected.popup_column, selected.left_width,
			selected.answer_size_pt, selected.answer_height)
	slide_lib.multiple_choice_layout.record_final_capacity(question, answer, size, answer_size,
		theme, session)
	right_width = rectangle.width - column_gap - left_width
	prompt = slide_lib.multiple_choice_layout.prompt_metrics(
		parts, size, rectangle.width, theme, session)
	objects: list[slide_lib.layout_model.LayoutObject] = []
	y = rectangle.y
	if parts.image is not None:
		allocation = slide_lib.layout_primitives.LogicalRectangle(
			rectangle.x, y, rectangle.width, image_height)
		objects.append(slide_lib.layout_object_builders.picture_object(
			"question-image", deck, parts.image, allocation,
			"question", len(objects)))
		y += image_height + content_gap
	if parts.context_labels:
		leading_gap = 30.0
		leading_width = (rectangle.width - leading_gap) / 2
		context_gap = 12.0
		context_width = (leading_width - context_gap * (prompt.label_columns - 1)) / \
			prompt.label_columns
		label_y = y
		for start in range(0, len(parts.context_labels), prompt.label_columns):
			row = parts.context_labels[start:start + prompt.label_columns]
			row_heights = prompt.label_item_heights[start:start + len(row)]
			for column, (block, height) in enumerate(zip(row, row_heights)):
				allocation = slide_lib.layout_primitives.LogicalRectangle(
					rectangle.x + column * (context_width + context_gap), label_y,
					context_width, height)
				objects.append(slide_lib.layout_object_builders.text_object(
					f"question-context-{start + column + 1}",
					block, allocation, size, theme.body_floor_size_pt,
					slide_lib.layout_primitives.StyleRole.OUTLINE, frame, "question",
					len(objects), slide_lib.layout_primitives.PlaceholderKind.NONE,
					theme, session=session))
			label_y += max(row_heights) + context_gap
		if parts.context_prose:
			allocation = slide_lib.layout_primitives.LogicalRectangle(
				rectangle.x, label_y,
				leading_width, prompt.prose_height)
			objects.append(slide_lib.layout_object_builders.text_object(
				"question-context-prose", parts.context_prose,
				allocation, size, theme.body_floor_size_pt,
				slide_lib.layout_primitives.StyleRole.OUTLINE, frame, "question",
				len(objects), slide_lib.layout_primitives.PlaceholderKind.NONE,
				theme, session=session))
		if parts.stem:
			allocation = slide_lib.layout_primitives.LogicalRectangle(
				rectangle.x + leading_width + leading_gap, y,
				leading_width, prompt.stem_height)
			objects.append(slide_lib.layout_object_builders.text_object(
				"question-stem", parts.stem, allocation, size,
				theme.body_floor_size_pt,
				slide_lib.layout_primitives.StyleRole.OUTLINE, frame, "question", len(objects),
				slide_lib.layout_primitives.PlaceholderKind.NONE, theme, session=session))
		y += prompt.height
	elif parts.context_prose:
		allocation = slide_lib.layout_primitives.LogicalRectangle(
			rectangle.x, y, rectangle.width, prompt.prose_height)
		objects.append(slide_lib.layout_object_builders.text_object(
			"question-context-prose", parts.context_prose,
			allocation, size,
			theme.body_floor_size_pt,
			slide_lib.layout_primitives.StyleRole.OUTLINE, frame, "question", len(objects),
			slide_lib.layout_primitives.PlaceholderKind.NONE, theme, session=session))
		y += prompt.leading_height
	if not parts.context_labels and prompt.leading_height and prompt.stem_height:
		y += content_gap
	if not parts.context_labels and parts.stem:
		allocation = slide_lib.layout_primitives.LogicalRectangle(
			rectangle.x, y, rectangle.width, prompt.stem_height)
		objects.append(slide_lib.layout_object_builders.text_object(
			"question-stem", parts.stem, allocation, size,
			theme.body_floor_size_pt,
			slide_lib.layout_primitives.StyleRole.OUTLINE, frame, "question", len(objects),
			slide_lib.layout_primitives.PlaceholderKind.NONE, theme, session=session))
		y += prompt.stem_height
	if prompt.height:
		y += content_gap
	if split == len(parts.choices):
		columns = ((parts.choices, left_height, rectangle.x, left_width),)
	else:
		columns = ((parts.choices[:split], left_height, rectangle.x, left_width),
			(parts.choices[split:], right_height, rectangle.x + left_width + column_gap,
				right_width))
	for column, (blocks, height, x, width) in enumerate(columns):
		allocation = slide_lib.layout_primitives.LogicalRectangle(
			x, y, width, height)
		objects.append(slide_lib.layout_object_builders.text_object(
			f"question-choices-{column + 1}", blocks, allocation,
			size, theme.body_floor_size_pt,
			slide_lib.layout_primitives.StyleRole.OUTLINE, frame, "question", len(objects),
			slide_lib.layout_primitives.PlaceholderKind.NONE, theme, session=session))
	text_index = next(index for index, item in enumerate(objects)
		if isinstance(item.content, slide_lib.layout_content.TextContent))
	objects[text_index] = dataclasses.replace(objects[text_index],
		layer=slide_lib.layout_primitives.ObjectLayer.LAYOUT,
		presentation_member_id="question",
		placeholder_kind=slide_lib.layout_primitives.PlaceholderKind.OUTLINE)
	answer_y = rectangle.y + rectangle.height - answer_height
	return objects, popup_column, left_width, answer_size, answer_height, answer_y

def _slot(name: str, kind: slide_lib.layout_primitives.PlaceholderKind,
		role: slide_lib.layout_primitives.PresentationRole, rectangle: slide_lib.layout_primitives.LogicalRectangle,
		order: int, frame: slide_lib.layout_primitives.FrameTextProperties | None,
		style: slide_lib.layout_primitives.StyleRole) -> slide_lib.layout_model.LayoutSlot:
	"""Construct one native-presentation slot and matching topology member."""
	result = slide_lib.layout_model.LayoutSlot(name, kind, role, rectangle, order,
		slide_lib.layout_primitives.PlaceholderProperties(style, frame))
	return result

def _occupy_primary_slot(name: str, rectangle: slide_lib.layout_primitives.LogicalRectangle,
		order: int, objects: list[slide_lib.layout_model.LayoutObject]) -> slide_lib.layout_model.LayoutSlot:
	"""Bind one primary object to the LibreOffice presentation-layout member."""
	index = next((index for index, item in enumerate(objects)
		if item.style_role is not slide_lib.layout_primitives.StyleRole.LOCAL_HEADING), 0)
	item = objects[index]
	text = isinstance(item.content, slide_lib.layout_content.TextContent)
	kind = slide_lib.layout_primitives.PlaceholderKind.OUTLINE if text else slide_lib.layout_primitives.PlaceholderKind.OBJECT
	role = slide_lib.layout_primitives.PresentationRole.OUTLINE if text else (
		slide_lib.layout_primitives.PresentationRole.GRAPHIC if isinstance(item.content,
			slide_lib.layout_content.PictureContent) else slide_lib.layout_primitives.PresentationRole.OBJECT)
	objects[index] = dataclasses.replace(item, role=role, layer=slide_lib.layout_primitives.ObjectLayer.LAYOUT,
		presentation_member_id=name, placeholder_kind=kind)
	result = _slot(name, kind, role, rectangle, order, item.frame_text, item.style_role)
	return result

def _frame_text() -> slide_lib.layout_primitives.FrameTextProperties:
	"""Give every text frame explicit horizontal shrink-only behavior."""
	return slide_lib.layout_primitives.FrameTextProperties(slide_lib.layout_primitives.Insets(0, 0, 0, 0),
		slide_lib.layout_primitives.VerticalAlignment.TOP, slide_lib.layout_primitives.TextWrap.WRAP,
		slide_lib.layout_primitives.OverflowPolicy.SHRINK)

def _root_title(source: slide_lib.native_model.Slide) -> slide_lib.native_model.Heading | None:
	"""Return the canonical H1 title if present."""
	result = next((block for block in source.blocks if isinstance(block, slide_lib.native_model.Heading) and block.level == 1), None)
	return result

def _paragraph_block(blocks: tuple[slide_lib.native_model.Block, ...]) -> tuple[slide_lib.native_model.Block, ...]:
	"""Keep source body/list sequence intact for one text frame."""
	return blocks

def _slide(source: slide_lib.native_model.Slide, index: int,
		contract: slide_lib.layout_primitives.LayoutContract,
		slots: list[slide_lib.layout_model.LayoutSlot],
		objects: list[slide_lib.layout_model.LayoutObject],
		surface: slide_lib.layout_primitives.SlideSurface | None = None
		) -> slide_lib.layout_model.LayoutSlide:
	"""Finalize one slide with occupied topology and independent AutoLayout hints."""
	topology = slide_lib.layout_primitives.PlaceholderTopology(contract.name,
		tuple(slot.topology_member() for slot in slots), _libreoffice_layout(contract, slots))
	identity = slide_lib.layout_model.SlideIdentity(f"slide-{index + 1}", index, source.location)
	notes = tuple(slide_lib.layout_model.SpeakerNote(f"slide-{index + 1}-note-{note_index}", text)
		for note_index, text in enumerate(source.notes))
	surface_value = slide_lib.layout_primitives.SlideSurface() if surface is None else surface
	result = slide_lib.layout_model.LayoutSlide(identity,
		slide_lib.layout_model.LayoutIdentity(contract.name, topology), tuple(slots),
		tuple(_renumber_reveals(objects)), notes, surface_value)
	return result

def _libreoffice_layout(contract: slide_lib.layout_primitives.LayoutContract,
		slots: list[slide_lib.layout_model.LayoutSlot]
		) -> slide_lib.layout_primitives.LibreOfficeLayoutSignature | None:
	"""Resolve importer classifier tokens without changing occupied frame semantics."""
	if contract.libreoffice_autolayout is None:
		return None
	rectangles = {slot.slot_id: slot.rectangle for slot in slots}
	placeholders: list[slide_lib.layout_primitives.LibreOfficeLayoutPlaceholder] = []
	for object_name, member_id in contract.libreoffice_placeholder_members:
		if member_id in rectangles:
			rectangle = rectangles[member_id]
		else:
			rectangle = _unoccupied_classifier_rectangle(contract, member_id)
		placeholders.append(slide_lib.layout_primitives.LibreOfficeLayoutPlaceholder(
			object_name, rectangle))
	result = slide_lib.layout_primitives.LibreOfficeLayoutSignature(
		contract.libreoffice_autolayout, tuple(placeholders))
	return result

def _unoccupied_classifier_rectangle(contract: slide_lib.layout_primitives.LayoutContract,
		member_id: str) -> slide_lib.layout_primitives.LogicalRectangle:
	"""Give an optional absent title/subtitle a stable page-layout-only rectangle."""
	if member_id == "title" and contract.allows_title:
		return slide_lib.layout_primitives.LogicalRectangle(60, 52, 1160, 80)
	if member_id == "subtitle" and contract.allows_subtitle:
		return slide_lib.layout_primitives.LogicalRectangle(110, 445, 1060, 125)
	raise ValueError(f"LibreOffice classifier member has no physical or optional slot: {member_id}")

def _renumber_reveals(objects: list[slide_lib.layout_model.LayoutObject]) -> list[slide_lib.layout_model.LayoutObject]:
	"""Make slide-wide reveal activation order contiguous after source-order construction."""
	result: list[slide_lib.layout_model.LayoutObject] = []
	activation = 0
	for item in objects:
		targets: list[slide_lib.layout_model.RevealTarget] = []
		for target in item.reveal_targets:
			targets.append(slide_lib.layout_model.RevealTarget(target.target_id, target.object_id,
				target.reveal, activation, target.paragraph_indexes))
			activation += 1
		result.append(slide_lib.layout_model.LayoutObject(item.object_id, item.role, item.style_role,
			item.rectangle, item.layer, item.z_index, item.reading_order, item.content, item.frame_text,
			item.slot_id, item.presentation_member_id, item.placeholder_kind, item.source, tuple(targets),
			item.origin))
	return result
