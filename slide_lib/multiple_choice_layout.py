"""Parse and measure adaptive multiple-choice regions before object construction."""

import dataclasses

import slide_lib.layout_size_selection
import slide_lib.capacity_report
import slide_lib.layout_content
import slide_lib.layout_flow_measurement
import slide_lib.layout_measurement
import slide_lib.layout_model
import slide_lib.layout_object_builders
import slide_lib.layout_primitives
import slide_lib.native_model
import slide_lib.presentation_theme


@dataclasses.dataclass(frozen=True)
class QuestionParts:
	"""Validated semantic regions inside one multiple-choice question."""

	image: slide_lib.native_model.Image | None
	context_labels: tuple[slide_lib.native_model.ListBlock, ...]
	context_prose: tuple[slide_lib.native_model.Block, ...]
	stem: tuple[slide_lib.native_model.Block, ...]
	choices: tuple[slide_lib.native_model.ListBlock, ...]


@dataclasses.dataclass(frozen=True)
class PromptMetrics:
	"""Measured geometry for context followed by a full-width question stem."""

	height: float
	leading_height: float
	label_columns: int
	label_item_heights: tuple[float, ...]
	prose_height: float
	stem_height: float


@dataclasses.dataclass(frozen=True)
class AnswerTrial:
	"""Represent one answer popup fit at one explored width without publishing a concern."""

	size_pt: float
	height: float


@dataclasses.dataclass(frozen=True)
class AdaptiveChoiceSelection:
	"""Retain one final question/choice geometry selected from adaptive trials."""

	question_size_pt: float
	left_height: float
	right_height: float
	split: int
	popup_column: int
	left_width: float
	answer_size_pt: float
	answer_height: float


@dataclasses.dataclass(frozen=True)
class AdaptiveChoiceResult:
	"""Keep the final geometry separate from evidence about unrepresentable answer trials."""

	selection: AdaptiveChoiceSelection | None
	answer_has_serializer_fit: bool


def question_parts(question: slide_lib.native_model.Cell) -> QuestionParts:
	"""Separate one validated question into context, stem, and choice regions."""
	# ASVS 2.2.1: the parser validates this closed block vocabulary before layout.
	image = next((block for block in question.blocks
		if isinstance(block, slide_lib.native_model.Image)), None)
	context_labels: list[slide_lib.native_model.ListBlock] = []
	context_prose: list[slide_lib.native_model.Block] = []
	stem: list[slide_lib.native_model.Block] = []
	choices: list[slide_lib.native_model.ListBlock] = []
	nested_choices = any(item.children for block in question.blocks
		if isinstance(block, slide_lib.native_model.ListBlock) for item in block.items)
	found_nested = False
	for block in question.blocks:
		if isinstance(block, slide_lib.native_model.Image):
			continue
		if isinstance(block, slide_lib.native_model.Paragraph):
			(context_prose if nested_choices and not found_nested else stem).append(block)
			continue
		if not isinstance(block, slide_lib.native_model.ListBlock):
			raise ValueError(
				f"{block.location.path}:{block.location.line}: unsupported multiple-choice question block")
		for offset, item in enumerate(block.items):
			item_block = dataclasses.replace(block, start=block.start + offset,
				items=(dataclasses.replace(item, children=()),))
			if item.children:
				stem.append(item_block)
				found_nested = True
				for child in item.children:
					choices.extend(dataclasses.replace(child,
						start=child.start + child_offset, items=(child_item,))
						for child_offset, child_item in enumerate(child.items))
			elif nested_choices and not found_nested:
				context_labels.append(item_block)
			else:
				choices.append(item_block)
	# A single standalone list item is an open question with a revealed answer.
	if len(choices) < 2 and not (len(choices) == 1 and not stem and not nested_choices):
		location = question.blocks[0].location
		raise ValueError(
			f"{location.path}:{location.line}: adaptive multiple-choice layout requires at least two choices")
	context_labels.sort(key=lambda block: block.location.line)
	context_prose.sort(key=lambda block: block.location.line)
	stem.sort(key=lambda block: block.location.line)
	choices.sort(key=lambda block: block.location.line)
	return QuestionParts(image, tuple(context_labels), tuple(context_prose),
		tuple(stem), tuple(choices))


