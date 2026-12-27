# Code architecture

## Overview

The Python application compiles an extended-Djot deck into editable LibreOffice slides.
Djot holds the teaching content. The compiler decides where each object fits. The ODP writer
uses those decisions, and LibreOffice produces the classroom PDF from the ODP.

Use [FILE_STRUCTURE.md](FILE_STRUCTURE.md) to locate course materials and [PIPELINE.md](PIPELINE.md)
for the detailed
conversion workflow.

## Data flow

```text
.djot master and includes
  -> Deck (typed slides with source locations)
  -> CompilationResult (LayoutDeck and capacity diagnostics)
  -> editable ODP
  -> optional LibreOffice conversion and PDF bookmarks
```

1. **Select the decks.** [../deck_tools.py](../deck_tools.py) delegates to
   [../slide_lib/cli.py](../slide_lib/cli.py). For a folder build,
   [../slide_lib/native_export.py](../slide_lib/native_export.py) discovers sources and
   [../slide_lib/djot_sources.py](../slide_lib/djot_sources.py) excludes files already included by
   other decks. [../build_slides.sh](../build_slides.sh) calls the same build command with
   `--format all`.
2. **Read the lesson.** [../slide_lib/djot_parser.py](../slide_lib/djot_parser.py) assembles the
   included slides in order, preserving source locations, hidden state, citations, and
   `@speaker-notes`. [../slide_lib/course_links.py](../slide_lib/course_links.py) expands private
   course URLs only when referenced.
3. **Compile once per deck.** [../slide_lib/layout_engine.py](../slide_lib/layout_engine.py) measures
   and places the slides against the course theme.
   [../slide_lib/compilation_result.py](../slide_lib/compilation_result.py) keeps the physical plan
   and fitting diagnostics together. The `capacity` command can inspect this result without writing
   slides.
4. **Write the ODP.** [../slide_lib/odp_export.py](../slide_lib/odp_export.py) serializes the plan,
   including native speaker notes. Even `--format pdf` writes the editable ODP first.
5. **Produce PDFs when requested.** [../slide_lib/terminal_output.py](../slide_lib/terminal_output.py)
   finishes the ODP batch before starting PDF conversion.
   [../slide_lib/libreoffice.py](../slide_lib/libreoffice.py) runs the converter.
   [../slide_lib/pdf_outline.py](../slide_lib/pdf_outline.py) checks the page count against visible
   slides and uses `pypdf` to rebuild section and subsection bookmarks. The exporter stages the batch
   before replacing the published PDFs.

## Major components

### Source and layout contracts

- [../slide_lib/djot_blocks.py](../slide_lib/djot_blocks.py) and
  [../slide_lib/djot_inline.py](../slide_lib/djot_inline.py) parse content into the typed records in
  [../slide_lib/native_model.py](../slide_lib/native_model.py). The source model describes what the
  author wrote. [../slide_lib/layout_model.py](../slide_lib/layout_model.py) describes the positioned
  objects the exporter will write.
- [../slide_lib/layout_registry.py](../slide_lib/layout_registry.py) declares layouts and slots.
  [../slide_lib/djot_grammar.py](../slide_lib/djot_grammar.py) derives accepted spellings from the
  registry. [../slide_lib/layout_validation.py](../slide_lib/layout_validation.py) reports unsupported
  content at its source location.
- [../slide_lib/layout_builders.py](../slide_lib/layout_builders.py) selects the physical layout. For
  example, Learning Objectives and Key Takeaways both use `bookend`.
  [../slide_lib/layout_specialty_builders.py](../slide_lib/layout_specialty_builders.py) draws the
  shared frame. The author supplies the title and bullets. Definitions also use the frame, with term
  formatting applied by [../slide_lib/teaching_layouts.py](../slide_lib/teaching_layouts.py).
- [../slide_lib/layout_object_builders.py](../slide_lib/layout_object_builders.py) constructs text,
  images, and annotations. [../slide_lib/image_covers.py](../slide_lib/image_covers.py) places
  click-to-remove covers on images and
  [../slide_lib/citation_layout.py](../slide_lib/citation_layout.py) places citations.
  [../slide_lib/multiple_choice_layout.py](../slide_lib/multiple_choice_layout.py) measures questions
  and answer choices.

### Measurement and fitting

- [../slide_lib/presentation_theme.py](../slide_lib/presentation_theme.py) reads
  [../genetics/xlect99-template_2023.otp](../genetics/xlect99-template_2023.otp) and applies the
  selected course colors. [../slide_lib/layout_measurement.py](../slide_lib/layout_measurement.py)
  uses font metrics from [../assets/fonts/](../assets/fonts/).
  [../slide_lib/layout_size_selection.py](../slide_lib/layout_size_selection.py) chooses sizes and
  [../slide_lib/layout_flow_measurement.py](../slide_lib/layout_flow_measurement.py) allocates mixed
  text and image space.
- [../slide_lib/table_styles.py](../slide_lib/table_styles.py) resolves presets from
  [../slide_lib/table_styles.yaml](../slide_lib/table_styles.yaml) and local cell overrides.
  [../slide_lib/layout_table_measurement.py](../slide_lib/layout_table_measurement.py) prepares shared
  table groups and measures cells, including padding, spans, and equations.
