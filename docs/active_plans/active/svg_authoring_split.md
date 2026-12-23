# Plan: Separate SVG authoring from slide building

## Context

Djot Slide Builder currently contains reusable SVG drawing tools and figure recipes as well as the
pipeline that builds decks. `svg-creative-tools` is the standalone authoring repository. A complete
SVG file is the handoff from an author to a slide builder. Each checkout must work in isolation.

For current slide use, see [IMAGE_REPLACEMENT_CHECKLIST.md](../../slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md).

## Objectives

- Generate, compose, and validate SVG artwork from `svg-creative-tools` using its own tooling and
  inputs.
- Preserve each individual SVG renderer. Organize course authoring sources under
  `illustrations/biotech/<topic>/` and `illustrations/genetics/<topic>/`.
- Build existing Djot decks from checked-in artwork using Djot Slide Builder and its own tooling.
- Preserve reproducible figure recipes and slide output behavior through the move.

## Design philosophy

Use an ordinary SVG file as the interface. Following **Keep it simple (KISS)** and **Fix the design,
not the symptom**, keep each runtime self-contained and use existing commands where they fit that
boundary. Verify the two workflows in isolated copies so the working tree cannot hide a missing
input or dependency.

## Scope

- Inventory drawing code, recipes, tests, fonts, artwork inputs, templates, and user guidance.
- Move general SVG authoring and the figure-producing parts of mixed tools into the SVG repository.
- Keep deck assembly, SVG placement and sizing, equation rendering, and legacy import conversions in
  Djot Slide Builder.
- Retain the slide-ready assets and their references. Update instructions to show where to author a
  replacement and where to put the completed file.

## Non-goals

- Redesign the drawings, slide layouts, or existing media input formats.
- Build cross-repository orchestration or a dependency between the checkouts.
- Revive historical, withdrawn course-deck experiments.

## Current state summary

The `svg_tools/` package owns drawing primitives, SVG composition, typography, normalization, and
specimens. Authoring recipes also live next to course assets and in prototype, illustration trial,
and archive directories. Some recipes read templates or reference drawings rather than generating
everything from primitives. Slide-builder internals also produce SVG when rendering equations or
converting imported legacy media.

## Architecture boundaries and ownership

### Mapping (milestones -> components)

| Milestone | Component | Review boundary |
| --- | --- | --- |
| M1 | Existing code and resources | Each entry point, dependency, and output owner is identified. |
| M2 | `svg-creative-tools` and retained slide pipeline | A complete `.svg` file is usable by the consumer after a manual copy. |
| M3 | Standalone SVG authoring | Recipes and their required assets work with the SVG checkout and its own runtime only. |
| M4 | Djot Slide Builder | Decks build using staged artwork and local equation and legacy conversion code. |

### File scope

| Location | Intended change | Canonical source for generated output |
| --- | --- | --- |
| `svg_tools/`, SVG examples and tests | Move the toolkit, specimens, authoring validation, and behavior tests into the SVG repository. | Toolkit examples and SVG recipe code |
| Course figure recipes, prototype renderers, and working illustration examples | Give each individual authoring renderer a location under its course in `illustrations/`. Split deck-generation steps from mixed workflows. Keep generic examples with their independent toolkit. | Individual renderers with local templates, data, fonts, and source artwork |
| `slide_lib/render_tetrad_tables.py` | Move the SVG authoring recipe and its tested behavior with its problem data and ascus inputs. | Fixed problem data and source ascus SVGs |
| `slide_lib/` conversion, equation, and layout code | Keep slide-owned SVG sizing, equation rendering, and import conversions. Remove authoring imports from the slide runtime. | Djot equations or imported slide media |
| Course asset directories | Keep the complete, checked-in SVGs that the decks reference. | SVG repository recipes where available |
| README and current usage, development, and design guidance | Describe each standalone workflow and the SVG file handoff. | Implemented commands and boundaries |

## Milestone plan

| M | Title | Summary | Goal |
| --- | --- | --- | --- |
| M1 | Inventory entry points | Locate authoring code, tests, and inputs across both checkouts. | Define the full scope of the split. |
| M2 | Establish standalone workflows | Move authoring sources and update both repositories. | Complete the SVG file handoff. |
| M3 | Verify isolated authoring | Exercise the toolkit and recipe commands away from Djot Slide Builder. | Confirm that figures regenerate with local inputs. |
| M4 | Verify isolated slide builds | Exercise slide layout, export, and conversions away from the SVG repository. | Confirm that complete SVGs are sufficient to build decks. |

