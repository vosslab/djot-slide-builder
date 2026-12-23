# Pipeline architecture

This repository owns a native-object presentation pipeline with extended-Djot as its sole authored
deck source. Repository-owned Python parses `.djot` directly and never calls a browser or a
rendered-slide converter.

## Component map

```text
ONE-TIME EXISTING-PRESENTATION IMPORT

trusted ODP -> bounded ODF archive/XML/manifest facts
  -> odp_reader raw facts, odp_media validation, and odp_tables reconstruction
  -> source_regions/source_tables normalization -> SlidePlan geometry -> emission_flow -> djot_emitter
  -> staged Djot validation and reachable local assets -> non-overwriting draft publication
  -> render draft -> LLM source/draft evaluation -> repair and re-render
  -> accepted canonical Djot, with unresolved @replaceme markers retained

The imported presentation supplies structured text, list, table, image, and geometry facts only.
Ordinary source images remain assets. LibreOffice renders embedded SVM figures to validated PNG
and converts EMF and WMF to validated SVG. Conversion failures and missing live text in converted
SVG require review.
Difficult spatial compositions normalize into standard native
source-order layouts with review reasons; no source slide or composite region is rendered and
inserted as substitute content.

The reader returns raw positioned facts. `source_regions.py` normalizes text and visual regions and
`source_tables.py` plans table geometry at the trusted source boundary. `slide_plan.py` consumes
those facts for final semantic planning.

CURRENT REPEATABLE BUILD

canonical extended-Djot source
  -> deck_tools.py application CLI
  -> slide_lib.cli
  -> slide_lib.terminal_output for builds
  -> slide_lib.native_export
  -> slide_lib.djot_parser
  -> typed native slide-object model
  -> slide_lib.layout_engine compiles one immutable CompilationResult
  -> slide_lib.odp_export writes native page layouts and editable ODF objects
  -> LibreOffice PDF from that native ODP

genetics/xlect99-template_2023.otp
  -> slide_lib.presentation_theme
  -> shared 16:10 geometry, title, gradient, and outline semantics
  -> native ODP export
```

## Current direct-adapter architecture

The completed [native ODP layout migration](archive/native_odp_layout_migration.md) established
the direct native ODP construction path:

```text
semantic Deck + PresentationTheme.template_path
  -> compile_layout_deck(Deck, PresentationTheme) -> CompilationResult(LayoutDeck, diagnostics)
  -> write_odp(LayoutDeck, PresentationTheme, Path) -> editable ODP -> LibreOffice PDF
```

Before `compile_layout_deck` accepts capacity, the font-metric contract resolves every styled run
to a bundled readable face profile. It measures Pillow `getlength()` token-aware line breaks with
OTP list text-start/hanging indents and mixed-face ascent/descent line boxes. Atkinson
Hyperlegible Next serves ordinary text, Atkinson Hyperlegible Mono serves inline code, and IBM
Plex Sans Condensed serves displayed literal URLs. Each includes four real styles. Missing,
unreadable, wrongly identified, or embedding-restricted bundled faces fail before publication;
system-font discovery is not a substitute. Missing glyphs within a valid face remain the rendering
backend's responsibility, without Djot font overrides. The obsolete `0.25em` heuristic and
generic 10-percent width cap are not part of this pipeline.

ODP export embeds the original validated font bytes as face-specific `Fonts/` resources and maps
each editable run to its stable ODF face declaration using the public font family name.
Font files and licenses remain unchanged; ODP remains the sole input to LibreOffice PDF conversion.

The theme's ordinary outline policy is 1.30em line spacing, serialized in the OTP as
`fo:line-height="130%"`. `ParagraphProperties` holds the resolved list text-start and hanging
indents. For every wrapped line, compilation records a safe advance equal to the greater of nominal
1.30em and that line's maximum mixed-face ascent plus descent. ODP projects this physical plan fact
unchanged; the exporter does not measure text, select leading, or derive list geometry.

The pipeline has direct-import modules with no compatibility facade: `layout_model.py` owns
immutable physical facts, `layout_engine.py` owns allocation and preflight for the twelve
LibreOffice-backed layouts plus the project-owned `multiple-choice`, `gallery`, and `big-image` layouts,
`odp_export.py` owns ODF document/frame/package projection and `odp_text.py` owns ODF editable
text, lists, links, and tables. `PresentationTheme.template_path` is the sole template authority.

