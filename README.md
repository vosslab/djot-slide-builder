# djot-slides

A Python toolchain for biology instructors and other educators who need editable, lecture-ready
slides from concise Djot source, with native editable ODP and PDF output.

## One source, editable classroom decks

Write the teaching content once in readable extended-Djot, then make the versions you need for
classroom editing, LibreOffice, and distribution. The repository owns the parser, layout registry,
and exporters, so normal builds use native editable objects rather than a browser or a full-slide
raster stage.

```text
canonical extended-Djot source
  -> repository-owned Djot parser
  -> typed native slide-object model
  -> one CompilationResult with a format-neutral LayoutDeck and shared OTP theme
  -> native editable ODP -> LibreOffice PDF
```

The 16:10 master-slide theme is `genetics/xlect99-template_2023.otp`. ODP is the editable
artifact and LibreOffice derives its PDF. The theme is native presentation structure, not CSS or a
browser-rendered slide.

The lecture-oriented Genetics and Biotechnology source trees demonstrate the complete path: source
decks and their course-local assets live beside the lectures that use them, while generated ODP and
PDF files remain delivery artifacts. The [Genetics corpus record](genetics/README.md) preserves the
import inventory and validation evidence for its migrated decks.

Create or regenerate scientific illustrations in SVG Creative Tools. Copy the finished
SVG files to the asset directory of the deck that uses them.
[Genetics illustrations](https://github.com/vosslab/svg-creative-tools/blob/main/illustrations/genetics/README.md) and
[Biotechnology illustrations](https://github.com/vosslab/svg-creative-tools/blob/main/illustrations/biotech/README.md)

Browse [exemplars/README.md](exemplars/README.md) for seven short teaching-purpose
decks drawn from instructor coursework. The visual index connects each example to its source,
explains when to reuse the pattern, and includes local artwork credits and build instructions. The
maintained table-styles deck is the companion full demo; `./build_slides.sh exemplars` builds all
eight decks.

The command-line tools let an instructor:

- build one Djot deck or a lecture tree as editable ODP, PDF, or both;
- lint source and referenced assets before a build;
- inspect capacity, title wrapping, runts, and imported-image coverage without rewriting source;
- import a trusted ODP once, then maintain its Djot source; and
- refresh deliberately selected announcement material with `python3 -m slide_lib.refresh_weather`
  or `python3 -m slide_lib.refresh_podcast`.

For native table authoring, start with
[docs/slide-specs/TABLE_AUTHORING_GUIDE.md](docs/slide-specs/TABLE_AUTHORING_GUIDE.md). The maintained
[exemplars/table_styles.djot](exemplars/table_styles.djot) is the companion full demo of every
preset and the local formatting tools. Build it with:

```bash
source source_me.sh && python3 deck_tools.py build exemplars/table_styles.djot --format all
```

This writes `output/odp/table_styles.odp` and `output/pdf/table_styles.pdf`. Run outside an agent
sandbox because PDF export invokes LibreOffice.

## Project status

This is a pre-production, Djot-first presentation pipeline. The native parser, layouts, exports,
and one-time corpus acceptance are complete. An attended LibreOffice Impress click-playback check
for authored reveals remains open, so do not infer animation playback from a successful export or
PDF. See [docs/ROADMAP.md](docs/ROADMAP.md) for the current verification boundary.

<!-- screenshots:begin (managed by screenshot-docs) -->
![Rendered one-panel Disease vs. Disorder slide with three definition bullets](docs/screenshots/genetic_disorder_rendered_slide.webp)
<!-- screenshots:end -->

The image is an ODP-derived PDF render of the Djot excerpt below. It confirms readable static
output only; it does not prove that slide content is editable or that animations play in LibreOffice
Impress.

## Quick start

This macOS-focused workflow builds one existing lecture deck as an editable ODP. It needs Python
3.12, the packages in `pip_requirements.txt`, and LibreOffice Impress. `brew bundle` installs the
normal Homebrew build and verification tools; the pinned Jotdown validator is a separate dependency
for strict-Djot acceptance. Complete details are in
[docs/INSTALL.md](docs/INSTALL.md).

```bash
brew bundle
source source_me.sh && python3 -m pip install -r pip_requirements.txt
npm ci
source source_me.sh && python3 deck_tools.py build \
  genetics/LECT01/djot/lect01b-genetic_disorders.djot --format odp
```

The command writes `output/odp/lect01b-genetic_disorders.odp`, which you can open and edit in
LibreOffice Impress. Use `--format pdf` or `--format all` when a PDF is needed.

## What Djot source looks like

Layouts and slots make a slide's teaching structure visible in source. This small excerpt creates a
titled panel with three flat definition bullets; the full 23-slide deck is
[genetics/LECT01/djot/lect01b-genetic_disorders.djot](genetics/LECT01/djot/lect01b-genetic_disorders.djot).
See [docs/slide-specs/DJOT_SLIDE_SYNTAX.md](docs/slide-specs/DJOT_SLIDE_SYNTAX.md) for the complete authoring reference.

```djot
=== layout: one-panel

# Disease vs. Disorder

@body

- A disease is a pathophysiological response to internal or external factors. Have a characteristic set of signs and symptoms. Used as labels for ill health. Such as heart disease.
- A disorder is a disruption to regular bodily structure and function. Can simply mean something is not working right. An irregular heartbeat is a disorder
- Diseases may cause disorders, and disorders can lead to diseases.
```

Run a fast structural check while authoring:

```bash
source source_me.sh && python3 deck_tools.py lint genetics/LECT04/
```

Build the complete Genetics corpus with `./build_slides.sh genetics`, or only Lecture 04 with
`./build_slides.sh genetics/LECT04/`.

For the pinned native-Djot acceptance lane, run Jotdown before the same semantic lint as described
in [docs/USAGE.md](docs/USAGE.md). Fast lint checks source and referenced assets; it does not prove
visual layout, editable Office output, or attended animation playback.

## Bring forward trusted decks

`deck_tools.py import` is a one-time migration path for trusted instructor-owned ODP. Save a legacy
PPTX as ODP in LibreOffice before importing it. The importer
uses source facts and geometry to select layouts, preserves ordinary content as editable Djot where
supported, and normalizes difficult spatial compositions into standard native source-order layouts
with explicit review reasons. It never substitutes a rendered source slide or composite region.
Those standard layouts own the lecture theme, including the top gradient, centered titles, margins,
and nested-list indentation, so imported slides become consistent rather than visually copied.
Review the result once, then maintain the Djot deck as the sole canonical source.

```bash
source source_me.sh && python3 deck_tools.py import genetics/lecture.odp \
  --output genetics/LECT04/djot/lecture.djot
```

Close LibreOffice before an ODP import or an ODP/PDF build. Import only trusted files: archive and
image validation bounds repository processing, but does not sandbox LibreOffice. The trusted-input
boundary and import constraints are in [docs/INSTALL.md](docs/INSTALL.md) and
[docs/USAGE.md](docs/USAGE.md).

## Documentation

Start here:

- [docs/ANIMATION_GALLERY.md](docs/ANIMATION_GALLERY.md) - animated chromosome diagrams from the
  Genetics decks and review prototypes.
- [docs/slide-specs/README.md](docs/slide-specs/README.md) - authoritative slide authoring and review guides.
- [docs/INSTALL.md](docs/INSTALL.md) - macOS tools, Python environment, and conversion boundary.
- [docs/USAGE.md](docs/USAGE.md) - build, import, lint, and authoring commands.
- [docs/slide-specs/DJOT_SLIDE_SYNTAX.md](docs/slide-specs/DJOT_SLIDE_SYNTAX.md) - layouts, slots, source blocks, and
  reveal behavior.
- [docs/slide-specs/COLOR_GUIDE.md](docs/slide-specs/COLOR_GUIDE.md) - authoritative slide color and continuity.
- [docs/slide-specs/VOICE_GUIDE.md](docs/slide-specs/VOICE_GUIDE.md) - authoritative wording and voice preservation.
- [docs/slide-specs/PEDAGOGY_GUIDE.md](docs/slide-specs/PEDAGOGY_GUIDE.md) - authoritative teaching and study patterns.
- [genetics/README.md](genetics/README.md) - lecture-organized deck inventory and corpus evidence.
- [docs/ROADMAP.md](docs/ROADMAP.md) - current milestones and open acceptance gates.
- [docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md) - common local setup and conversion failures.

Understand the implementation:

- [docs/PIPELINE.md](docs/PIPELINE.md) - artifact flow, owners, authoring contract, and evidence
  lanes.
- [docs/CODE_ARCHITECTURE.md](docs/CODE_ARCHITECTURE.md) - package responsibilities and dependency
  direction.
- [docs/FILE_STRUCTURE.md](docs/FILE_STRUCTURE.md) - repository map and source/artifact boundaries.
- [docs/DESIGN_DECISIONS.md](docs/DESIGN_DECISIONS.md) - settled source, import, and export choices.

## License

Source code is available under the [MIT License](LICENSE.mit).