### Inventory entry points

- Depends on the existing repositories and their tracked and nonignored files.
- Enter with the agreed SVG-only handoff.
- Deliver an original-to-new inventory of each individual renderer, including SVG behavior in mixed
  tools, plus the tool dependencies and generated assets.
- Exit when each working authoring entry point has a destination and its input locations are known.
- Parallel-plan ready: yes. Course workstreams and shared-tool inventory can proceed independently.

### Establish standalone workflows

- Depends on M1 for each workstream so code and inputs travel together.
- Enter once the workstream has identified its runnable entry points and consumed assets.
- Deliver relocated recipes and tests, a local SVG runtime, retained slide-owned SVG operations, and
  current instructions in each repository.
- Exit when SVG authoring has its own inputs and there is no source-code import, run command, or
  shared checkout requirement across the boundary.
- Parallel-plan ready: yes. Toolkit, recipe families, slide cutover, and documentation have distinct
  file ownership.

### Verify isolated authoring

- Depends on M2 for the toolkit and every moved recipe family.
- Enter with an isolated SVG checkout and its documented environment.
- Deliver regeneration, SVG validation, and focused test evidence from that checkout.
- Exit when maintained entry points can generate their expected SVG outputs and a representative
  set renders with the expected text, geometry, and images.
- Parallel-plan ready: yes. Independent recipe groups can render to separate temporary paths.

### Verify isolated slide builds

- Depends on M2 for retained asset paths and slide-owned conversions. Use an SVG output from M3 for
  the file handoff check.
- Enter with an isolated Djot checkout and its documented environment.
- Deliver targeted and base-suite results plus an export from that checkout.
- Exit when a representative deck consumes an SVG produced by the standalone workflow and slide
  equation rendering and legacy import conversions pass their applicable checks.
- Parallel-plan ready: yes. Conversion tests and isolated deck smoke builds can run independently.

## Test and verification strategy

- Run the existing SVG behavior tests and `pyflakes` on moved Python entry points. Run recipe smoke
  checks from an isolated checkout and record missing inputs and unexpected outputs. Fix the source
  recipe or the SVG repository's documented setup when one fails.
- Check representative SVGs for valid XML, dimensions, internal references, and embedded resources.
  Use the actual slide input checks and rendered output for the end-to-end sample.
- Run focused slide tests for SVG input, equations, and applicable legacy import paths. Run the base
  suite with `source source_me.sh && python3 -m pytest tests/` and export using the supplied scripts.
  Run any command that can invoke LibreOffice outside the sandbox per `AGENTS.md`.
- Verify isolation using fresh paths, each repository's own bootstrap, and no inherited project
  import path. A cross-checkout dependency is a defect to fix at the owning boundary.
- Keep run evidence and temporary renders under `_temp/`. Retain permanent tests where they protect
  supported behavior.

## Migration and compatibility policy

Copy complete outputs into the existing course asset locations when a recipe changes artwork. Keep
the consumer's existing image references and layout conventions. Generic normalization, drawing, and
recipe authoring instructions belong with the SVG tools. Course asset placement and slide sizing
instructions belong with the builder.

## Risk register

| Risk | Trigger and impact | Owner and response |
| --- | --- | --- |
| A recipe reads a teaching-tree path or indirectly imported tool. | A regeneration works in the nested checkout and fails when isolated. | Move the required input or split the mixed entry point in the authoring workstream. |
| A transferred authoring input is also a live slide asset. | A deck can no longer resolve an existing reference. | Restore the built asset at its existing consumer path during slide integration. |
| SVG changes alter appearance or compatibility. | A regenerated figure is unreadable, malformed, or rejected by the builder. | Trace the issue to its recipe, serializer, or slide-specific conversion and fix it there. |

## Documentation close-out requirements

- Describe setup and a runnable authoring example in the SVG repository.
- Document the file handoff and retained automatic conversions in Djot Slide Builder.
- Record migration and verification outcomes in `_temp/svg_split_ledger.md` during execution and
  summarize durable user-facing changes in the applicable project documentation.
- Record each renderer's original and new path in `_temp/svg_renderer_migration.md`.