`math_render.py` validates equation-only authoring and invokes local MathJax for measured SVG.
`math_layout.py` allocates whole equation and native paragraph blocks; `odp_math.py` projects
them through the existing ODP writers. Mixed prose/SVG within a paragraph is unsupported.

The PDF path is intentionally downstream of editable ODP. Rendering a final ODP-derived PDF for
visual QA is separate from the production object-conversion chain and never supplies slide content.

## One-to-one capacity recovery

`layout_engine` emits exactly one physical `LayoutSlide` for each source slide. It measures every
rendered text path with committed font profiles, uses quarter-point candidates, and records a
structured source-location/layout/slot diagnostic when representable content needs a size below its
readable floor. The render plan remains format-neutral; an immutable `CompilationResult` carries the
diagnostics beside it through ODP export and the normal terminal summary.

`LayoutSlide.surface` selects a native page background and whether the master gradient remains
visible. Title, section, and closer decorations are typed vector shapes; authored lettering remains
font-backed text. ODP export maps surfaces to drawing-page styles and projects rounded rectangles,
lines, and stars as native ODF geometry without rasterizing type.

The native ODP serializer receives only point sizes at or above the shared 1 pt serializer-safe minimum.
Content that cannot fit even at that bound raises one source-located physical-capacity error before
an artifact is published. Generated ODP remains the sole production input to LibreOffice PDF
conversion.

`deck_tools.py capacity PATH` compiles selected Djot sources without writing presentation artifacts
or invoking LibreOffice, then reports the same source-located capacity diagnostics grouped by cause.

## Ownership boundaries

| Owner | Responsibility | Artifact |
| --- | --- | --- |
| `deck_tools.py` | Sole user-facing application entry point | Build, capacity, import, lint, and visibility commands |
| `slide_lib/cli.py` | Argument parsing and direct operation dispatch | Format-neutral command routing |
| `slide_lib/importers/odp_to_djot.py` | Direct ODP orchestration and staged non-overwriting publication | Djot source, assets, and provenance |
| `slide_lib/importers/odp_reader.py` | Bounded native ODP extraction and raw-fact orchestration | Raw runs, tables, images, notes, geometry, visibility, and page evidence |
| `slide_lib/importers/odp_geometry.py` | Page dimensions, transforms, and object geometry | Bounded raw geometry |
| `slide_lib/importers/odp_page_objects.py` | Page-local text, image, table, and vector extraction | Raw page objects |
| `slide_lib/importers/odp_media.py` | Bounded embedded-image validation | Admitted image blobs and media limits |
| `slide_lib/importers/odp_tables.py` | ODF table-cell reconstruction | Source table rows and cell runs |
| `slide_lib/importers/source_model.py` | Raw imported-presentation facts | Reader-to-planner/emitter records |
| `slide_lib/importers/source_regions.py` | Raw text and visual region normalization | Normalized source-region facts |
| `slide_lib/importers/source_tables.py` | Source table geometry and table planning | Table plans and cell geometry |
| `slide_lib/importers/slide_plan.py` | Geometry-first semantic planning | Final `SlidePlan` |
| `slide_lib/importers/figure_regions.py` | Figure and content-region recognition | Content region plans |
| `slide_lib/importers/multiple_choice_plan.py` | Question, answer, and figure recognition | Multiple-choice plan |
| `slide_lib/importers/topology.py` | Shared ordinary-layout topology matching | Registry-derived layout candidate |
| `slide_lib/importers/emission_flow.py` | Component reading-order and footer-flow grouping | Ordered emission components |
| `slide_lib/importers/emission_topology.py` | Component overlap and layout classification | Emitted component layout |
| `slide_lib/importers/djot_emitter.py` | Escaping and atomic component-to-Djot projection | Source-located Djot components |
| `slide_lib/importers/import_report.py` | Lossless normalized-region and note diagnostics | JSON-ready migration evidence |
| `slide_lib/djot_parser.py` | Extended-Djot framing, slots, actions, and block assembly | Typed slide model |
| `slide_lib/djot_sources.py` | Ordered chapter includes, local paths, shared theme, and master discovery | Physical source files with provenance |
| `slide_lib/djot_grammar.py` | Exact directive and action spellings derived from the layout registry | Shared Djot contract |
| `slide_lib/djot_lint.py` | Strict-tool invocation and source-only Djot semantics | Source diagnostics |
| `slide_lib/layout_registry.py` | Names, slots, topology, and LibreOffice classifier policies | `LayoutContract` |
| `slide_lib/layout_measurement.py` | Font-backed text metrics and wrapping | Resolved text facts |
| `slide_lib/layout_size_selection.py` | Readable font-size fitting policy | Selected sizes |
| `slide_lib/layout_table_measurement.py` | Table bounds and compile-scoped group measurement | Resolved table facts |
| `slide_lib/layout_flow_measurement.py` | Image dimensions and mixed text/image allocation | Mixed-flow physical facts |
| `slide_lib/layout_source_facts.py` | Unsupported source-fact inspection | Source validation facts |
| `slide_lib/layout_builders.py` | Standard and multiple-choice object construction | `LayoutSlide` objects |
| `slide_lib/layout_specialty_builders.py` | Cover, transition, closer, and focal-image construction | Native specialty objects |
| `slide_lib/layout_engine.py` | Public one-to-one compilation orchestration | Immutable `CompilationResult` |
| `slide_lib/presentation_theme.py` | Validated, format-neutral reading of the authoritative OTP | 16:10 page, gradient, title, and outline values |
| `slide_lib/odp_export.py` | ODF document structure, layouts, frames, notes, images, and package orchestration | Editable ODP structure |
| `slide_lib/odp_text.py` | Editable ODF paragraphs, spans, links, native lists, tables, and text styles | ODF text and table objects |
| `slide_lib/odp_animation.py` | Source-ordered ODF/SMIL timing trees | Native reveal timing |
| `slide_lib/odf_package.py` | Scoped lxml parsing, bounded ODF validation, and atomic publication | Validated ODP package |
| `slide_lib/libreoffice.py` | Process preflight and PDF conversion | ODP-derived PDF |
| `slide_lib/native_export.py` | Deck discovery, export stages, notes, and paths | Ordered deck and artifact paths |
| `slide_lib/terminal_output.py` | Transient progress, summaries, and expected failures | One concise Rich interface |
| `build_slides.sh` | Environment bootstrap for the folder command | One Python batch process |

