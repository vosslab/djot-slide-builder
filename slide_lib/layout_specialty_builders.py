"""Build cover decorations, transitions, closers, and image-focus slides."""

import dataclasses

import slide_lib.layout_size_selection
import slide_lib.capacity_report
import slide_lib.citation_layout
import slide_lib.layout_content
import slide_lib.layout_measurement
import slide_lib.layout_model
import slide_lib.layout_object_builders
import slide_lib.layout_primitives
import slide_lib.native_model
import slide_lib.presentation_theme


FOREGROUND = "172033"
WHITE = "FFFFFF"
SECTION_TITLE_SIZE_PT = 48.0
SECTION_SUBTITLE_SIZE_PT = 30.0
END_TITLE_SIZE_PT = 156.0
END_TITLE_FLOOR_SIZE_PT = 110.0
END_LINE_SPACING_EM = 1.06
CAPTION_SIZE_PT = 22.0
CAPTION_EXPANSION_SIZE_PT = 18.0
CAPTION_FLOOR_SIZE_PT = 15.0


@dataclasses.dataclass(frozen=True)
class SpecialtySlideComponents:
	"""Carry complete physical components to the common slide finalizer."""

	slots: tuple[slide_lib.layout_model.LayoutSlot, ...]
	objects: tuple[slide_lib.layout_model.LayoutObject, ...]
	surface: slide_lib.layout_primitives.SlideSurface = slide_lib.layout_primitives.SlideSurface()


def add_render_timestamp(page: slide_lib.layout_model.LayoutSlide, rendered_on: str,
		theme: slide_lib.presentation_theme.PresentationTheme,
		session: slide_lib.layout_measurement.MeasurementSession) -> slide_lib.layout_model.LayoutSlide:
	"""Add quiet native metadata without consuming an authored layout slot."""
	palette = slide_lib.presentation_theme.course_color_theme(theme.color_theme_name)
	role = page.surface.background_role
	background = {
		slide_lib.layout_primitives.StyleRole.SECTION: palette.dark_color,
		slide_lib.layout_primitives.StyleRole.SUBSECTION: palette.medium_color,
		slide_lib.layout_primitives.StyleRole.SUBSUBSECTION: palette.light_color,
		slide_lib.layout_primitives.StyleRole.ULTRA_LIGHT: palette.ultra_light_color,
	}.get(role, WHITE)
	foreground = palette.ultra_light_color if role in (
		slide_lib.layout_primitives.StyleRole.SECTION,
		slide_lib.layout_primitives.StyleRole.SUBSECTION) else FOREGROUND
	# Blend against the known surface so native text needs no new opacity mechanism.
	channels = [round(int(foreground[index:index+2],16)*.75
		+ int(background[index:index+2],16)*.25) for index in (0,2,4)]
	color = ''.join(f'{channel:02X}' for channel in channels)
	y = 680 if any(item.object_id == "citation" for item in page.objects) else 766
	rectangle = slide_lib.layout_primitives.LogicalRectangle(60, y, 1160, 30)
	paragraph = slide_lib.native_model.Paragraph(page.identity.source,
		(slide_lib.native_model.Text(rendered_on),))
	content = slide_lib.layout_object_builders.text_content((paragraph,),
		12.0, 12.0,
		slide_lib.layout_primitives.StyleRole.MUTED, color, rectangle.width, theme, session=session)
	content = dataclasses.replace(content, paragraphs=tuple(dataclasses.replace(paragraph,
		typography=dataclasses.replace(paragraph.typography,
			font_family=slide_lib.presentation_theme.NARROW_FONT_FAMILY),
		inlines=tuple(dataclasses.replace(run, style=dataclasses.replace(run.style,
			font_family=slide_lib.presentation_theme.NARROW_FONT_FAMILY))
			if isinstance(run, slide_lib.layout_content.TextRun) else run
			for run in paragraph.inlines),
		properties=dataclasses.replace(paragraph.properties,
			horizontal_alignment=slide_lib.layout_primitives.HorizontalAlignment.CENTER))
		for paragraph in content.paragraphs))
	item = slide_lib.layout_model.LayoutObject("render-timestamp",
		slide_lib.layout_primitives.PresentationRole.CONTENT,
		slide_lib.layout_primitives.StyleRole.MUTED, rectangle,
		slide_lib.layout_primitives.ObjectLayer.FOREGROUND,
		max((item.z_index for item in page.objects),default=-1)+1,
		max((item.reading_order for item in page.objects),default=-1)+1,
		content, _frame_text())
	return dataclasses.replace(page, objects=(*page.objects, item))


