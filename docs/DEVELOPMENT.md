# Development workflow

This guide helps maintainers change the Djot slide builder while preserving its single authored-source
model and native editable outputs. It complements the canonical repository, Python, Markdown, and
pytest rules rather than repeating them.

## Start a maintainer session

- Work from the repository root and use the required Python environment for general repository work:

  ```bash
  source source_me.sh && python3 <command>
  ```

- Inspect the affected owner before changing it. The [pipeline map](PIPELINE.md) identifies the
  parser, import, layout, export, and terminal-output boundaries.
- Treat `.djot` files and their reachable local assets as authored inputs. ODP and PDF files
  are reproducible products; repair the source or its generator instead of editing a generated deck.
- Keep `output/` for pipeline products and `_temp/` for scratch work. Both must be safe to delete.
  Never write Djot files under `output/`, including generated fragments.
  If [the output check](../tests/test_output_hygiene.py) reports drift, move the listed files
  and their dependencies together, correct the destination and lint the masters before cleanup.
- Record an intentional source, interface, or validation change in [CHANGELOG.md](CHANGELOG.md).
  Put human requirements in [HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md) and settled technical choices in
  [DESIGN_DECISIONS.md](DESIGN_DECISIONS.md).

Use `lxml.etree` for Python XML objects and document-local namespace maps. Validate SVG assets
through `slide_lib.svg_images` and parse OpenDocument package XML through
`slide_lib.odf_package.parse_xml`.
The [XML import check](../tests/test_xml_imports.py) flags `defusedxml` and `xml.etree` imports in
tracked Python. Replace flagged imports with `lxml.etree` and use the shared parser for the format.

Keep authored Python lines at 120 characters or fewer, including in tests. Wrap long expressions
at logical boundaries and lay out inline Djot examples as readable source. Split files by
responsibility when they approach the separate physical line-count limit.

## Make and check a focused change

1. Lint the relevant Djot source before an export:

   ```bash
   source source_me.sh && python3 deck_tools.py lint path/to/deck.djot
   ```

2. Build the smallest affected deck in the format needed for the check:

   ```bash
   source source_me.sh && python3 deck_tools.py build path/to/deck.djot --format odp
   ```

3. Run the focused pytest module, then the fast lane when the change is ready:

   ```bash
   source source_me.sh && python3 -m pytest tests/test_<topic>.py -q
   source source_me.sh && python3 -m pytest tests/ -q
   ```

4. Inspect changed files before handoff. Use the repository bootstrap for Python checks,
   including SVG work, whitespace checks and changed documentation links.
   [TROUBLESHOOTING.md](TROUBLESHOOTING.md) covers current failure recovery;
   [GATE_AUDIT.md](GATE_AUDIT.md) retains historical gate-removal decisions.

For focused SVG tests, use the same bootstrap:

```bash
source source_me.sh && python3 -m pytest tests/test_<svg_topic>.py
```

Use `source source_me.sh && python3 <script>` for SVG scripts. Keep temporary review
artifacts in `_temp/`.

The permanent suite establishes fast, deterministic source and native-object behavior. Follow
[PYTEST_STYLE.md](PYTEST_STYLE.md) to decide which checks belong there. Run real LibreOffice
conversions and review the rendered slides for changes that affect presentation output.

The layout and export tests cover these contracts.

- Source visibility, capacity diagnostics, and definition layouts in
  [`test_layout_engine.py`](../tests/test_layout_engine.py).
- Authored table proportions, grouped table content, and shape mismatches in
  [`test_layout_tables.py`](../tests/test_layout_tables.py).
- Citations, talking-point layouts, and reading links in
  [`test_layout_text.py`](../tests/test_layout_text.py).
- Editable text, answer reveals, cell fills, and merges in
  [`test_odp_export.py`](../tests/test_odp_export.py).
- Picture placement and artwork in
  [`test_svg_and_definition_contracts.py`](../tests/test_svg_and_definition_contracts.py).

Use `tests/_temp/` for temporary pytest checks, then promote or delete them before handoff.
Lecture-specific counts, rebuild comparisons, and rendered acceptance checks stay task evidence;
they do not become permanent tests or fixtures. Keep renders and review artifacts in root `_temp/`.

