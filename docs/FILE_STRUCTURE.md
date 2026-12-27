# File structure

## Top-level layout

- [../deck_tools.py](../deck_tools.py) is the application entry point.
  [../build_slides.sh](../build_slides.sh) builds a folder of decks in both ODP and PDF formats.
- [../slide_lib/](../slide_lib/) contains the Python compiler, exporters, command handlers, and course
  utilities. [../slide_lib/importers/](../slide_lib/importers/) handles one-time migration from
  trusted ODP files. See [CODE_ARCHITECTURE.md](CODE_ARCHITECTURE.md) for the path from source to
  presentation.
- The five course trees are [../biol301/](../biol301/), [../biochem/](../biochem/),
  [../biostats/](../biostats/), [../biotech/](../biotech/), and [../genetics/](../genetics/). Each
  groups decks by lecture.
- [../evergreen/](../evergreen/) and [../shared/](../shared/) hold material used across courses.
  [../assets/fonts/](../assets/fonts/) contains the layout fonts and their licenses.
- [../exemplars/README.md](../exemplars/README.md) indexes teaching examples.
  [../prototype/README.md](../prototype/README.md) identifies material collected for review.
- [../tests/](../tests/) holds the offline pytest suite. [../tests/e2e/](../tests/e2e/) holds
  separately run checks for native presentations and figure credits.
- [../launchers/](../launchers/) provides thin wrappers for refresh commands. [../tools/](../tools/)
  holds standalone utilities. [../devel/](../devel/) holds maintenance scripts and artwork reports.

### Environment and dependencies

- [../source_me.sh](../source_me.sh) sets up the local Python environment. [../Brewfile](../Brewfile)
  lists the macOS tools, including Python 3.12, Node, librsvg, Poppler, and LibreOffice.
- [../pip_requirements.txt](../pip_requirements.txt) lists runtime dependencies.
  [../pip_requirements-dev.txt](../pip_requirements-dev.txt) adds testing, maintenance, and figure
  preparation tools.
- [../package.json](../package.json) and [../package-lock.json](../package-lock.json) define the local
  MathJax installation used by [../slide_lib/math_render.mjs](../slide_lib/math_render.mjs).

## Key subtrees

### Lecture sources and assets

Start with the course, then the lecture number. For example, [../biol301/LECT04/](../biol301/LECT04/)
separates the decks students see from the recipes that produce chemical structures.

```text
biol301/LECT04/
+- chemistry/
|  +- lipids.py
|  +- lipids.yaml
|  +- sugars.py
|  `- sugars.yaml
`- djot/
   +- lect04a-2027_biol301_announcements.djot
   +- lect04c-carbs.djot
   +- lect04d-lipid.djot
   +- SLIDE_DEVELOPMENT_NOTES.md
   `- assets/
      +- lect04c-carbs/
      `- lect04d-lipid/
```

- Edit the lecture master or its included fragments in
  [../biol301/LECT04/djot/](../biol301/LECT04/djot/). The `a` deck contains announcements. Lettered
  content decks such as
  [../biol301/LECT04/djot/lect04d-lipid.djot](../biol301/LECT04/djot/lect04d-lipid.djot) use the
  lecture bookends.
- Put finished figures in the deck's folder under
  [../biol301/LECT04/djot/assets/](../biol301/LECT04/djot/assets/). Keep SVG artwork vector-only.
  Store original or owned raster images as separate WebP files.
- Keep research and production notes in
  [../biol301/LECT04/djot/SLIDE_DEVELOPMENT_NOTES.md](../biol301/LECT04/djot/SLIDE_DEVELOPMENT_NOTES.md).
  Put speaking prompts in `@speaker-notes` in the Djot source.
- Keep original presentation evidence in the course or lecture's existing `old/` directory when
  available. [../genetics/README.md](../genetics/README.md) records the Genetics import inventory.

### Shared and dated slides

- [../evergreen/README.md](../evergreen/README.md) describes reusable slides.
  [../evergreen/icebreakers.yaml](../evergreen/icebreakers.yaml) and
  [../evergreen/cool_days.csv](../evergreen/cool_days.csv) hold prompt and calendar data.
  Course-specific fragments stay with the course, for example
  [../genetics/evergreen/](../genetics/evergreen/).
- [../shared/README.md](../shared/README.md) explains dated observances, weather graphics, and podcast
  slides. An explicit `repo:` include selects the shared slide for a particular announcement deck.