def title_slide_decorations(theme: slide_lib.presentation_theme.PresentationTheme
		) -> tuple[slide_lib.layout_model.LayoutObject, ...]:
	"""Frame title-slide metadata with restrained theme-derived native shapes."""
	outline = _master_rectangle(theme.outline_frame, theme)
	card = slide_lib.layout_primitives.LogicalRectangle(
		outline.x + 64, outline.y + 64, outline.width - 128, outline.height - 128)
	title = _master_rectangle(theme.title_frame, theme)
	accent = slide_lib.layout_primitives.LogicalRectangle(
		title.x + (title.width - 140) / 2, title.y + title.height + 24, 140, 7)
	border = _decorative_shape("title-metadata-frame", card,
		slide_lib.layout_primitives.ShapeKind.ROUNDED_RECTANGLE,
		slide_lib.layout_primitives.StyleRole.ULTRA_LIGHT,
		slide_lib.layout_primitives.StyleRole.TRANSITION,
		slide_lib.layout_primitives.LinePattern.SOLID, 2.5, 22, 0, 2)
	border = dataclasses.replace(border, content=dataclasses.replace(border.content,
		style=dataclasses.replace(border.content.style, line_color="C8CDD2")))
	return (
		border,
		_decorative_shape("title-accent", accent,
			slide_lib.layout_primitives.ShapeKind.ROUNDED_RECTANGLE,
			slide_lib.layout_primitives.StyleRole.ACCENT,
			slide_lib.layout_primitives.StyleRole.ACCENT,
			slide_lib.layout_primitives.LinePattern.NONE, 1, 4, 1, 3),
	)


def reference_decorations(source: slide_lib.native_model.Slide,
		theme: slide_lib.presentation_theme.PresentationTheme, order: int,
		session: slide_lib.layout_measurement.MeasurementSession
		) -> tuple[slide_lib.layout_model.LayoutObject, ...]:
	"""Mark later-study slides without consuming the standard body allocation."""
	border_top = 20
	# Place the bottom stroke in the gap between the reference label and citation.
	border_bottom = slide_lib.citation_layout.CITATION_RECTANGLE.y - 2 if source.citation else 780
	border = _decorative_shape("reference-border",
		slide_lib.layout_primitives.LogicalRectangle(20, border_top, 1240, border_bottom - border_top),
		slide_lib.layout_primitives.ShapeKind.RECTANGLE, None,
		slide_lib.layout_primitives.StyleRole.DECORATION,
		slide_lib.layout_primitives.LinePattern.SOLID, 2.0, 0, 0, order + 1)
	border = dataclasses.replace(border, content=dataclasses.replace(border.content,
		style=dataclasses.replace(border.content.style, line_color="C8CDD2")))
	paragraph = slide_lib.native_model.Paragraph(source.location,
		(slide_lib.native_model.Text("For reference - not covered in class."),))
	label = slide_lib.layout_object_builders.text_object("reference-label", paragraph,
		slide_lib.layout_primitives.LogicalRectangle(60, 710 if source.citation else 728, 1160, 40),
		16.0 if source.citation else 22.0, 16.0 if source.citation else 22.0,
		slide_lib.layout_primitives.StyleRole.BODY, _frame_text(), None,
		order, slide_lib.layout_primitives.PlaceholderKind.NONE, theme, session=session)
	return border, label