def prompt_metrics(parts: QuestionParts, size: float, width: float,
		theme: slide_lib.presentation_theme.PresentationTheme,
		session: slide_lib.layout_measurement.MeasurementSession) -> PromptMetrics:
	"""Measure paired leading context and its question stem."""
	gap = 12.0
	if parts.context_labels:
		leading_width = (width - 30) / 2
		label_height, columns, label_heights = context_measure(
			parts.context_labels, size, leading_width, theme, session)
		prose_width = leading_width
	else:
		label_height, columns, label_heights = 0.0, 1, ()
		prose_width = width
	prose_height = slide_lib.layout_measurement.text_height(
		slide_lib.layout_measurement.items_for(parts.context_prose), size,
		prose_width, theme, session)
	leading_height = label_height + prose_height + \
		(gap if label_height and prose_height else 0)
	stem_width = prose_width if parts.context_labels else width
	stem_height = slide_lib.layout_measurement.text_height(
		slide_lib.layout_measurement.items_for(parts.stem), size, stem_width, theme, session)
	height = max(leading_height, stem_height) if parts.context_labels else \
		leading_height + stem_height + (gap if leading_height and stem_height else 0)
	return PromptMetrics(height, leading_height, columns,
		label_heights, prose_height, stem_height)


def context_measure(blocks: tuple[slide_lib.native_model.Block, ...],
		size: float, width: float, theme: slide_lib.presentation_theme.PresentationTheme,
		session: slide_lib.layout_measurement.MeasurementSession) -> tuple[float, int, tuple[float, ...]]:
	"""Choose the shallowest editable grid for leading question labels."""
	if not blocks:
		return 0.0, 1, ()
	gap = 12.0
	best: tuple[tuple[float, int], int, tuple[float, ...]] | None = None
	for columns in range(1, min(4, len(blocks)) + 1):
		column_width = (width - gap * (columns - 1)) / columns
		heights = tuple(slide_lib.layout_measurement.text_height(
			slide_lib.layout_measurement.items_for((block,)), size, column_width,
			theme, session) for block in blocks)
		row_heights = tuple(max(heights[start:start + columns])
			for start in range(0, len(heights), columns))
		total = sum(row_heights) + gap * (len(row_heights) - 1)
		rank = total, -columns
		if best is None or rank < best[0]:
			best = rank, columns, heights
	assert best is not None
	return best[0][0], best[1], best[2]


def answer_trial(items: tuple[
		tuple[tuple[slide_lib.native_model.Inline, ...], int, bool], ...],
		width: float, answer: slide_lib.native_model.Cell,
		theme: slide_lib.presentation_theme.PresentationTheme,
		session: slide_lib.layout_measurement.MeasurementSession) -> AnswerTrial | None:
	"""Measure one answer trial without turning a rejected width into a deck failure."""
	inner_width = width - 36
	measurement = slide_lib.layout_measurement.text_frame_measurement(
		slide_lib.layout_primitives.LogicalRectangle(0, 0, inner_width, 210))
	size = slide_lib.layout_size_selection.largest_fitting_size(theme.ordinary_body_size_pt,
		slide_lib.layout_primitives.MIN_SERIALIZABLE_FONT_SIZE_PT,
		lambda value: slide_lib.layout_measurement.text_height(items, value,
			measurement.wrapping_extent, theme, session, bold=True) <= measurement.available_extent)
	if size is None:
		return None
	height = max(90.0, slide_lib.layout_measurement.text_height(
		items, size, inner_width, theme, session, bold=True) + 20)
	return AnswerTrial(size, height)