- [../slide_lib/refresh_weather.py](../slide_lib/refresh_weather.py),
  [../slide_lib/refresh_podcast.py](../slide_lib/refresh_podcast.py), and
  [../slide_lib/refresh_niltc_show.py](../slide_lib/refresh_niltc_show.py) own the refresh commands.
  [../slide_lib/make_youtube_slide.py](../slide_lib/make_youtube_slide.py) prepares a video slide.

### BIOL 301 supporting material

- [../biol301/chemistry/README.md](../biol301/chemistry/README.md) indexes lecture recipes.
  [../biol301/chemistry/ferrum.py](../biol301/chemistry/ferrum.py) is the shared Ferrum helper.
  Lecture-specific recipes and molecule catalogs live together, for example in
  [../biol301/LECT04/chemistry/](../biol301/LECT04/chemistry/).
- [../biol301/artwork_evidence.tsv](../biol301/artwork_evidence.tsv) records sources and licenses for
  the artwork inventory and credits.
  [../devel/biol301_artwork_inventory.py](../devel/biol301_artwork_inventory.py) inventories
  placements and checks SVGs for embedded images.
  [../devel/figure_credits.py](../devel/figure_credits.py) generates credits and a local audit.
- [../biol301/WRITING_ASSIGN/djot/](../biol301/WRITING_ASSIGN/djot/) holds writing decks. The concept
  map inputs and worked examples are described in
  [../biol301/WRITING_ASSIGN/djot/concept_maps/README.md](../biol301/WRITING_ASSIGN/djot/concept_maps/README.md).
- [../biol301/OBJECTIVE_REVIEW.md](../biol301/OBJECTIVE_REVIEW.md) links learning objectives to
  practice and feedback. [../biol301/practice/](../biol301/practice/) holds supporting activities.

## Generated artifacts and local files

[../.gitignore](../.gitignore) lists generated and machine-local files. Some ignored files are
required
inputs, so check their purpose before cleaning a working directory.

- Builds write `output/odp/<stem>.odp` and, when requested, `output/pdf/<stem>.pdf`. Output names use
  the source filename without its extension. Decks with the same stem share a destination even when
  their course folders differ.
- Concept map products go to `output/concept_maps/`. Figure credits default to
  `output/<course>_credits/` and `output/<course>_image_credits.html`.
- Import writes a new Djot deck and the media it references. The generated report lives beside those
  assets at `assets/<stem>/import_report.json`. The deck and its referenced media become source inputs
  for future builds.
- `course_links.local.yaml` supplies private URLs. Some lecture images also exist only locally. The
  presentation template [../genetics/xlect99-template_2023.otp](../genetics/xlect99-template_2023.otp)
  is an explicit exception to the general ignore rules for presentation files.
- Use `_temp/` at the repository root for scratch work. `node_modules/` holds installed packages.
  `graphify-out/` holds generated repository maps.

## Documentation map

- [../README.md](../README.md) introduces the project. [../AGENTS.md](../AGENTS.md) describes the
  local workflow. [INSTALL.md](INSTALL.md) covers setup and [USAGE.md](USAGE.md) covers commands.
- [slide-specs/README.md](slide-specs/README.md) indexes slide specifications. Start with
  [slide-specs/AUTHORING_GUIDE.md](slide-specs/AUTHORING_GUIDE.md). For short opening and closing
  slides, use
  [slide-specs/LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md](slide-specs/LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md).
- [slide-specs/SCIENTIFIC_ILLUSTRATION_STANDARD.md](slide-specs/SCIENTIFIC_ILLUSTRATION_STANDARD.md)
  covers scientific artwork and review.
  [slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md](slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md) covers figure
  preparation.
- [PIPELINE.md](PIPELINE.md) describes conversion. [DESIGN_DECISIONS.md](DESIGN_DECISIONS.md) records
  design choices. [HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md) records instructor preferences.
- [ROADMAP.md](ROADMAP.md) and [TODO.md](TODO.md) track open work. [active_plans/](active_plans/)
  holds current plans, audits, and reports. [archive/](archive/) holds historical records.

## Where to add work

- Put new slides and figures in the relevant lecture. Move reusable material into the appropriate
  course or cross-course collection when a second deck needs it.
- Add application behavior in [../slide_lib/](../slide_lib/) and behavior tests in
  [../tests/](../tests/). Use [../tests/e2e/](../tests/e2e/) for checks that need the complete
  application workflow.
- Follow [../tools/TOOLS_README.md](../tools/TOOLS_README.md) for standalone utilities and
  [../devel/DEVEL_README.md](../devel/DEVEL_README.md) for repository maintenance.
- Put slide authoring rules in [slide-specs/](slide-specs/) and project references in
  [docs/](.). Record user-facing changes in [CHANGELOG.md](CHANGELOG.md).