`deck_tools.py` delegates command parsing to `slide_lib.cli`, which invokes reusable operations
directly. Build presentation stays in `terminal_output`, while `native_export` invokes the Djot
parser and imports the layout and LibreOffice owners. Lower-level owners do not import the
CLI or terminal interface. This one-way boundary keeps presentation, parsing, geometry, conversion,
and artifact orchestration separate.

## Existing-presentation import contract

Import normalization retains text, lists, genuine images, tables, and geometry before selecting a
target layout. `SlidePlan` is the geometry handoff: it carries a selected title, editable slot
candidates, true source-table metadata, and positive relation evidence used for native grouping.
The importer assigns a component as a complete unit and uses no deck-, slide-, or text-specific
exceptions.

Ordinary source prose and pictures project to editable Djot blocks. Direct source style, placeholder
role, actual top/group z-path, signed rotation, and normalized geometry provide the evidence for
bounded coupled relations. A visible degenerate connector retains a narrow normalized footprint
rather than being silently lost. Ordinary layout selection recognizes a clear mixed vertical
reading sequence before caption pairing and registry-topology matching; special relations remain
positive, bounded classifications.

A narrow coarse-body and picture-inset pair remains two direct editable objects in `two-panels`,
using exact source provenance and one explicit permission. Caption pairing is a single shared
positive relation grouped before topology and reuses the existing `two-plus-one` and footer
permission. A clear top-to-bottom sequence of pictures and prose shares one ordinary panel,
including image/text/image sequences where caption pairing would otherwise reserve separate
equal-height panels. Side-by-side relationships retain their existing comparison/grouping paths.
Mixed flow searches half-point font candidates and independently scales images to maximize
occupied area within the shared readability bounds. These routes use no slide-specific geometry
exceptions. See [mixed-content authoring](slide-specs/DJOT_SLIDE_SYNTAX.md#mixed-content-in-one-panel).

Before publication, mixed-flow import drafts are checked by the shared compiler. A readable
one-panel sequence does not need a review reason merely because it mixes object types.
An unreadable arrangement receives `@replaceme` in the generated source and a split recommendation
in the import report. Existing source-object, animation, overlap, and diagram-reconstruction
reasons remain; a better allocation cannot resolve missing content or lost spatial meaning.

A tightly coupled diagram and its distributed labels project as native text and genuine source
images in one standard source-order flow. Dense fields use a visible redesign diagnostic while the
import report retains every label's raw runs, safe link, source order, and normalized bounds.
Unsupported vector members are recorded for review rather than photographed. Ambiguous or
overlapping legacy geometry collapses into one standard native panel with a review reason, making
the loss of spatial semantics visible for redesign.

Publication retains only assets reachable from the parsed Djot deck below that deck's local
`assets/` directory. Missing, unsafe, or symlinked references fail staging; unreachable generated
files are pruned before non-overwriting publication. A private same-parent staging directory writes
assets first, atomically renames the asset directory, then commits the Djot file as the marker of a
complete import. A failed commit uses bounded rollback of only the staged publication.

Only actual ODP table metadata may become an editable native table. Header status and intentional
blank cells remain source-derived. Merged or spanned table cells require review before publication;
a diagram that merely resembles a grid stays native review content. Ambiguous table-bearing
geometry isolates every table in its own exact native grid cell; other ambiguous components use the
documented source-order normalization rather than inventing a legacy layout match.

## Authoring contract

[slide-specs/DJOT_SLIDE_SYNTAX.md](slide-specs/DJOT_SLIDE_SYNTAX.md) defines layouts, slots, and root
content. [slide-specs/DJOT_SLIDE_CONTENT.md](slide-specs/DJOT_SLIDE_CONTENT.md) defines content blocks,
component images, tables, and reveal syntax. `layout_registry` defines the catalog. `layout_engine`
compiles its contracts into a `CompilationResult`, and `odp_export` writes native LibreOffice
page-layout references and editable frames.

The compiler keeps each built-in identity distinct from its editable frames. LibreOffice's ODF
importer uses classifier-only `title`, `subtitle`, `outline`, `object`, and `graphic` tokens with
placeholder ordering and position to select a built-in layout. The mapping follows LibreOffice's
[`AutoLayout` enum](https://github.com/LibreOffice/core/blob/master/include/xmloff/autolayout.hxx),
[ODF importer](https://github.com/LibreOffice/core/blob/master/xmloff/source/draw/ximpstyl.cxx),
and installed `layoutlist.xml` definitions.

At the physical-object boundary, `title-slide` uses the theme's master title and outline frames,
and `section` uses its master outline frame with centered, middle-aligned text. `title-only` keeps
its native title placeholder and places following root-body objects as ordinary editable objects in
the free body region. [slide-specs/DJOT_SLIDE_SYNTAX.md](slide-specs/DJOT_SLIDE_SYNTAX.md) owns the author-facing rules.

Folder `pdf` and `all` builds stage their generated ODPs, preflight the closed desktop once, and
run direct headless `soffice` conversions one ODP at a time in source order. Each command has
`--norestore`, the Impress PDF filter, and an output directory; it must create its expected PDF.
The converter waits two seconds between files. Only after the complete staged result set succeeds
does publication replace final PDFs.

## Prepare raster images

Prepare raster assets before building. Use `mogrify -trim` for empty borders and the local
`rmimgbg1.sh` or `rmimgbg2.sh` scripts for optional background removal. When an authored
GIF link has no file, the build can encode it from a same-name animated WebP in the same
directory. See [slide-specs/RASTER_IMAGE_GUIDE.md](slide-specs/RASTER_IMAGE_GUIDE.md) for commands and review.
Use the [image replacement checklist](slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md) to decide whether
source artwork needs replacement.

## Verification lanes

| Lane | Establishes |
| --- | --- |
| Fast Python tests | Parser, layout validation, native object construction, and source diagnostics |
| Native semantic E2E | ODP text, lists, links, component images, template master, counts, and no full-slide image |
| ODP-derived PDF review | Final-page containment and visual teaching clarity |
| Optional pinned strict-Djot validator | Raw-Djot syntax before project slide semantics |
| Importer acceptance | Source conversion, full-corpus build, provenance, and visual comparisons |
| Native all-format acceptance | Eight sequential editable ODP and LibreOffice-derived PDF exports with matching counts |
| M5 permanent structural tests | Bounded ODF/SMIL timing structure and parser attachment rules |
| LibreOffice ODP round trip and PDF | Native layout retention, editable ODP objects, and final PDF state |
| Attended Impress check | Click-by-click reveal playback |

### Required LLM review of imported decks

Managers must complete the [slide conversion checklist](SLIDE_CONVERSION_CHECKLIST.md) and
record its results in the lecture review report, including weekly announcement updates.

Deterministic import is draft preparation, not pedagogical acceptance. Before accepting a converted
deck, an LLM compares every source slide with its rendered draft, using extracted text, geometry,
animation targets and timing, notes, and importer diagnostics as supporting evidence. Static PDF
pages alone cannot establish the original reveal sequence. A slide with no automated warning
still needs evaluation.

Review checks teaching sequence, question/answer separation, diagram-label relationships, definition
emphasis, image prominence, and scientific meaning. Compare deliberate color, capitalization,
underline, bold, and italics explicitly; LLM rewriting must not silently flatten them. Repair the Djot or component assets using
existing layouts, then render and check the changed slides again. Try mixed text/image flow in one
panel for sequential content before dividing objects among panels or marking a layout-only
problem for replacement. Compare figure prominence, label readability, and preserved reading
order; do not clear unrelated review reasons. Retain `@replaceme` where the
teaching intent remains unresolved and record concise slide-specific findings in the deck review.

A reviewed `@replaceme` is an acceptable result, not a failed conversion or a requirement to keep
retrying. A deck may complete conversion review with these markers when each has source provenance
and a clear reason recorded in a separate import report, slide map, or review file. Keep source
filenames, source slide numbers, and conversion provenance out of Djot files, including notes and
comments; reserve `@speaker-notes` for instructor notes. Zero replacement markers is not an acceptance criterion.

This is a required conversion workflow; the current import CLI does not automatically invoke or
enforce an LLM review. Repeatable builds from reviewed canonical Djot remain deterministic.

### Visual review evidence

LibreOffice converts the generated editable ODP to the PDF used for every generated-slide visual
review. Standalone review supplies that generated PDF page and the
[visual rubric](slide-specs/SLIDE_VISUAL_REVIEW_RUBRIC.md), then records five scores, a broad total band, and a
qualitative concern with its visible teaching reason. Migration review supplies the corresponding
original PDF page alongside the LibreOffice-generated PDF page and records `improved`, `roughly
equivalent`, or `materially worse` with the most important functional visual-equivalence reason.
Standalone review directs presentation improvements and remains separate from build gating.
For imported decks, this comparison supports the required LLM review above.

No one lane proves the complete product. Fast tests cannot prove LibreOffice conversion, and a
rendered page cannot prove editability. The E2E build verifies native ODP output, an ODP open/save
round trip, and ODP-to-PDF conversion.
It removes artifacts after success and retains diagnostic outputs after failure. Exact rendered-ink
percentages, source-line inventories, and per-run retained screenshots are not permanent acceptance
requirements.
An optional pinned strict-Djot validator is a source-acceptance check, not a replacement for
permanent offline parser tests. Importer conversion, a full-corpus build, visual comparisons, and native
all-format output are likewise one-time acceptance evidence. The native gate passed through strict
lint for 8 decks/336 visible slides/185 image occurrences, `build_slides.sh genetics`, the Djot
native-layout E2E, and ODP/PDF exports with editable text/direct images and the Lecture 02e native
table retained. Permanent pytest remains offline, fast, and
deterministic.
M5 permanent tests passed separately from its native ODP/PDF evidence. The headless evidence
passed; attended Impress playback remains open because macOS permissions blocked slideshow control.
See [wp_a1_animation_fidelity.md](archive/wp_a1_animation_fidelity.md).

## Durable source boundary

After one-time import, each deck has one selected canonical source form and local assets. ODP and
PDF are reproducible products. Imported ODP evidence does not become a second authored source.

See [HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md), [DESIGN_DECISIONS.md](DESIGN_DECISIONS.md), and
[USAGE.md](USAGE.md) for the corresponding requirement, rationale, and authoring contract.