def teaching_decorations(theme: slide_lib.presentation_theme.PresentationTheme,
		order: int) -> tuple[slide_lib.layout_model.LayoutObject, ...]:
	"""Draw symmetric angular bands with a fixed outer inset and an inward thickness."""
	outer = 20
	thickness = 16
	inner = outer + thickness
	right = 1280 - outer
	main = ((outer, outer), (1096, outer), (1096 - thickness, inner),
		(inner, inner), (inner, 616 - thickness), (outer, 616))
	corner = ((1124, outer), (right, outer), (right, 156),
		(right - thickness, 156 - thickness), (right - thickness, inner), (1124 - thickness, inner))
	objects = []
	for name, vertices, role in (
			("band", main, slide_lib.layout_primitives.StyleRole.ACCENT),
			("corner", corner, slide_lib.layout_primitives.StyleRole.ACCENT_TINT)):
		for opposite in (False, True):
			points = tuple(slide_lib.layout_primitives.LogicalPoint(
				1280 - x if opposite else x, 800 - y if opposite else y) for x, y in vertices)
			left = min(point.x for point in points)
			top = min(point.y for point in points)
			width = max(point.x for point in points) - left
			height = max(point.y for point in points) - top
			points = tuple(slide_lib.layout_primitives.LogicalPoint(point.x - left, point.y - top)
				for point in points)
			style = slide_lib.layout_content.ShapeStyle(role, role, 1.0,
				slide_lib.layout_primitives.LinePattern.NONE)
			content = slide_lib.layout_content.ShapeContent(
				slide_lib.layout_primitives.ShapeKind.POLYGON, style,
				slide_lib.layout_primitives.ObjectAccessibility(decorative=True), points=points)
			item = slide_lib.layout_model.LayoutObject(
				f"teaching-{name}-{int(opposite)}",
				slide_lib.layout_primitives.PresentationRole.GRAPHIC,
				slide_lib.layout_primitives.StyleRole.DECORATION,
				slide_lib.layout_primitives.LogicalRectangle(left, top, width, height),
				slide_lib.layout_primitives.ObjectLayer.DECORATION,
				len(objects), order + len(objects), content,
				origin=slide_lib.layout_primitives.LayoutObjectOrigin.THEME)
			objects.append(item)
	return tuple(objects)


def replaceme_watermark(source: slide_lib.native_model.Slide,
		theme: slide_lib.presentation_theme.PresentationTheme, order: int, z_index: int,
		session: slide_lib.layout_measurement.MeasurementSession
		) -> slide_lib.layout_model.LayoutObject:
	"""Keep a slide's review status unmistakable above any editable content or surface."""
	rectangle = slide_lib.layout_primitives.LogicalRectangle(60, 285, 1160, 230)
	paragraph = slide_lib.native_model.Paragraph(source.location,
		(slide_lib.native_model.Text("REPLACE ME"),))
	red = slide_lib.presentation_theme.resolve_text_color("red", theme.accent_color)
	content = slide_lib.layout_object_builders.text_content((paragraph,), 100.0, 100.0,
		slide_lib.layout_primitives.StyleRole.BODY, red, rectangle.width, theme,
		bold=True, session=session)
	content = dataclasses.replace(content, paragraphs=tuple(dataclasses.replace(item,
		properties=dataclasses.replace(item.properties,
			horizontal_alignment=slide_lib.layout_primitives.HorizontalAlignment.CENTER))
		for item in content.paragraphs))
	# A white backing keeps the red warning visible on dark and red section slides.
	shape = slide_lib.layout_content.ShapeContent(
		slide_lib.layout_primitives.ShapeKind.RECTANGLE,
		slide_lib.layout_content.ShapeStyle(slide_lib.layout_primitives.StyleRole.DECORATION,
			slide_lib.layout_primitives.StyleRole.DECORATION, 3.0,
			slide_lib.layout_primitives.LinePattern.SOLID, line_color=red),
		slide_lib.layout_primitives.ObjectAccessibility("REPLACE ME",
			"This slide requires human review and replacement."), content)
	frame = dataclasses.replace(_frame_text(),
		vertical_alignment=slide_lib.layout_primitives.VerticalAlignment.MIDDLE)
	watermark = slide_lib.layout_model.LayoutObject("replaceme-watermark",
		slide_lib.layout_primitives.PresentationRole.CONTENT,
		slide_lib.layout_primitives.StyleRole.BODY, rectangle,
		slide_lib.layout_primitives.ObjectLayer.FOREGROUND, z_index, order, shape, frame,
		source=source.location)
	return watermark