## Validate a presentation change

Use `deck_tools.py` as the application front door. Build a folder only when the change requires
cross-deck coverage:

```bash
./build_slides.sh genetics
```

The same folder wrapper can target one lecture, for example `./build_slides.sh genetics/LECT04/`.

The folder wrapper delegates to `deck_tools.py build --format all`, producing editable ODP followed
by an ODP-derived PDF. Inspect each artifact for the question at hand: semantic tests do not
prove visual containment, and a rendered page does not prove editability. The [pipeline verification
lanes](PIPELINE.md#verification-lanes) define the evidence each check establishes.

When changing import behavior, begin with a trusted ODP input and review the emitted Djot and local
assets before treating them as canonical. Save legacy PPTX as ODP in LibreOffice first. ODP imports
read bounded native ODF facts directly. See [USAGE.md](USAGE.md#convert-an-existing-deck-to-djot)
for the import command and [PIPELINE.md](PIPELINE.md) for importer ownership and publication constraints.

## Review rendered teaching pages

Use [slide-specs/SLIDE_VISUAL_REVIEW_RUBRIC.md](slide-specs/SLIDE_VISUAL_REVIEW_RUBRIC.md) on demand after a presentation
change that may affect classroom clarity, hierarchy, or visual balance. Generate each review page by
building editable ODP and letting LibreOffice create its PDF. Standalone review uses the generated
PDF page. Migration review pairs the original PDF page with its corresponding LibreOffice-generated
PDF page and records functional visual equivalence as `improved`, `roughly equivalent`, or
`materially worse` with a visible teaching reason.

Record the qualitative concern and specific reason first, then use the advisory total band to select
follow-up. The rubric gives 18--20 as generally strong, 15--17 as contextual review, and 0--14 as
advisory visual attention. A small disposable paired-PDF check is the next calibration step for
migration-category repeatability; it belongs with rendered-review evidence rather than the permanent
offline test suite.

## Maintain repository tooling

- Run refresh utilities with `python3 -m slide_lib.refresh_weather` or
  `python3 -m slide_lib.refresh_podcast` after sourcing the environment. Reusable refresh and
  generation code belongs in `slide_lib/`; tests import those owning modules directly.
- Keep temporary verification in `_temp/`. Use in-memory `compile()` for syntax-only checks:
  `py_compile` and `compileall` explicitly write bytecode despite `PYTHONDONTWRITEBYTECODE=1`.
- Run `tests/test_markdown_links.py` for GitHub-browsable documentation and
  `tests/test_djot_links.py` for locally available slide assets and hyperlinks. Ignored teaching
  images remain local build outputs; source-only checks do not establish rendered layout or playback.
- Split source modules by responsibility before reaching the 1,000-line limit. The advisory band
  begins at 900 lines. Update callers to the new owners rather than adding re-export facades.
- Use `devel/` for repository engineering commands. [devel/DEVEL_README.md](../devel/DEVEL_README.md)
  documents Graphify mapping and its generated, untracked `graphify-out/` data.
- Preview a version or release operation before it writes changes:

  ```bash
  source source_me.sh && python3 devel/bump_version.py --help
  source source_me.sh && python3 devel/make_release.py --dry-run
  ```

- `devel/clean_build.sh` removes build and test output while retaining installed dependencies.
  `devel/dist_clean.sh` also removes dependency installs and is appropriate only when that wider
  cleanup is intended.
- Keep new maintainer scripts small and place reusable application behavior in `slide_lib/`. The
  placement and source-size rules live in [REPO_STYLE.md](REPO_STYLE.md#scripts-and-executables).

## Useful routes

- [INSTALL.md](INSTALL.md) - dependency and platform prerequisites.
- [USAGE.md](USAGE.md) - build, import, lint, and visibility commands.
- [PIPELINE.md](PIPELINE.md) - architecture, import contract, and evidence lanes.
- [PYTEST_AUTHORING_GUIDE.md](PYTEST_AUTHORING_GUIDE.md) - implementation patterns after the pytest
  policy approves a permanent test.
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md) - recovery paths for common local failures.
