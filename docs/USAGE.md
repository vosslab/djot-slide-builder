# Usage

Use extended-Djot source to create editable ODP presentations and ODP-derived PDFs. The primary
entry point is `deck_tools.py`; selected utilities run as `slide_lib` modules.

## Quick start

Build one lecture deck as ODP:

```bash
source source_me.sh && python3 deck_tools.py build \
  genetics/LECT01/djot/lect01b-genetic_disorders.djot --format odp
```

Build all eligible Djot decks below a lecture folder as ODP and PDF:

```bash
./build_slides.sh genetics/LECT04
```

Keep Djot sources, assets and reusable inputs outside `output/` and `_temp/`. Both directories
are disposable. Never store Djot files in `output/`, even when a script generates them.

Outputs are written under `output/odp/` and `output/pdf/`. Open the ODP in LibreOffice Impress
when you need an editable presentation; PDF is the distribution copy. Keep source SVGs in the
deck assets and let the build handle export-manual flattening is not needed. For agents, run every
command that can invoke LibreOffice through its repository
script with `sandbox_permissions="require_escalated"`; this applies to ODP builds, PDF builds,
and legacy conversion, not only the PDF example.

Aim to keep generated PDFs under 1 MiB, without imposing a hard cap. Files that retain animation
may exceed that size. Keep original SVG files in the deck assets. ODP export may embed a generated
transparent WebP for a source SVG at least
128 KiB, or at least 12 KiB when it uses linear or radial gradients. These export-only images use
quality 90 and target a 1600-pixel long edge, subject to rounding. SVG originals remain intact,
generated math SVGs keep their normal path, and slide text stays native. PDF export downsamples
images to 80 dpi. The bookmark pass uses pypdf to merge duplicate PDF objects.

Builds read Djot and assets directly from the working tree, including ignored local files.
Staging is never required. Keep third-party images and all PNGs local as described in
[slide-specs/RASTER_IMAGE_GUIDE.md](slide-specs/RASTER_IMAGE_GUIDE.md).

The PDF table of contents uses the titles of visible `section` and `subsection` slides.
Subsections appear under the preceding visible section when there is one.

## Rebuild BIOL 301 concept maps

Run from the Djot repository root with the local Concept Map Maker checkout installed.

```bash
source source_me.sh && python3 deck_tools.py concept-maps
source source_me.sh && python3 deck_tools.py concept-maps --format both
```

Open `output/concept_maps/index.html` after the build. Share the entire `output/concept_maps/`
folder so students can open the gallery, zoom in on the maps, download CSVs and read the ten
definitions for each example offline. Published article links and Concept Map Maker require
internet access. Use the course passages for the activity. See the
[BIOL 301 concept map examples](../biol301/WRITING_ASSIGN/djot/concept_maps/README.md).

Djot passes the output path, format and [worked CSV directory](../biol301/WRITING_ASSIGN/djot/concept_maps/maps)
to Concept Map Maker (CMM). CMM defaults to `~/nsh/TYPESCRIPT/concept-map-maker`. Use
`--cmm PATH` for a different checkout. Follow CMM's install guide for Node, Playwright
Chromium and pypdf.

The default produces one Letter PDF per CSV in `output/concept_maps/pdf/`. Use
`--format svg` for SVGs in `output/concept_maps/svg/` or `--format both` for matching
copies. CMM starts its local preview for the batch and closes it afterward. It checks
the worked examples, chooses the orientation, layout, shape and palette, and verifies
selectable text in each requested PDF before replacing previous exports. If a check
fails, fix the named CSV and run the command again.

After CMM succeeds, the command copies the CSVs into `output/concept_maps/maps/` and
rebuilds the gallery from the [glossary](../biol301/WRITING_ASSIGN/djot/concept_maps/GLOSSARIES.md)
and the depth report. The gallery links to the formats requested for that build.

The batch checks validate worked examples. Course submission requirements are in the current
assignment instructions.

`output/concept_maps/depth_report.csv` counts bubbles at each distance from the origin.
For example, `1 4 8 12 6` means one main concept, four bubbles one arrow away, eight two
arrows away and so on. A bubble with two paths counts once at the shorter distance.
Sort by **Single-bubble levels at end** to find long chains. Check whether the abstract
supports a connection closer to the main concept before moving a branch.