def section_components(headings: tuple[slide_lib.native_model.Heading, ...],
		theme: slide_lib.presentation_theme.PresentationTheme,
		contract: slide_lib.layout_primitives.LayoutContract,
		session: slide_lib.layout_measurement.MeasurementSession) -> SpecialtySlideComponents:
	"""Build the divider hierarchy and occasional question-to-ponder cards."""
	is_subsection = contract.name == "subsection"
	is_subsubsection = contract.name == "subsubsection"
	is_question = contract.name == "question-ask"
	foreground = slide_lib.presentation_theme.resolve_text_color("black", theme.accent_color) \
		if is_subsection else WHITE
	if is_question:
		foreground = "7B1E2B"
	rectangle = slide_lib.layout_primitives.LogicalRectangle(150, 235, 980, 330)
	if is_subsubsection:
		rectangle = slide_lib.layout_primitives.LogicalRectangle(190, 205, 900, 390)
	elif is_question:
		rectangle = slide_lib.layout_primitives.LogicalRectangle(240, 200, 800, 400)
	frame = dataclasses.replace(_frame_text(),
		vertical_alignment=slide_lib.layout_primitives.VerticalAlignment.MIDDLE)
	transition_theme = dataclasses.replace(theme,
		standard_title_size_pt=36.0 if is_subsubsection else
			42.0 if is_subsection else SECTION_TITLE_SIZE_PT,
		ordinary_body_size_pt=SECTION_SUBTITLE_SIZE_PT)
	sizes = slide_lib.layout_size_selection.select_centered_heading_sizes(
		headings[0], headings[1:], rectangle, transition_theme, contract.name, session)
	subtitle_size = sizes.subtitle_size_pt if sizes.subtitle_size_pt is not None \
		else theme.ordinary_body_size_pt
	title = slide_lib.layout_object_builders.text_content(
		(headings[0],), sizes.title_size_pt, theme.title_floor_size_pt,
		slide_lib.layout_primitives.StyleRole.TITLE, foreground,
		rectangle.width, theme, bold=True, session=session)
	subtitle = slide_lib.layout_object_builders.text_content(
		headings[1:], subtitle_size, theme.body_floor_size_pt,
		slide_lib.layout_primitives.StyleRole.SUBTITLE, foreground,
		rectangle.width, theme, session=session)
	paragraphs = tuple(dataclasses.replace(paragraph, properties=dataclasses.replace(
		paragraph.properties,
		horizontal_alignment=slide_lib.layout_primitives.HorizontalAlignment.CENTER))
		for paragraph in title.paragraphs + subtitle.paragraphs)
	content = slide_lib.layout_content.TextContent(paragraphs)
	slot = _slot("title", slide_lib.layout_primitives.PlaceholderKind.OUTLINE,
		slide_lib.layout_primitives.PresentationRole.OUTLINE, rectangle, 0, frame,
		slide_lib.layout_primitives.StyleRole.BODY)
	item = slide_lib.layout_model.LayoutObject(contract.name,
		slide_lib.layout_primitives.PresentationRole.OUTLINE,
		slide_lib.layout_primitives.StyleRole.BODY, rectangle,
		slide_lib.layout_primitives.ObjectLayer.LAYOUT, 1, 0, content, frame,
		"title", "title", slide_lib.layout_primitives.PlaceholderKind.OUTLINE,
		headings[0].location,
		slide_lib.layout_object_builders.reveal_targets(contract.name, headings, 0))
	background_role = (slide_lib.layout_primitives.StyleRole.SUBSECTION
		if contract.name == "subsection" else slide_lib.layout_primitives.StyleRole.SECTION)
	if is_subsubsection:
		background_role = slide_lib.layout_primitives.StyleRole.SUBSUBSECTION
	border = _decorative_shape(f"{contract.name}-frame",
		slide_lib.layout_primitives.LogicalRectangle(105, 190, 1070, 420),
		slide_lib.layout_primitives.ShapeKind.ROUNDED_RECTANGLE,
		None,
		slide_lib.layout_primitives.StyleRole.DECORATION,
		slide_lib.layout_primitives.LinePattern.SOLID, 2.5, 24, 0, 1)
	decorations = (border,)
	if is_subsection:
		decorations = (_decorative_shape("subsection-center-band",
			slide_lib.layout_primitives.LogicalRectangle(0, 190, 1280, 420),
			slide_lib.layout_primitives.ShapeKind.RECTANGLE,
			slide_lib.layout_primitives.StyleRole.ULTRA_LIGHT,
			slide_lib.layout_primitives.StyleRole.ULTRA_LIGHT,
			slide_lib.layout_primitives.LinePattern.NONE, 1, 0, 0, 1),)
	elif is_subsubsection:
		decorations = (_decorative_shape("subsubsection-center-panel",
			slide_lib.layout_primitives.LogicalRectangle(146, 146, 988, 508),
			slide_lib.layout_primitives.ShapeKind.RECTANGLE,
			slide_lib.layout_primitives.StyleRole.SECTION,
			slide_lib.layout_primitives.StyleRole.SECTION,
			slide_lib.layout_primitives.LinePattern.NONE, 1, 0, 0, 1),)
	elif is_question:
		panel = slide_lib.layout_content.ShapeContent(slide_lib.layout_primitives.ShapeKind.POLYGON,
			slide_lib.layout_content.ShapeStyle(slide_lib.layout_primitives.StyleRole.ULTRA_LIGHT,
				slide_lib.layout_primitives.StyleRole.ULTRA_LIGHT, 1,
				slide_lib.layout_primitives.LinePattern.NONE),
			slide_lib.layout_primitives.ObjectAccessibility(decorative=True),
			points=tuple(slide_lib.layout_primitives.LogicalPoint(x, y)
				for x, y in ((320, 0), (960, 0), (1280, 400), (960, 800), (320, 800), (0, 400))))
		decorations = (slide_lib.layout_model.LayoutObject("question-ask-center-hexagon",
			slide_lib.layout_primitives.PresentationRole.GRAPHIC,
			slide_lib.layout_primitives.StyleRole.DECORATION,
			slide_lib.layout_primitives.LogicalRectangle(0, 0, 1280, 800),
			slide_lib.layout_primitives.ObjectLayer.DECORATION, 0, 1, panel,
			origin=slide_lib.layout_primitives.LayoutObjectOrigin.THEME),)
	surface = slide_lib.layout_primitives.SlideSurface(
		background_role, False)
	return SpecialtySlideComponents((slot,), (*decorations, item), surface)