#============================================
def select_adaptive_choice_geometry(parts: QuestionParts, answer_items: tuple[
		tuple[tuple[slide_lib.native_model.Inline, ...], int, bool], ...],
		answer: slide_lib.native_model.Cell,
		rectangle: slide_lib.layout_primitives.LogicalRectangle, image_height: float,
		content_gap: float, column_gap: float,
		theme: slide_lib.presentation_theme.PresentationTheme,
		session: slide_lib.layout_measurement.MeasurementSession
		) -> AdaptiveChoiceResult:
	"""Find the largest serializer-safe adaptive question and answer geometry."""
	answer_has_serializer_fit = False
	for quarters in range(int(theme.ordinary_body_size_pt * 4),
			int(slide_lib.layout_primitives.MIN_SERIALIZABLE_FONT_SIZE_PT * 4) - 1, -1):
		size = quarters / 4
		prompt = prompt_metrics(parts, size, rectangle.width, theme, session)
		gaps = content_gap * ((parts.image is not None) + bool(prompt.height))
		available = rectangle.height - image_height - prompt.height - gaps
		# Keep ordinary questions in their authored prompt-then-choice reading order
		# whenever one full-width editable list fits beside the separate answer reveal.
		choice_height = slide_lib.layout_measurement.text_height(
			slide_lib.layout_measurement.items_for(parts.choices), size,
			rectangle.width, theme, session)
		answer_measurement = answer_trial(answer_items, rectangle.width, answer, theme, session)
		if answer_measurement is not None:
			answer_has_serializer_fit = True
			if choice_height + answer_measurement.height + content_gap <= available:
				selection = AdaptiveChoiceSelection(size, choice_height, 0.0,
					len(parts.choices), 0, rectangle.width,
					answer_measurement.size_pt, answer_measurement.height)
				return AdaptiveChoiceResult(selection, answer_has_serializer_fit)
		best: tuple[tuple[float, float, float, int, int], float, float, float,
			float, float] | None = None
		for split in range(1, len(parts.choices)):
			for percent in range(30, 71, 5):
				left_width = (rectangle.width - column_gap) * percent / 100
				right_width = rectangle.width - column_gap - left_width
				left_height = slide_lib.layout_measurement.text_height(
					slide_lib.layout_measurement.items_for(parts.choices[:split]), size,
					left_width, theme, session)
				right_height = slide_lib.layout_measurement.text_height(
					slide_lib.layout_measurement.items_for(parts.choices[split:]), size,
					right_width, theme, session)
				popup_column = 0 if left_height <= right_height else 1
				popup_height = left_height if popup_column == 0 else right_height
				popup_width = left_width if popup_column == 0 else right_width
				answer_measurement = answer_trial(answer_items, popup_width, answer, theme, session)
				if answer_measurement is None:
					continue
				answer_has_serializer_fit = True
				answer_size = answer_measurement.size_pt
				answer_height = answer_measurement.height
				if max(left_height, right_height) > available or \
						popup_height + answer_height + content_gap > available:
					continue
				rank = (abs(percent - 50), max(left_height, right_height),
					popup_height, split, popup_column)
				if best is None or rank < best[0]:
					best = (rank, left_height, right_height, left_width,
						answer_size, answer_height)
		if best is None:
			continue
		rank, left_height, right_height, left_width, answer_size, answer_height = best
		selection = AdaptiveChoiceSelection(size, left_height, right_height, rank[3], rank[4],
			left_width, answer_size, answer_height)
		return AdaptiveChoiceResult(selection, answer_has_serializer_fit)
	return AdaptiveChoiceResult(None, answer_has_serializer_fit)


#============================================
def physical_capacity_error(question: slide_lib.native_model.Cell, answer: slide_lib.native_model.Cell,
		answer_has_serializer_fit: bool,
		theme: slide_lib.presentation_theme.PresentationTheme) -> slide_lib.capacity_report.PhysicalCapacityError:
	"""Build the final answer or geometry physical boundary after every trial completes."""
	minimum = slide_lib.layout_primitives.MIN_SERIALIZABLE_FONT_SIZE_PT
	if not answer_has_serializer_fit:
		return slide_lib.capacity_report.PhysicalCapacityError(answer.blocks[0].location,
			"multiple-choice", "answer", theme.body_floor_size_pt,
			slide_lib.capacity_report.CapacityCause.PARAGRAPH_LIST, minimum)
	return slide_lib.capacity_report.PhysicalCapacityError(question.blocks[0].location,
		"multiple-choice", "question", theme.body_floor_size_pt,
		slide_lib.capacity_report.CapacityCause.GEOMETRY_SLOT_CONSTRAINT, minimum)