## Use SVG figures

Optional artwork tools can create `goodsell-oxillustrate-rs` (`illustrate`) renders of PDB
structures to WebP, chemical-structure SVGs from Ferrum Chemical Forge including Fischer and
Haworth projections, protein rotations from Protein Structure Animator, and biological diagrams
from SVG Creative Tools, including membranes and cells. Install or set up a tool only when you
want to create that kind of figure; existing figures can be used as assets without their authoring
tools. Use figures in their tools' natural output. In ODP, keep authored slide text editable above
transparent objects and slide objects movable; labels integral to a figure can remain in its image.
PDF is for viewing. The slide build still requires its normal dependencies, including `rsvg-convert`
from librsvg for large SVG components. See
[Biochemistry image tools](slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md) for
tool details and available links.

For SVG Creative Tools, see its [genetics illustrations](https://github.com/vosslab/svg-creative-tools/blob/main/illustrations/genetics/README.md)
and [biotechnology illustrations](https://github.com/vosslab/svg-creative-tools/blob/main/illustrations/biotech/README.md).
Copy the finished SVG into the deck's assets directory and reference it with an image link that
supplies meaningful alt text. See [SVG_DIAGRAMS.md](slide-specs/SVG_DIAGRAMS.md) for asset
placement, provenance, and rendered checks. Use the [image replacement checklist](slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)
when deciding whether existing artwork needs replacement.

## Prepare a BPQ activity

Preview a saved vote with `python3 deck_tools.py bpq-refresh prototype/bpq/half_maximum.djot`.
For updated BPQ wording, styling or a new draw, supply the new trusted MC bank after
the subdeck path. [Review before writing](slide-specs/BPQ_PROBLEMS.md#refresh-an-existing-vote).
For other layouts, [update the activity in place](slide-specs/BPQ_PROBLEMS.md#update-a-hand-authored-activity).

Use `deck_tools.py bpq-text` for editable HTML fields and `deck_tools.py bpq-figure` for
individual visuals in trusted HTML. The latter runs scripts in Chromium using Exam Formatting
Tools. See [Teaching with Biology Problems](slide-specs/BPQ_PROBLEMS.md) for prerequisites,
examples and lecture placement. Both operations are optional during authoring.

## Core commands

```bash
# Check Djot source without building.
source source_me.sh && python3 deck_tools.py lint genetics/LECT04

# Inspect fitting concerns without writing ODP or PDF artifacts.
source source_me.sh && python3 deck_tools.py capacity genetics/LECT04

# Report title wrapping and short final lines as JSON.
source source_me.sh && python3 deck_tools.py audit genetics/LECT04
```

Pass one or more `.djot` files or folders to `lint`. It parses deck masters and their includes,
validates slide layouts, and checks image references and hyperlinks in the working tree.
Image checks include untracked local files. `capacity` checks how content fits,
and `build` produces the ODP or PDF for visual review.

Use `build --format all`, `build --format odp`, or `build --format pdf`; `all` is the default.
Folder selection is recursive and includes `.djot` source only. In a copied checkout without Git
metadata, run commands from the top-level folder containing `build_slides.sh` and `slide_lib/`.

Each build adds a subdued rendering timestamp to slide 1 and the last visible `theend` slide,
when present. Both show the same local date, time with seconds, and time-zone abbreviation.
The small IBM Plex Sans Condensed text remains selectable in ODP/PDF and updates when you rebuild the source.
It is generated automatically; no `@caption` or date text needs to be added to the source.

### Count images and text-only slides

```bash
source source_me.sh && python3 deck_tools.py stats biotech/LECT12/djot/lect12c-set_7_bioethics_in_biotechnology.djot
```

Give `stats` a single Djot deck or its main include file. Add `--json` for machine-readable
counts and percentages. The command reads the source, follows chapter includes and reports
the number of hidden slides. All percentages use visible slides in the named row.

- **Panel layouts** combines `one-panel` with all `*-panels` layouts. Moving a slide from
  `one-panel` to `two-panels` to add a figure keeps the total number of panel slides the same.
- **Without section headings** omits `section`, `subsection`, and `subsubsection`.
- **Content slides** also omits the opening title, closer, and blank slides.
  **Content without bookends** also omits the `bookend` layout often used for objectives and questions.
- **Dedicated image layouts** groups `big-image`, `gallery`, `image-comparison`, and `movie-panel`.
  The layout table also shows image use in ordinary layouts such as `two-panels`.

An image, a native table, or a display equation counts as a visual. A slide with several
such elements counts once under **Any visual**. **Image placements** counts each authored
image reference, including repeated uses. **Text only** includes inline math. **No visual**
also includes blank slides. Theme artwork and speaker notes do not contribute to coverage.
Use `lint` to check that the referenced image files exist.

`stats` also lists stretches of four or more text slides by classroom PDF page number.
Headings, covers, closers, blanks and hidden slides neither add to a stretch nor interrupt it.
Authored visuals and dedicated classroom question layouts interrupt a stretch. Review the
listed pages for activities on ordinary layouts, such as asking students to sketch an
experiment before you show the result. JSON output uses `text_runs_for_review` for these
lists of page numbers. See the [pedagogy guide](slide-specs/PEDAGOGY_GUIDE.md#choose-a-visual-that-does-work).

## Review Open Lecture Content image credits

Generate a standalone public credit page, public per-deck credits and a private placement audit
for the BIOL 301 lecture and writing masters.

The helper requires `markdown-it-py`. If it is missing, install it with
`source source_me.sh && python3 -m pip install markdown-it-py`; the rest of the development
dependencies are not required.

```bash
source source_me.sh && python3 devel/figure_credits.py -c biol301
```

The command reads [artwork_evidence.tsv](../biol301/artwork_evidence.tsv) and writes
`output/biol301_image_credits.html`. It also writes the Markdown files and private
`placement_audit.tsv` under `output/biol301_credits/`. With `--output DIR`, all reports go into
`DIR`, including `DIR/biol301_image_credits.html`. Optional approved academic lecture titles come
from [credit_titles.tsv](../biol301/credit_titles.tsv), with `stem` and `title` columns. Keep
private speaker and instructor material out of those titles. Review evidence before using the
public credits. Each evidence row records `sha256`, `asset`, `component`, `origin`, `creator`, `title`,
`source`, `license`, `changes`, `evidence`, and `action`. Match evidence to the exact asset bytes.
The current BIOL 301 scope includes 63 academic lecture masters under `biol301/LECT##/djot/`
and 10 numbered writing masters under `biol301/WRITING_ASSIGN/djot/`. Includes contribute
placements to their master reports. Announcement, archive, and chapter files receive no separate
report.
Record course authorship or the source and applicable license, note modifications, and support the
decision with source evidence. For changed artwork, record its new SHA-256 and review its current
source, license, and modifications. Keep production details for original course artwork in
`artwork_evidence.tsv`. Public credits retain change notices and attribution for external works and
Creative Commons components. For OpenStax Biology 2e, they include the short PDF notice and the
book's digital attribution link.
Follow [classroom image handling](CLASSROOM_SLIDE_FAIR_USE.md) and the active
[BIOL 301 Open Lecture Content plan](active_plans/workstreams/biol301_open_lecture_content.md).

The generated HTML and per-deck `.md` files are public attribution text. `placement_audit.tsv` is a
private review file with columns `record`, `deck`, `source_slide`,
`visible_slide`, `hidden`, `image_on_slide`, `source_djot`, `image_line`, `asset`, `sha256`,
`gif_fallback`, `status`, `reason`, `slot`, and `role`. It includes hidden placements for review;
the public credits omit hidden placements and images whose reviews are incomplete. Raw HTML is
disabled in the public page. Verify the public output before sharing. Audit
statuses such as `review`, `hold`, and `replace` need curator attention. Evidence rows with no
current placement or whose bytes changed also appear with `record=evidence` and `status=review`.
These review rows do not prevent report generation. Use only vetted public attribution fields.
Keep slide text, source metadata, local paths, and student identifiers in local records. Obtain
separate permission before publishing student-created work. If a master was renamed or removed,
move its stale generated `.md` report aside or choose a fresh output directory before regenerating.
Move an unsafe or unknown existing HTML file aside or choose an empty destination when that
unrecognized page already exists; normal rebuilds in the generated credit page's target path do not
need this step. For a disposable review, supply both paths explicitly.

Run `source source_me.sh && python3 tests/e2e/e2e_figure_credits.py` to check the real CLI's public
output for hidden placements, unresolved composite parts, and private source, recipe, and review
details.

```bash
source source_me.sh && python3 devel/figure_credits.py -c biol301 \
  --evidence _temp/review/artwork_evidence.tsv --output _temp/review/credits
```

## Build the table demonstration

The maintained [../exemplars/table_styles.djot](../exemplars/table_styles.djot) demonstrates the
ordinary default, all seven named treatments, scientific notation, local overrides, merges,
matrices, and related question/answer workspaces:

```bash
source source_me.sh && python3 deck_tools.py build exemplars/table_styles.djot --format all
```

Open `output/odp/table_styles.odp` for native table editing and `output/pdf/table_styles.pdf` for
the distribution copy. Agents must run this command through its repository script with
`sandbox_permissions="require_escalated"` because the build can invoke LibreOffice. See
[slide-specs/TABLE_AUTHORING_GUIDE.md](slide-specs/TABLE_AUTHORING_GUIDE.md) for authoring recipes.

## Convert an existing deck to Djot

Run this one-time migration separately from deck builds. The build accepts reviewed Djot as slide
source, and the source loader rejects ODP and PPTX files in deck includes.

```bash
# Report resolved source-slide visibility first.
source source_me.sh && python3 deck_tools.py visibility genetics/lecture.odp

# Create Djot source and an adjacent asset folder from one trusted ODP.
source source_me.sh && python3 deck_tools.py import genetics/lecture.odp \
  --output genetics/lecture.djot
```

Save a legacy PPTX as ODP in LibreOffice first. Use a trusted ODP and a new destination for the
Djot and asset directory. Review the generated Djot before including it in a build. Keep the
original presentation as migration evidence.

The ODP importer converts embedded StarView Metafiles (SVM) to PNG. Reference the converted PNG
in Djot. For third-party figures in local decks, follow [classroom image handling](CLASSROOM_SLIDE_FAIR_USE.md).

## Audit image shrinkage

Compare artwork in a source ODP and its corresponding Djot conversion:

```bash
source source_me.sh && python3 deck_tools.py image-audit \
  SOURCE.odp CONVERTED.djot --loss-threshold 30
```

Replace the placeholders with existing files. The audit requires matching authored slide count
and order; it compares identical artwork's displayed share of the slide and reports relative
area loss. Cropped, reconstructed, or transformed figures need manual correspondence review.
For a reorganized annual-source merge, use the topic map and the method in
[TALKING_POINT_DECK_RECIPE.md](TALKING_POINT_DECK_RECIPE.md#compare-figure-size).

## Practical helpers

For an offline inventory and optional YouTube searches, follow
[CLASSROOM_VIDEO_GUIDANCE.md](CLASSROOM_VIDEO_GUIDANCE.md). Have an agent identify gaps
and bring the instructor a shortlist before making slides. To review metadata and English
captions for a selected lead, use `source source_me.sh && python3 -m slide_lib.review_youtube_video VIDEO_ID`.

For instructor review, [build a clickable PDF](CLASSROOM_VIDEO_GUIDANCE.md#build-the-review-pdf)
with a visual index and a storyboard page for each excerpt. Review masters under
`prototype/video_reviews/` with matching JSON files stage the plain PDF under
`_temp/video_reviews/`. The finishing step writes the review to `output/pdf/`.

Generate a Djot fragment and saved thumbnail for one YouTube video:

```bash
source source_me.sh && python3 -m slide_lib.make_youtube_slide \
  --video WXPBoFDqNVk --output genetics/LECT07/djot/youtube_chi_squared_test.djot
```

Insert the fragment in its master deck with `=== include: youtube_chi_squared_test.djot`. The
tool fetches only metadata and a thumbnail; ordinary builds use the saved image offline.

Preview a weather or podcast announcement update. Add `--write` only after reviewing the printed
diff; preview is the default.

```bash
source source_me.sh && python3 -m slide_lib.refresh_weather genetics/LECT09
source source_me.sh && python3 -m slide_lib.refresh_podcast genetics/LECT07 --by-lecture-date
```

Both module commands accept lecture folders or `lect##a` Djot files. The weather helper fetches the
current Chicago NWS PNG graphics and saves quality-90 WebP snapshots at their original dimensions
in `shared/assets/weather_story/`, using names such as `20261201a.webp`. An unchanged graphic
reuses its filename on the same date, while new graphics take the next free letter. Each deck
keeps the complete caption and dated citation.
The podcast helper skips episodes marked special and uses publication time
to select the latest regular episode. Use `--by-lecture-date` to limit selection to episodes published
by each lecture date.

Podcast preview prints the selected shared fragment and master references. With `--write`, the helper
downloads and validates the thumbnail, writes
`shared/assets/stump_the_vibe_coder/<YouTube ID>.webp`, and creates
`shared/stump_the_vibe_coder/<YouTube ID>.djot` only when it is absent. It preserves an existing
curated fragment, then updates each selected master to use the explicit
`repo:shared/stump_the_vibe_coder/<YouTube ID>.djot` include. A legacy inlined managed podcast slide
can be converted during that update. Each master pins its historical episode choice. For Episode 39,
use its explicitly labeled `Project:` destination, Red Dead Cell Counter, rather than Plaque Attack.

### Advertise the next NILTC show

Preview the show from the [club schedule](https://niltc.org/upcoming-shows) for a selected
announcement deck. The refresh places the show at the end of General Announcements.

```bash
source source_me.sh && python3 -m slide_lib.refresh_niltc_show biotech/LECT13
```

Add `--write` to save the slide, then rebuild the deck. To use a specific show flyer from the
[club's Facebook page](https://www.facebook.com/NILTC/), save the image locally and pass
`--flyer path/to/flyer.jpg`. The automatic lookup checks public Facebook images for the venue and opening date. If Facebook
provides no match, the command reuses a saved flyer for that event or produces a text slide.
Subsequent deck builds use the saved slide and image offline. To add a venue-specific visitor
note, save its Djot paragraph in `shared/assets/niltc_shows/YYYY-MM-DD-venue-slug.txt`, using
the event key shown in the flyer filename.

### Regenerate two-gene tetrad figures

From the SVG Creative Tools root, rebuild the two-gene working tables from the bundled
problem data and ascus drawings:

```bash
source source_me.sh && python3 -m illustrations.genetics.tetrads.render_tetrad_tables \
  --output-dir _temp/tetrad_tables
```

The utility writes four two-gene SVGs to the chosen directory. Copy reviewed replacements into
`genetics/LECT09/djot/assets/lect09c-tetrad_worked_examples_bpw/` in the slide checkout.

## More authoring guidance

Use the authoritative slide specifications for
[slide-specs/COLOR_GUIDE.md](slide-specs/COLOR_GUIDE.md),
[slide-specs/VOICE_GUIDE.md](slide-specs/VOICE_GUIDE.md), and
[slide-specs/PEDAGOGY_GUIDE.md](slide-specs/PEDAGOGY_GUIDE.md). The
[slide-specs/AUTHORING_GUIDE.md](slide-specs/AUTHORING_GUIDE.md) overview retains layout,
typography, and source-evidence conventions.

Use [slide-specs/DJOT_SLIDE_SYNTAX.md](slide-specs/DJOT_SLIDE_SYNTAX.md) for layouts, slots,
tables, `@speaker-notes`, and chapter includes. Record deck provenance and design decisions in
[slide development notes](slide-specs/AUTHORING_GUIDE.md#slide-development-notes).
Use [SLIDE_CONVERSION_CHECKLIST.md](SLIDE_CONVERSION_CHECKLIST.md) while
converting a lecture and [slide-specs/ANNOUNCEMENT_DECK_GUIDE.md](slide-specs/ANNOUNCEMENT_DECK_GUIDE.md) for weekly
announcement decks. Use [TALKING_POINT_DECK_RECIPE.md](TALKING_POINT_DECK_RECIPE.md) to merge
annual student sources with expanded instructor material into an ordered study deck.
Put private course URLs in the ignored
[`course_links.local.yaml` setup](INSTALL.md#local-course-links), rather than tracked source.

## Known gaps

- [ ] Record attended LibreOffice Impress click-playback evidence before claiming native animation
  playback support.