def theend_components(deck: slide_lib.native_model.Deck,
		source: slide_lib.native_model.Slide,
		theme: slide_lib.presentation_theme.PresentationTheme,
		contract: slide_lib.layout_primitives.LayoutContract,
		session: slide_lib.layout_measurement.MeasurementSession) -> SpecialtySlideComponents:
	"""Build the explicitly selected native THE END closer."""
	title = next(block for block in source.blocks
		if isinstance(block, slide_lib.native_model.Heading))
	image = next((block for block in source.blocks
		if isinstance(block, slide_lib.native_model.Image)), None)
	return _end_components(deck, title, image, theme, contract, session)


def big_image_components(deck: slide_lib.native_model.Deck,
		source: slide_lib.native_model.Slide,
		theme: slide_lib.presentation_theme.PresentationTheme,
		contract: slide_lib.layout_primitives.LayoutContract,
		session: slide_lib.layout_measurement.MeasurementSession) -> SpecialtySlideComponents:
	"""Give one component image the page and retain a wrapping native bottom caption."""
	image_cell = next(cell for cell in source.cells if cell.name == "image")
	caption_cell = next(cell for cell in source.cells if cell.name == "caption")
	image = image_cell.blocks[0]
	if not isinstance(image, slide_lib.native_model.Image):
		raise ValueError("validated big-image source must begin with its component image")
	overlays = tuple(block for block in image_cell.blocks[1:] if isinstance(block,
		(slide_lib.native_model.ImageArrow, slide_lib.native_model.ImageOutline)))
	image_rectangle = slide_lib.layout_primitives.LogicalRectangle(60, 26, 1160, 590)
	caption_rectangle = slide_lib.layout_primitives.LogicalRectangle(60, 634, 1160, 118)
	caption_frame = dataclasses.replace(_frame_text(),
		padding=slide_lib.layout_primitives.Insets(18, 10, 18, 10),
		vertical_alignment=slide_lib.layout_primitives.VerticalAlignment.MIDDLE)
	inner = slide_lib.layout_primitives.LogicalRectangle(
		0, 0, caption_rectangle.width - 36, caption_rectangle.height - 20)
	items = slide_lib.layout_measurement.items_for(caption_cell.blocks)
	required_height = slide_lib.layout_measurement.text_height(
		items, CAPTION_EXPANSION_SIZE_PT, inner.width, theme, session) + 20 + \
		slide_lib.layout_measurement.point_height(slide_lib.layout_measurement.TEXT_FRAME_CLEARANCE_PT, theme)
	# Use the lower margin only when no citation needs it; keep the image untouched.
	bottom = caption_rectangle.y + caption_rectangle.height if source.citation else \
		slide_lib.layout_primitives.LOGICAL_SLIDE_HEIGHT - 4
	caption_rectangle = dataclasses.replace(caption_rectangle,
		height=min(max(caption_rectangle.height, required_height), bottom - caption_rectangle.y))
	inner = dataclasses.replace(inner, height=caption_rectangle.height - 20)
	size = slide_lib.layout_size_selection.select_size(
		items,
		slide_lib.layout_measurement.text_frame_measurement(inner),
		CAPTION_SIZE_PT, CAPTION_FLOOR_SIZE_PT, theme, caption_cell.location,
		contract.name, "caption", session)
	caption_text = slide_lib.layout_object_builders.text_content(
		caption_cell.blocks, size, CAPTION_FLOOR_SIZE_PT,
		slide_lib.layout_primitives.StyleRole.BODY, FOREGROUND,
		inner.width, theme, session=session)
	caption_text = dataclasses.replace(caption_text, paragraphs=tuple(
		dataclasses.replace(paragraph, properties=dataclasses.replace(
			paragraph.properties,
			horizontal_alignment=slide_lib.layout_primitives.HorizontalAlignment.CENTER))
		for paragraph in caption_text.paragraphs))
	caption_shape = slide_lib.layout_content.ShapeContent(
		slide_lib.layout_primitives.ShapeKind.ROUNDED_RECTANGLE,
		slide_lib.layout_content.ShapeStyle(
			slide_lib.layout_primitives.StyleRole.PANEL,
			slide_lib.layout_primitives.StyleRole.PANEL,
			1, slide_lib.layout_primitives.LinePattern.NONE, 16),
		slide_lib.layout_primitives.ObjectAccessibility(
			decorative=True))
	image_object = slide_lib.layout_object_builders.picture_object(
		"big-image", deck, image, image_rectangle, "image", 0)
	if not isinstance(image_object.content, slide_lib.layout_content.PictureContent):
		raise ValueError("big-image picture builder must return native picture content")
	overlay_objects = tuple(slide_lib.layout_object_builders.image_overlay_object(
		f"big-image-overlay-{index + 1}", overlay,
		image_object.content.placement.displayed_rectangle, "image", index + 1, theme)
		for index, overlay in enumerate(overlays))
	caption_order = len(overlay_objects) + 1
	# Native text frames wrap in LibreOffice; the separate master panel cannot block selection.
	caption_background = slide_lib.layout_model.LayoutObject("caption-background",
		slide_lib.layout_primitives.PresentationRole.GRAPHIC,
		slide_lib.layout_primitives.StyleRole.PANEL, caption_rectangle,
		slide_lib.layout_primitives.ObjectLayer.DECORATION, caption_order, caption_order,
		caption_shape, origin=slide_lib.layout_primitives.LayoutObjectOrigin.THEME)
	caption_object = slide_lib.layout_model.LayoutObject("caption",
		slide_lib.layout_primitives.PresentationRole.CONTENT,
		slide_lib.layout_primitives.StyleRole.BODY, caption_rectangle,
		slide_lib.layout_primitives.ObjectLayer.CONTENT, caption_order + 1, caption_order + 1,
		caption_text, caption_frame, "caption", source=caption_cell.location)
	image_slot = _slot("image", slide_lib.layout_primitives.PlaceholderKind.NONE,
		slide_lib.layout_primitives.PresentationRole.COMPONENT,
		image_rectangle, 0, None, slide_lib.layout_primitives.StyleRole.BODY)
	caption_slot = _slot("caption", slide_lib.layout_primitives.PlaceholderKind.NONE,
		slide_lib.layout_primitives.PresentationRole.CONTENT,
		caption_rectangle, 1, caption_frame, slide_lib.layout_primitives.StyleRole.BODY)
	return SpecialtySlideComponents(
		(image_slot, caption_slot), (image_object, *overlay_objects, caption_background, caption_object))