- [../slide_lib/math_render.py](../slide_lib/math_render.py) sends equations to the local Node and
  MathJax helper [../slide_lib/math_render.mjs](../slide_lib/math_render.mjs).
  [../slide_lib/math_layout.py](../slide_lib/math_layout.py) positions the measured SVGs alongside
  editable text. [../slide_lib/odp_math.py](../slide_lib/odp_math.py) writes the resulting objects.

### Editable objects and media

- [../slide_lib/editable_text.py](../slide_lib/editable_text.py) builds editable paragraphs and reveal
  ranges. [../slide_lib/odp_text.py](../slide_lib/odp_text.py) writes paragraphs, links, lists, and
  native tables. [../slide_lib/odp_animation.py](../slide_lib/odp_animation.py) writes reveal timing.
  [../slide_lib/odf_package.py](../slide_lib/odf_package.py) validates and publishes the ODF package.
- The builder reads finished figures from local assets. Keep vector sources free of raster images.
  [../slide_lib/svg_images.py](../slide_lib/svg_images.py) checks SVG dimensions and rejects image
  elements in `.drawn.svg` files. The ODP writer converts selected large or gradient-heavy SVGs to
  standalone WebP media inside the package. The source SVG stays unchanged.
- When a referenced GIF is absent, the loader can use a sibling animated WebP.
  [../slide_lib/animated_webp.py](../slide_lib/animated_webp.py) prepares the GIF for ODP. For
  animated WebP media stored directly in the ODP, PDF conversion substitutes the first frame in a
  temporary copy.

### Trusted ODP import

Import is a one-time migration. Maintain the resulting Djot deck after conversion.

1. [../slide_lib/importers/odp_to_djot.py](../slide_lib/importers/odp_to_djot.py) coordinates the
   import. [../slide_lib/importers/odp_reader.py](../slide_lib/importers/odp_reader.py) reads the
   package, [../slide_lib/importers/odp_page_objects.py](../slide_lib/importers/odp_page_objects.py)
   extracts objects and notes,
   [../slide_lib/importers/odp_media.py](../slide_lib/importers/odp_media.py) validates media, and
   [../slide_lib/importers/odp_tables.py](../slide_lib/importers/odp_tables.py) reconstructs tables.
2. [../slide_lib/importers/source_regions.py](../slide_lib/importers/source_regions.py) and
   [../slide_lib/importers/source_tables.py](../slide_lib/importers/source_tables.py) describe source
   geometry. [../slide_lib/importers/slide_plan.py](../slide_lib/importers/slide_plan.py) uses those
   facts to select a supported layout. Difficult compositions become standard panels in source order
   with review reasons.
3. [../slide_lib/importers/emission_flow.py](../slide_lib/importers/emission_flow.py) groups
   components for [../slide_lib/importers/djot_emitter.py](../slide_lib/importers/djot_emitter.py).
   The importer validates the staged Djot and keeps only referenced media before publishing.
   [../slide_lib/importers/import_report.py](../slide_lib/importers/import_report.py) records source
   evidence, including original presenter notes. Those notes remain available in the report for
   authors writing `@speaker-notes`.

### Separate course workflows

- [../slide_lib/concept_maps.py](../slide_lib/concept_maps.py) calls a local Concept Map Maker
  checkout for BIOL 301 worked examples.
- [../slide_lib/artwork_sources.py](../slide_lib/artwork_sources.py) reads course evidence for the
  inventory and figure-credit tools. [../devel/figure_credits.py](../devel/figure_credits.py)
  separates public attribution from the local placement audit.
- BIOL 301 chemistry recipes use Ferrum before deck compilation. The shared helper and lecture
  catalogs are described in [../biol301/chemistry/README.md](../biol301/chemistry/README.md).

## Testing and verification

- `lint` checks syntax, layout rules, links, and local image references through
  [../slide_lib/djot_lint.py](../slide_lib/djot_lint.py). `stats` counts slides, layouts, and visuals.
  `capacity` reports fitting concerns. `audit` checks title wraps and short final lines.
- For migrations, `visibility` reports which ODP slides are hidden. `image-audit` compares image area
  in the source ODP and compiled Djot deck. See [USAGE.md](USAGE.md) for arguments.
- Run the offline suite with `source source_me.sh && python3 -m pytest tests/`.
  [../tests/e2e/](../tests/e2e/) contains separate runners. See [E2E_TESTS.md](E2E_TESTS.md).
- [../tests/e2e/e2e_djot_native_layouts.py](../tests/e2e/e2e_djot_native_layouts.py) checks editable
  objects after a LibreOffice resave, PDF list markers, and selectable captions.
- [../tests/e2e/e2e_figure_credits.py](../tests/e2e/e2e_figure_credits.py) checks that hidden slides,
  unresolved composite credits, and private notes stay out of public credits.

## Extension points

- For new syntax, add typed records, parser support, and source validation together. Document the
  author-facing form in [slide-specs/DJOT_SLIDE_SYNTAX.md](slide-specs/DJOT_SLIDE_SYNTAX.md).
- For a new layout, declare the contract, implement measurement and placement, and test the resulting
  objects. Change the exporter only when the plan needs a new ODF representation.
- For a new import case, keep extraction, layout selection, and Djot emission separate in
  [../slide_lib/importers/](../slide_lib/importers/). Check the emitted source and any review reasons
  in [../tests/](../tests/).

## Known gaps

- Verify object and list reveals during an Impress slideshow. The round-trip and PDF checks cannot
  establish the sequence of clicks during playback. See [ROADMAP.md](ROADMAP.md).