#============================================
def record_final_capacity(question: slide_lib.native_model.Cell, answer: slide_lib.native_model.Cell,
		question_size: float, answer_size: float,
		theme: slide_lib.presentation_theme.PresentationTheme,
		session: slide_lib.layout_measurement.MeasurementSession) -> None:
	"""Record only the selected question and answer constraints, never trial candidates."""
	if question_size < theme.body_floor_size_pt:
		session.record_capacity(question.blocks[0].location, "multiple-choice", "question",
			question_size, theme.body_floor_size_pt,
			slide_lib.capacity_report.CapacityCause.GEOMETRY_SLOT_CONSTRAINT)
	if answer_size < theme.body_floor_size_pt:
		session.record_capacity(answer.blocks[0].location, "multiple-choice", "answer",
			answer_size, theme.body_floor_size_pt,
			slide_lib.capacity_report.CapacityCause.PARAGRAPH_LIST)


def question_objects(deck: slide_lib.native_model.Deck,
		question: slide_lib.native_model.Cell, answer: slide_lib.native_model.Cell,
		rectangle: slide_lib.layout_primitives.LogicalRectangle,
		theme: slide_lib.presentation_theme.PresentationTheme,
		frame: slide_lib.layout_primitives.FrameTextProperties,
		session: slide_lib.layout_measurement.MeasurementSession
		) -> tuple[list[slide_lib.layout_model.LayoutObject], int, float, float, float, float]:
	"""Build the visible question objects and locate its answer popup."""
	answer_items = slide_lib.layout_measurement.items_for(answer.blocks)
	content_gap = 12.0
	parts = question_parts(question)
	image_height = 0.0
	if parts.image is not None:
		# ASVS 5.3.2: image_size retains the existing repository-containment check.
		width, height = slide_lib.layout_flow_measurement.image_size(deck, parts.image)
		image_height = min(rectangle.width * height / width, rectangle.height * .30)
	column_gap = 42.0
	adaptive_result = select_adaptive_choice_geometry(parts, answer_items, answer, rectangle,
		image_height, content_gap, column_gap, theme, session)
	if parts.image is not None:
		# Enlarge the figure when the question and answer still meet the body-size floor.
		larger_height = min(rectangle.width * height / width, rectangle.height * .50)
		larger_result = select_adaptive_choice_geometry(parts, answer_items, answer, rectangle,
			larger_height, content_gap, column_gap, theme, session)
		if larger_result.selection is not None and min(larger_result.selection.question_size_pt,
				larger_result.selection.answer_size_pt) >= theme.body_floor_size_pt:
			image_height, adaptive_result = larger_height, larger_result
	if adaptive_result.selection is None:
		raise physical_capacity_error(question, answer, adaptive_result.answer_has_serializer_fit, theme)
	selected = adaptive_result.selection
	size, left_height, right_height, split, popup_column, left_width, answer_size, answer_height = (
		selected.question_size_pt, selected.left_height, selected.right_height, selected.split,
		selected.popup_column, selected.left_width, selected.answer_size_pt, selected.answer_height)
	record_final_capacity(question, answer, size, answer_size, theme, session)
	right_width = rectangle.width - column_gap - left_width
	prompt = prompt_metrics(parts, size, rectangle.width, theme, session)
	objects: list[slide_lib.layout_model.LayoutObject] = []
	y = rectangle.y
	if parts.image is not None:
		allocation = slide_lib.layout_primitives.LogicalRectangle(rectangle.x, y, rectangle.width, image_height)
		objects.append(slide_lib.layout_object_builders.picture_object(
			"question-image", deck, parts.image, allocation, "question", len(objects)))
		y += image_height + content_gap
	if parts.context_labels:
		leading_gap = 30.0
		leading_width = (rectangle.width - leading_gap) / 2
		context_gap = 12.0
		context_width = (leading_width - context_gap * (prompt.label_columns - 1)) / prompt.label_columns
		label_y = y
		for start in range(0, len(parts.context_labels), prompt.label_columns):
			row = parts.context_labels[start:start + prompt.label_columns]
			row_heights = prompt.label_item_heights[start:start + len(row)]
			for column, (block, height) in enumerate(zip(row, row_heights)):
				allocation = slide_lib.layout_primitives.LogicalRectangle(
					rectangle.x + column * (context_width + context_gap), label_y, context_width, height)
				objects.append(slide_lib.layout_object_builders.text_object(
					f"question-context-{start + column + 1}", block, allocation, size,
					theme.body_floor_size_pt, slide_lib.layout_primitives.StyleRole.OUTLINE,
					frame, "question", len(objects), slide_lib.layout_primitives.PlaceholderKind.NONE,
					theme, session=session))
			label_y += max(row_heights) + context_gap
		if parts.context_prose:
			allocation = slide_lib.layout_primitives.LogicalRectangle(
				rectangle.x, label_y, leading_width, prompt.prose_height)
			objects.append(slide_lib.layout_object_builders.text_object(
				"question-context-prose", parts.context_prose, allocation, size,
				theme.body_floor_size_pt, slide_lib.layout_primitives.StyleRole.OUTLINE,
				frame, "question", len(objects), slide_lib.layout_primitives.PlaceholderKind.NONE,
				theme, session=session))
		if parts.stem:
			allocation = slide_lib.layout_primitives.LogicalRectangle(
				rectangle.x + leading_width + leading_gap, y, leading_width, prompt.stem_height)
			objects.append(slide_lib.layout_object_builders.text_object(
				"question-stem", parts.stem, allocation, size, theme.body_floor_size_pt,
				slide_lib.layout_primitives.StyleRole.OUTLINE, frame, "question", len(objects),
				slide_lib.layout_primitives.PlaceholderKind.NONE, theme, session=session))
		y += prompt.height
	elif parts.context_prose:
		allocation = slide_lib.layout_primitives.LogicalRectangle(
			rectangle.x, y, rectangle.width, prompt.prose_height)
		objects.append(slide_lib.layout_object_builders.text_object(
			"question-context-prose", parts.context_prose, allocation, size,
			theme.body_floor_size_pt, slide_lib.layout_primitives.StyleRole.OUTLINE,
			frame, "question", len(objects), slide_lib.layout_primitives.PlaceholderKind.NONE,
			theme, session=session))
		y += prompt.leading_height
	if not parts.context_labels and prompt.leading_height and prompt.stem_height:
		y += content_gap
	if not parts.context_labels and parts.stem:
		allocation = slide_lib.layout_primitives.LogicalRectangle(
			rectangle.x, y, rectangle.width, prompt.stem_height)
		objects.append(slide_lib.layout_object_builders.text_object(
			"question-stem", parts.stem, allocation, size, theme.body_floor_size_pt,
			slide_lib.layout_primitives.StyleRole.OUTLINE, frame, "question", len(objects),
			slide_lib.layout_primitives.PlaceholderKind.NONE, theme, session=session))
		y += prompt.stem_height
	if prompt.height:
		y += content_gap
	columns = ((parts.choices, left_height, rectangle.x, left_width),) if split == len(parts.choices) else (
		(parts.choices[:split], left_height, rectangle.x, left_width),
		(parts.choices[split:], right_height, rectangle.x + left_width + column_gap, right_width))
	for column, (blocks, height, x, width) in enumerate(columns):
		allocation = slide_lib.layout_primitives.LogicalRectangle(x, y, width, height)
		objects.append(slide_lib.layout_object_builders.text_object(
			f"question-choices-{column + 1}", blocks, allocation, size, theme.body_floor_size_pt,
			slide_lib.layout_primitives.StyleRole.OUTLINE, frame, "question", len(objects),
			slide_lib.layout_primitives.PlaceholderKind.NONE, theme, session=session))
	text_index = next(index for index, item in enumerate(objects)
		if isinstance(item.content, slide_lib.layout_content.TextContent))
	objects[text_index] = dataclasses.replace(objects[text_index],
		layer=slide_lib.layout_primitives.ObjectLayer.LAYOUT, presentation_member_id="question",
		placeholder_kind=slide_lib.layout_primitives.PlaceholderKind.OUTLINE)
	answer_y = rectangle.y + rectangle.height - answer_height
	return objects, popup_column, left_width, answer_size, answer_height, answer_y