def _end_components(deck: slide_lib.native_model.Deck,
		title: slide_lib.native_model.Heading,
		image: slide_lib.native_model.Image | None,
		theme: slide_lib.presentation_theme.PresentationTheme,
		contract: slide_lib.layout_primitives.LayoutContract,
		session: slide_lib.layout_measurement.MeasurementSession) -> SpecialtySlideComponents:
	"""Build the two-line THE END closer with editable type and a vector star inside the D."""
	rectangle = slide_lib.layout_primitives.LogicalRectangle(140, 145, 520, 520) if image else \
		slide_lib.layout_primitives.LogicalRectangle(190, 130, 900, 600)
	frame = dataclasses.replace(_frame_text(),
		vertical_alignment=slide_lib.layout_primitives.VerticalAlignment.MIDDLE)
	def fits(candidate: float) -> bool:
		"""Keep both display lines inside their exact native frame."""
		width = max(session.advance(slide_lib.presentation_theme.ORDINARY_FONT_FAMILY,
			True, False, candidate, value) for value in ("THE", "END"))
		line_spacing_pt = candidate * END_LINE_SPACING_EM
		height = 2 * slide_lib.layout_measurement.point_height(line_spacing_pt, theme)
		return width <= rectangle.width and slide_lib.layout_measurement.text_frame_fits(
			height, slide_lib.layout_measurement.text_frame_measurement(rectangle), theme)
	size = slide_lib.layout_size_selection.largest_fitting_size(
		END_TITLE_SIZE_PT, END_TITLE_FLOOR_SIZE_PT, fits)
	if size is None:
		raise slide_lib.capacity_report.PhysicalCapacityError(title.location, contract.name,
			"title", END_TITLE_FLOOR_SIZE_PT,
			slide_lib.capacity_report.CapacityCause.TITLE, END_TITLE_FLOOR_SIZE_PT)
	the_heading = dataclasses.replace(title, inlines=(slide_lib.native_model.Text("THE"),))
	end_heading = dataclasses.replace(title, inlines=(slide_lib.native_model.Text("END"),))
	content = slide_lib.layout_object_builders.text_content(
		(the_heading, end_heading), size, END_TITLE_FLOOR_SIZE_PT,
		slide_lib.layout_primitives.StyleRole.TITLE,
		slide_lib.presentation_theme.course_color_theme(theme.color_theme_name).ultra_light_color,
		rectangle.width, theme, bold=True, session=session)
	line_spacing_pt = size * END_LINE_SPACING_EM
	content = dataclasses.replace(content, paragraphs=tuple(dataclasses.replace(paragraph,
		properties=dataclasses.replace(paragraph.properties,
			horizontal_alignment=slide_lib.layout_primitives.HorizontalAlignment.CENTER,
			space_after_pt=0, line_spacing_pt=line_spacing_pt))
		for paragraph in content.paragraphs))
	slot = _slot("title", slide_lib.layout_primitives.PlaceholderKind.OUTLINE,
		slide_lib.layout_primitives.PresentationRole.OUTLINE, rectangle, 0, frame,
		slide_lib.layout_primitives.StyleRole.TITLE)
	text = slide_lib.layout_model.LayoutObject("end-title",
		slide_lib.layout_primitives.PresentationRole.OUTLINE,
		slide_lib.layout_primitives.StyleRole.TITLE, rectangle,
		slide_lib.layout_primitives.ObjectLayer.LAYOUT, 2, 0, content, frame,
		"title", "title", slide_lib.layout_primitives.PlaceholderKind.OUTLINE,
		title.location)
	outer = _decorative_shape("end-outer-frame",
		slide_lib.layout_primitives.LogicalRectangle(110, 40, 1060, 720),
		slide_lib.layout_primitives.ShapeKind.ROUNDED_RECTANGLE,
		None,
		slide_lib.layout_primitives.StyleRole.DECORATION,
		slide_lib.layout_primitives.LinePattern.SOLID, 3, 54, 0, 1)
	inner = _decorative_shape("end-inner-frame",
		slide_lib.layout_primitives.LogicalRectangle(155, 75, 970, 650),
		slide_lib.layout_primitives.ShapeKind.ROUNDED_RECTANGLE,
		None,
		slide_lib.layout_primitives.StyleRole.DECORATION,
		slide_lib.layout_primitives.LinePattern.SOLID, 2.5, 44, 1, 2)
	total_width = session.advance(slide_lib.presentation_theme.ORDINARY_FONT_FAMILY,
		True, False, size, "END")
	prefix_width = session.advance(slide_lib.presentation_theme.ORDINARY_FONT_FAMILY,
		True, False, size, "EN")
	d_width = session.advance(slide_lib.presentation_theme.ORDINARY_FONT_FAMILY,
		True, False, size, "D")
	text_left = rectangle.x + (rectangle.width - total_width) / 2
	line_height = slide_lib.layout_measurement.point_height(line_spacing_pt, theme)
	star_size = 34.0
	star_center_x = text_left + prefix_width + d_width / 2
	star = _decorative_shape("end-star",
		slide_lib.layout_primitives.LogicalRectangle(
			star_center_x - star_size / 2,
			rectangle.y + rectangle.height / 2 + line_height / 2 - 28 - star_size / 2,
			star_size, star_size),
		slide_lib.layout_primitives.ShapeKind.STAR,
		slide_lib.layout_primitives.StyleRole.DECORATION,
		slide_lib.layout_primitives.StyleRole.DECORATION,
		slide_lib.layout_primitives.LinePattern.NONE, 1, 0, 3, 3)
	surface = slide_lib.layout_primitives.SlideSurface(
		slide_lib.layout_primitives.StyleRole.SECTION, False)
	if image is None:
		return SpecialtySlideComponents((slot,), (outer, inner, text, star), surface)
	image_rectangle = slide_lib.layout_primitives.LogicalRectangle(720, 175, 370, 460)
	image_slot = _slot("image", slide_lib.layout_primitives.PlaceholderKind.NONE,
		slide_lib.layout_primitives.PresentationRole.COMPONENT, image_rectangle, 1, None,
		slide_lib.layout_primitives.StyleRole.BODY)
	image_object = slide_lib.layout_object_builders.picture_object(
		"end-image", deck, image, image_rectangle, "image", 3)
	return SpecialtySlideComponents((slot, image_slot),
		(outer, inner, image_object, text, star), surface)


