# djot-slides

Biology instructors and other educators can write lecture slides in Djot. This Python tool builds
editable LibreOffice presentations and exports PDFs for students from the same source.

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

Browse [exemplars/README.md](exemplars/README.md) for short teaching examples drawn from instructor
coursework. The visual index connects each example to its source and includes pattern notes, artwork
credits, and build instructions. Use `./build_slides.sh exemplars` to build the collection.

The command-line tools let an instructor:

- build one Djot deck or a lecture tree as editable ODP presentations, PDFs for sharing, or both;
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

Build a short deck on in vitro DNA synthesis and PCR with the included files. Run these commands
in Bash from the repository root on macOS. For Python 3.12 setup, see
[docs/INSTALL.md](docs/INSTALL.md#install-tools).

```bash
brew bundle
source source_me.sh && python3 -m pip install -r pip_requirements.txt
npm ci
source source_me.sh && python3 deck_tools.py build \
  exemplars/exemplar_02_text_explanations.djot --format odp
```

Open `output/odp/exemplar_02_text_explanations.odp` in LibreOffice Impress. Look for **In Vitro DNA
Synthesis** on the first slide and check that you can select and edit the body text. Use
`--format all` to also create `output/pdf/exemplar_02_text_explanations.pdf` for viewing.

## What Djot source looks like

Layouts and slots make a slide's teaching structure visible in source. This excerpt creates a
titled panel with three definition bullets. See the full source at
[genetics/LECT01/djot/lect01b-genetic_disorders.djot](genetics/LECT01/djot/lect01b-genetic_disorders.djot).
Building that lecture requires local PNG assets.
See [docs/slide-specs/DJOT_SLIDE_SYNTAX.md](docs/slide-specs/DJOT_SLIDE_SYNTAX.md) for the complete authoring reference.

```djot
=== layout: one-panel

# Disease vs. Disorder

@body

- A disease is a pathophysiological response to internal or external factors. Have a characteristic set of signs and symptoms. Used as labels for ill health. Such as heart disease.
- A disorder is a disruption to regular bodily structure and function. Can simply mean something is not working right. An irregular heartbeat is a disorder
- Diseases may cause disorders, and disorders can lead to diseases.
```

Use lint to check slide structure and referenced assets before building.

```bash
source source_me.sh && python3 deck_tools.py lint exemplars/exemplar_02_text_explanations.djot
```

Open the exported deck to check layout and editability. With local course assets in place, build
all Genetics lectures with `./build_slides.sh genetics` or Lecture 04 with
`./build_slides.sh genetics/LECT04/`. Decks that use private course URLs also need a local
configuration file. See [docs/INSTALL.md](docs/INSTALL.md#local-course-links).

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
- [biol301/LECT04/djot/lect04b-polymers.djot](biol301/LECT04/djot/lect04b-polymers.djot) - BIOL 301
  lecture on biological macromolecules.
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