def _master_rectangle(frame: slide_lib.presentation_theme.FrameGeometry,
		theme: slide_lib.presentation_theme.PresentationTheme
		) -> slide_lib.layout_primitives.LogicalRectangle:
	"""Convert an authoritative master-frame fact to compiler logical geometry."""
	logical_per_cm = 360000.0 / theme.emu_per_logical_pixel
	return slide_lib.layout_primitives.LogicalRectangle(
		frame.x_cm * logical_per_cm, frame.y_cm * logical_per_cm,
		frame.width_cm * logical_per_cm, frame.height_cm * logical_per_cm)


def _decorative_shape(object_id: str,
		rectangle: slide_lib.layout_primitives.LogicalRectangle,
		kind: slide_lib.layout_primitives.ShapeKind,
		fill_role: slide_lib.layout_primitives.StyleRole | None,
		line_role: slide_lib.layout_primitives.StyleRole,
		line_pattern: slide_lib.layout_primitives.LinePattern,
		line_width_pt: float, corner_radius_pt: float, z_index: int,
		reading_order: int) -> slide_lib.layout_model.LayoutObject:
	"""Build one editable layout-owned decoration outside presentation members."""
	style = slide_lib.layout_content.ShapeStyle(fill_role, line_role, line_width_pt,
		line_pattern, corner_radius_pt)
	content = slide_lib.layout_content.ShapeContent(kind, style,
		slide_lib.layout_primitives.ObjectAccessibility(decorative=True))
	return slide_lib.layout_model.LayoutObject(object_id,
		slide_lib.layout_primitives.PresentationRole.GRAPHIC,
		slide_lib.layout_primitives.StyleRole.DECORATION, rectangle,
		slide_lib.layout_primitives.ObjectLayer.DECORATION,
		z_index, reading_order, content,
		origin=slide_lib.layout_primitives.LayoutObjectOrigin.THEME)


def _slot(name: str, kind: slide_lib.layout_primitives.PlaceholderKind,
		role: slide_lib.layout_primitives.PresentationRole,
		rectangle: slide_lib.layout_primitives.LogicalRectangle, order: int,
		frame: slide_lib.layout_primitives.FrameTextProperties | None,
		style: slide_lib.layout_primitives.StyleRole) -> slide_lib.layout_model.LayoutSlot:
	"""Construct one specialty-layout slot and matching topology member."""
	return slide_lib.layout_model.LayoutSlot(name, kind, role, rectangle, order,
		slide_lib.layout_primitives.PlaceholderProperties(style, frame))


def _frame_text() -> slide_lib.layout_primitives.FrameTextProperties:
	"""Give specialty text frames explicit horizontal shrink-only behavior."""
	return slide_lib.layout_primitives.FrameTextProperties(
		slide_lib.layout_primitives.Insets(0, 0, 0, 0),
		slide_lib.layout_primitives.VerticalAlignment.TOP,
		slide_lib.layout_primitives.TextWrap.WRAP,
		slide_lib.layout_primitives.OverflowPolicy.SHRINK)
