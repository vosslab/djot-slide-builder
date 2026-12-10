# Design decisions

<!-- VENDORED HEADER: START -->
Record each durable decision about how this code and repository are shaped, once it is settled, with
the reasoning a later reader needs. Guidance Neil Voss states belongs in
[HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md), dated history in `docs/CHANGELOG.md`, open discussion in
`docs/active_plans/decisions/`. [PROPAGATED HEADER - ENTRIES BELOW ARE YOURS]
<!-- VENDORED HEADER: END -->

### Open prompts own their emphasis

**Decision.** Use the `prompt` layout's required question and examples slots for icebreakers and
open discussions. Render the question prominently in Red Dark on white and its supporting
paragraphs and lists in dark gray on an ultra light course-color rounded card. Keep both visible
by default and brief participation cues with the examples.

**Why.** A reusable layout preserves the question/examples hierarchy while authors write plain text.

**Consequence.** The shared validator and direct compiler require a nonempty question and examples.
The prompt catalog stores complete slot fragments; weekly selection varies recent premises and
example answers.

**Owner.** [slide-specs/QUESTION_LAYOUTS.md](slide-specs/QUESTION_LAYOUTS.md#open-prompts-and-icebreakers)
and [../slide_lib/layout_builders.py](../slide_lib/layout_builders.py).

### Focused importer and measurement modules

**Decision.** Separate source regions, table planning, ODP media validation, ODF table extraction,
emission flow, mixed-content measurement, and source-fact inspection into their own modules.
Separate document geometry and page extraction, figure and multiple-choice recognition, emitted
topology, font-size selection, and table measurement from pipeline orchestration as well.

**Why.** These responsibilities change independently and made four pipeline modules approach
the source-size limit. Moving cohesive groups keeps their algorithms and validation intact.
Responsibilities, rather than proximity to the advisory limit, determine the split so later
features have a clear owner and room to grow.

**Consequence.** Callers import each symbol from its owning module. Pipeline orchestration stays
in the reader, planner, emitter, and text-measurement modules.

**Owner.** [CODE_ARCHITECTURE.md](CODE_ARCHITECTURE.md) and the `slide_lib` modules it identifies.

### Homework practice in Lecture 10

**Decision.** Keep Lecture 10 focused on chromosome disorders. Use saved Topic 09 examples for
band order, simple karyotype notation, and polyploid counts; add chromosome-shape matching from
the homework term set. Present questions before worked answers. Leave deletion mapping and
translocation segregation for Lecture 11, as the instructor clarified.

**Why.** Students need to connect chromosome pictures and notation with the homework. Replacing
repeated explanation creates room for practice without removing the disease and research stories.

**Consequence.** Store fixed question records locally; normal builds need no generator checkout.
Distinguish schematic band labels from real cytobands, and explain the homework's notation where
it differs from the convention used in class. Teach nondisjunction before testing. Keep detailed
reference material and discussion links, and distinguish a segregation model from live-birth risk.
Repair original figure labels and preserve image proportions. Image-bearing source SVGs remain
ignored; they do not use the reviewed-original-drawing suffix or new tracking exceptions.

**Owner.** [LECT10_REVIEW.md](../genetics/LECT10/djot/LECT10_REVIEW.md) and
[LECT10_SOURCE_MAP.md](../genetics/LECT10/djot/LECT10_SOURCE_MAP.md).

### Manual weather story snapshots

**Decision.** Fetch every published NWS Chicago weather-story tab's PNG, save it as quality-90
WebP at its original dimensions, and capture the complete description in its own `big-image`
slide immediately before the icebreaker (updated November 10, 2026). Preview by default; save explicitly.
Use the description as native caption text. Put attribution, retrieval date, and source URL in
the separate `@citation` footer, as requested by the instructor.

**Why.** The forecasters choose a useful conversation starter. A local snapshot preserves that
choice for the lecture and keeps normal builds offline. The story's image filename can change.

**Consequence.** Store immutable WebP snapshots in `shared/assets/weather_story/` and replace the
managed weather slides. Name each new graphic by Chicago retrieval date and the next free letter,
such as `20261201a.webp`. Reuse identical graphics saved for that date. Validate matching tab
titles/panels, official HTTPS URLs, images, and every
insertion point before writing. Long captions may grow down into the unused lower margin,
with image geometry fixed and citation clearance preserved. Keep existing font fitting and
accept roughly 15 pt for this use. Include all published tabs; historical forecast lookup remains outside this workflow.
Downloaded text stays literal Djot; URL admission and redirect validation apply ASVS 2.2.1/1.2.2.
Validate PNG input before WebP encoding (ASVS 5.2.2), completing conversion before saving any deck.
Native caption text sits in a wrapping text frame; its rounded panel is master decoration.
Text directly inside the rectangle ran off-page in LibreOffice despite measured wrapping.

**Owner.** [refresh_weather.py](../launchers/refresh_weather.py),
[layout_specialty_builders.py](../slide_lib/layout_specialty_builders.py), and [USAGE.md](USAGE.md).

### Twin spots lead 09C

**Decision.** Restore the linked-gene crossover to body-cell crossover to twin-spot sequence.
Show the original chromosome and fly figures immediately after the introduction. Explain patch
growth before naming loss of heterozygosity; keep cancer and research as extensions. Move the
short repair explanation near the end and use plain language throughout.

**Why.** Starting with repair changed the instructor's story and could make a natural, uncommon
event sound as though it required laboratory damage. DNA breaks can arise naturally, and repair
can lead to an exchange. A DNA break and the exchange that can follow are different steps.

**Consequence.** Retain the 13 existing slides, every figure, all five researched additions, both segregation
outcomes, and the two-copy distinction. Replace acronym-led headings with concrete descriptions.
Keep detailed repair qualifications in teaching notes and the source ledger. Update current page
ownership; earlier section/research verification remains a dated snapshot.
Add four conceptual dividers at the instructor's request, bringing 09C to 17 pages. Mark the
twin-spot mechanism, genotype change, cell-growth experiment, and repair explanation without
reordering or rewriting the existing slides. Add the approved simple twin-spot prediction and
worked answer after the fly illustration, bringing 09C to 19 pages. Specify the exchange and
chromosome-separation pattern; keep optional harder extensions in the research report.

**Owner.** [lect09c-mitotic_crossover.djot](../genetics/LECT09/djot/lect09c-mitotic_crossover.djot)
and [LECT09C_RESEARCH.md](../genetics/LECT09/djot/LECT09C_RESEARCH.md).

### Conceptual dividers in Lecture 09

**Decision.** Add section and subsection slides at changes in the teaching task, using roughly
one divider per ten slides as a pacing guide. Use the existing section and subsection
layouts in the Genetics course hue.

**Why.** Long worked examples need visible transitions between identifying evidence, calculating,
and interpreting results. A useful boundary matters more than exact spacing.

**Consequence.** Add 14 dividers across 09B-H, retaining 09D's existing two. Preserve every
existing slide, its order, figures, colors, notes, equations, and fixed problem data. Update current
page maps and exports; dated review reports retain their earlier page numbers. No new layout,
automatic insertion, or permanent slide-count test is needed.

**Owner.** Lecture 09 sources and
[LECT09_SECTIONS_REVIEW.md](../genetics/LECT09/djot/LECT09_SECTIONS_REVIEW.md).

### Hand off finished movie slides and QR codes

**Decision.** Generate every new film-profile slide in `~/nsh/SLIDES/movie-slide-maker` and every
new QR code in `~/nsh/qr-code-generator`. Include the generated Djot beside its poster and use
the finished QR image as a slide asset.

**Why.** Each tool owns its input, generation, and validation. The lecture build assembles the
finished assets with the course's announcements and content.

**Consequence.** Generate film summaries, posters, and ratings through Movie Slide Maker. Use
Djot for the surrounding watch-party logistics, discussion prompts, and voting instructions.

**Owner.** [Movie Slide Maker pages](slide-specs/DJOT_SLIDE_SYNTAX.md#movie-slide-maker-pages)
and the QR Code Generator repository.

### Keep presentations out of deck includes

**Decision.** Djot builds assemble authored Djot and its supported assets. Use the
[legacy conversion workflow](USAGE.md#convert-an-existing-deck-to-djot) to turn existing
presentation pages into Djot before reuse.

**Why.** Editable Djot keeps the text, layout, and asset dependencies reviewable in the source tree.

**Consequence.** Builds reject ODP and PPTX as slide inputs. The compiler lays out each native
slide with the deck's course theme and writes the presentation as an output.

**Owner.** [Djot slide syntax](slide-specs/DJOT_SLIDE_SYNTAX.md) and the Djot source loader.

### Hand off finished SVG artwork

**Decision.** Author and regenerate scientific SVGs in
[SVG Creative Tools](https://github.com/vosslab/svg-creative-tools). Copy the finished files
into this repository at the asset paths used by the decks.

**Why.** A complete, self-contained SVG can be reviewed, versioned, and built into slides
with the Djot source that references it.

**Consequence.** A deck build reads the local SVG. The slide builder owns validation, placement,
equation rendering, and conversion of imported media.

**Owner.** [slide-specs/SVG_DIAGRAMS.md](slide-specs/SVG_DIAGRAMS.md) and
[SVG Creative Tools usage](https://github.com/vosslab/svg-creative-tools/blob/main/docs/USAGE.md).

### Distinguish drawings from SVG image wrappers

**Decision.** Track reviewed SVG assets by filename suffix. Use `.drawn.svg` for image-free
drawings and `.image.svg` for figures with embedded images. Git ignores ordinary `.svg` files.

**Why.** A filename shows which figures are ready to track without a per-file ignore entry.
Review provenance and redistribution rights before choosing a tracked suffix.

**Consequence.** Lint and builds validate both suffixes as static, self-contained SVGs.
The shared validator rejects `image` and `feImage` elements anywhere in `.drawn.svg`
(ASVS 2.2.1). The reviewed image-containing figures formerly listed as exact-file exceptions
use `.image.svg`.

**Owner.** [.gitignore](../.gitignore), [svg_images.py](../slide_lib/svg_images.py),
and [slide-specs/SVG_DIAGRAMS.md](slide-specs/SVG_DIAGRAMS.md).

### Current ordered-ascus artwork in 09H

**Decision.** Recapture the generator's updated ascus drawings for the five existing teaching
figures. Add a definitions slide after the objectives for spore/ascospore, ascus, FDS, and SDS.

**Why.** The updated spore shapes, shading, and ascus outline should match the homework.
Defining the sac as well as its spores gives the segregation terms a clear starting point.

**Consequence.** Keep all six fixed patterns and counts, the static question/answer sequence,
and every calculation. Center naturally scaled artwork in the existing rows and measure the
four pair brackets against the new spore bounds. Terms use the existing blue FDS/orange SDS
colors. Record the current working-tree source/function hashes separately from the original
numeric-problem revision. The deck grows from 27 to 28 slides; later pages shift by one.

**Owner.** Lecture 09H and
[ordered_problem_data.json](../genetics/LECT09/djot/assets/lect09c-tetrad_worked_examples_bpw/ordered_problem_data.json).

### Pairwise focus and parental reference in 09G

**Decision.** Add static gray covers over the unused gene in each pair's question/answer
table. Keep Set 6 outlined in PD gold, emphasize its 702 contribution in the native summaries,
and show a complete page of the instructor-edited handout beside the activity instructions.

**Why.** Students need to focus on two loci while retaining the homework table's appearance.
Set 6 contains only the original parental genotypes, so it stays PD for every pair; frequency
does not determine classification. A page preview connects the activity to the actual handout.

**Consequence.** Retain the original embedded table bytes, all counts, earlier classifications,
and an uncovered final reference. Use measured allele-cell bounds for covers. The source
handout remains unchanged; page 2 previews its three-gene problems without cropping or stretching.
Change the shared roadmap reminder to focus on one pair, updating F's two uses as well.
Use the existing one-plus-two-panel layout for G11-15, G20-24, and G29-33: explanations occupy
the top-right slot, and native distance tables share a table group in the bottom-right slot.
Move each linkage conclusion below its left-hand count summary to keep the right-hand sums
readable; show those sums as separate paragraphs so bullet indentation cannot force a wrap
into the table below. Frame G39's unchanged handout capture with an unfilled gray SVG rectangle;
keep this reviewed image-bearing wrapper distinct from `.drawn.svg` assets.

**Owner.** Lecture 09G, the local unordered roadmap, and
[three_gene_homework_sources.json](../genetics/LECT09/djot/assets/lect09c-tetrad_worked_examples_bpw/three_gene_homework_sources.json).

### Consistent tetrad classes across E/F/G

**Decision.** Use a static question/large-answer pair in E and preserve existing question/answer
sequences in F/G. Match class colors across terms, figures, tables, formulas, and substituted counts.

**Why.** Small labels and black substitutions obscure connections students need for homework.
Imported per-glyph coordinates also produced poor spacing after font substitution.

**Consequence.** Reuse the generator's ascus geometry beside the original chromosome mechanisms;
retain the A/B-to-plus key. Normalize imported labels to natural text shaping. Enlarge table
class labels without altering genotype data, cumulative answers, arithmetic, or map results.
Restore original bitmap proportions. Use ordinary layouts for already-taught recaps and the
later unlinked TT slide, preserving reference treatment for additional material.
No shared layout or equation renderer changes.

**Owner.** Lecture 09 E/F/G sources, local figures,
[render_tetrad_tables.py](https://github.com/vosslab/svg-creative-tools/blob/main/illustrations/genetics/tetrads/render_tetrad_tables.py), and
[LECT09EFG_REVIEW.md](../genetics/LECT09/djot/LECT09EFG_REVIEW.md).

### Undistorted 09D mating and asci

**Decision.** Preserve 09D's original prose across the approved meiosis split, add two section
dividers, and show one enlarged mating stage per slide using the original bitmap proportions.

**Why.** Imported figure matrices stretched the artwork horizontally; cumulative figures made
the later states too small. Homework-matched asci connect the vocabulary to the upcoming problems.

**Consequence.** Reuse original image bytes, reposition live labels, and retain all unique stages
across D9-11. Reuse an actual three-gene homework ascus on D6/D14, preserving all loci and
explaining symbols, schematic colors, and unordered positions. Keep figure provenance local.
The deck has 17 pages; ordinary builds use saved SVGs without importing the generator.

**Owner.** `genetics/LECT09/djot/lect09d-yeast_unordered_tetrads.djot`, its figures,
and `assets/lect09_tetrad_concepts/lect09d_figure_sources.json`.

### Research-backed 09C mitotic crossover

**Decision.** Add five steps connecting DNA repair to LOH, clonal patches, an RB1 second hit,
and twin-spot experiments. Retain both original fly illustrations and keep the deck at twelve pages.

**Why.** LOH links the existing allele/phenotype examples to a cellular mechanism and gives
students useful applications. Primary papers support each addition; technical pathway catalogs
would add detail without helping this short conceptual introduction.

**Consequence.** Clarify repair timing and the context-dependent frequency of crossovers.
Use three original, static SVG diagrams with large allele labels, preserve both segregation
outcomes in the retained figure, and keep prose/tables/DOI citations native. Scope the SVG
ignore exception to these authored source assets. Save the evidence and scientific assumptions
in the lecture-local research report and ledger.

**Owner.** `genetics/LECT09/djot/lect09c-mitotic_crossover.djot`, its adjacent mitotic-crossover
assets, and [LECT09C_RESEARCH.md](../genetics/LECT09/djot/LECT09C_RESEARCH.md).

### Homework-matched 09B interference

**Decision.** Use two frozen numeric-bank items as 09B's worked examples, with native
homework-shaped tables and a locally included five-step roadmap.

**Why.** Students need to recognize their homework and understand each equation's quantities,
including the difference between a fractional expectation, observed count, coincidence, and interference.

**Consequence.** Save each bank item/HTML/data/hashes; build offline from authored Djot. Remove
the three old reference problems at the instructor's request. Contrast 20% and 75% interference,
including the distinction between coincidence and interference. Keep outside-pair recombination
distinct from adjacent-interval sums and preserve the corrected chromatin explanations.
Lecture-only chapter/roadmap files belong beside the master; no new dependency folder or
problem-to-slide framework is required.

**Owner.** `genetics/LECT09/djot/lect09b-crossover_interference.djot`, its worked chapters,
`interference_steps.djot`, saved data, and the Lecture 09 source map/review.


### Genetics 09 Tetrad Topic Sequence

**Decision.** Keep 09B interference and use six independent C-H masters: mitotic crossover,
yeast/asci, crossover classes and map distance, two-gene mapping, three-gene mapping, and
ordered tetrads/centromeres. Retire both mixed masters as pre-split source records.

**Why.** The introduction and worked master repeated classifications, unordered derivation,
and ordered-tetrad explanations. One home for each explanation keeps the small teaching
steps while making each topic easier to teach and locate for homework.

**Consequence.** 09E owns the count-based bridge from recombinant spores to DCO = 4NPD,
SCO = TT - 2NPD, and the corrected numerator. Preserve NCO and the mean-crossover identity
as normalized references. 09F and 09G apply the method without repeating its full derivation.
Keep all fixed datasets and results; the 10/15/24 cM estimates retain their pairwise meaning
while adjacent intervals sum to 25 cM. Ordered tetrads use a distinct four-step roadmap and
the 150 SDS/500 asci example, last in the sequence.

Reuse the actual homework table in 09G: all three genes stay visible in four spore boxes,
with A-B/A-C/B-C columns filled cumulatively. Four fixed SVG states share a quality-90,
3x capture of the original generated table and live class labels. Show it large during
classification; use native classified-count summaries for arithmetic. Two-gene and ordered
asci retain their approved art. Save the generator HTML and provenance; ordinary builds are
offline and do not import BPW or invoke Chromium. The existing two-gene utility is unchanged.

Recover nine figure regions from the original lecture PDF, keeping positioned labels and
leaders as SVG text/paths around source bitmap artwork. Use whitespace-free xlink data URIs,
quality-90 WebP, and a simple figure clip for LibreOffice. Keep asset directories stable,
original presentations unchanged, and all previous-slide actions in the source map.

Keep the ordered/unordered roadmaps in `genetics/LECT09/djot/` and use local includes.
Their repetition within one lecture does not make them evergreen content.

**Owner.** The C-H masters under `genetics/LECT09/djot/`, their included chapters,
the lecture-local ordered/unordered roadmaps, and `LECT09_SOURCE_MAP.md`.

### Explicit slide replacement marker

**Decision.** Accept one exact `@replaceme` line as slide metadata before content. Compile it
as an editable foreground warning with large red text and white backing for every layout.
New ODP imports emit the marker whenever the slide has review reasons.

**Why.** Import compromises and unfinished slides need an obvious human-review cue in the
source and rendered artifacts. A foreground object works across images and red section surfaces.

**Consequence.** Existing content, notes, visibility, and reveals remain intact. Removing the
marker clears the watermark on rebuild. Validation and capacity still inspect the marked slide.
Code examples and note text cannot enable it; detailed import reasons stay in the import report.

**Owner.** [slide-specs/DJOT_SLIDE_SYNTAX.md](slide-specs/DJOT_SLIDE_SYNTAX.md#slides-needing-replacement),
`slide_lib/djot_parser.py`, `slide_lib/layout_engine.py`, `slide_lib/layout_specialty_builders.py`,
and `slide_lib/importers/djot_emitter.py`.

### Lecture 05D teaching revision

**Decision.** Keep Lecture 05D v2 as a separate Djot deck. Use native text and tables for its
textbook-derived questions, manual question-answer slide sequences, and notes on every slide.

**Why.** The instructor requested a reviewable alternative preserving the hard opener,
addition-rule misconception, and callbacks while improving readability and participation.

**Consequence.** The original remains available; folder builds include both versions. V2 ends on
its requested summary and resolves the opening problem before introducing conditional inheritance.

**Owner.** [LECT05D_V2_REVIEW.md](../genetics/LECT05/djot/LECT05D_V2_REVIEW.md) and
[lect05d-v2-probability_concepts.djot](../genetics/LECT05/djot/lect05d-v2-probability_concepts.djot).

### Authored instructor notes

**Decision.** Every layout accepts one optional `@speaker-notes` region. It ends at the next named slot,
slide directive, or EOF. Store each plain-text line in the existing native speaker-note model,
preserve internal blank lines, and decode complete character references once.

**Why.** Instructor reminders belong to the slide but have no visible layout destination. The
existing ODP writer already owns native notes. The directive names their role explicitly.

**Consequence.** Required visible slots remain required. Notes survive in the editable ODP and
are excluded from ordinary PDF export through explicit LibreOffice filter settings. Formatting
and action-like text stay literal. Existing import reports continue to retain imported notes;
automatic note emission during ODP import is outside this authoring change.
The deck directory's `SLIDE_DEVELOPMENT_NOTES.md` holds provenance and authoring rationale.

**Owner.** `slide_lib/djot_parser.py`, `slide_lib/odp_export.py`, `slide_lib/libreoffice.py`, and
[slide-specs/DJOT_SLIDE_SYNTAX.md](slide-specs/DJOT_SLIDE_SYNTAX.md#instructor-notes).

### Wide legacy table teaching figures

**Decision.** For imported legacy tables that need progressive highlighting or are too wide for a
readable native table, author the states as local HTML tables and render them once as lossless
200-DPI component PNGs. Use those figures in an explicit `one-panel` or `big-image` slide while
keeping the ordinary presentation build independent of HTML, CSS, and browser tooling.

**Why.** The Lecture 04G Punnett-square sequence and Lecture 04I seven-gene worksheet were
instructional table figures, not ordinary prose tables. Compressing them into six-panel or mixed
text flow layouts made the teaching sequence unreadable, while one large figure per step preserves
the progressive construction and phenotype cues.

**Consequence.** The generated HTML provenance and PNG figures live beside their canonical Djot
sources under the lecture asset folders. `genetics/LECT04/djot/render_tables.py` can regenerate
the figures, but normal ODP/PDF builds consume only the checked-in PNG component images.

**Owner.** `genetics/LECT04/djot/render_tables.py` and the Lecture 04 Djot asset directories.

### Recurring recording visual

**Decision.** Use one clean, locally authored recording card in the shared classroom Zoom deck.
Fall 2026 Genetics meets in person and omits the classroom Zoom deck.

**Why.** The Biotechnology reference's recording image was itself the Shutterstock-watermarked
asset that had been propagated into Genetics 02A, 03A, and 04A. A simple original card preserves
the recording cue without reproducing an unlicensed or distracting mark.

**Consequence.** The global evergreen Zoom group contains the shared recording SVG, meeting
etiquette, and name instructions. The course's evergreen Class Zoom slide comes before it.
Office hours stay in instructor contact.

**Owner.** [../evergreen/zoom_guidance.djot](../evergreen/zoom_guidance.djot) and
[../evergreen/assets/rec_reminder_image.svg](../evergreen/assets/rec_reminder_image.svg).

### Lecture-organized Genetics source tree

**Decision.** Organize the Genetics corpus by lecture. Each `genetics/LECT##/` directory contains
`djot/` for canonical Djot sources and adjacent imported assets, plus `old/` for original ODP/PDF/ODS
evidence. The shared master theme remains at `genetics/xlect99-template_2023.otp`, and the existing
recursive folder build command is the lecture selector.

**Why.** The lecture is the useful unit for authoring, review, source comparison, and classroom
delivery. Keeping original evidence beside its corresponding canonical source makes provenance
clear without requiring the build command to know about two top-level corpora.

**Consequence.** `./build_slides.sh genetics/LECT04/` builds only Lecture 04, while
`./build_slides.sh genetics/` still builds the complete Genetics corpus. Folder discovery continues
to select `.djot` files recursively and ignores the `old/` evidence because it contains no Djot
sources.

**Owner.** `genetics/`, `build_slides.sh`, and `slide_lib/native_export.py`.

### Lecture-organized Biotechnology source tree

**Decision.** Organize Biotechnology by lecture using the Genetics directory pattern. Each
`biotech/LECT##/` contains canonical Djot and its local assets in `djot/`, and original ODP, PDF,
and teaching-source evidence in `old/`.

**Why.** The lecture is the working unit for source review, authoring, and building. Keeping source
material beside the corresponding lecture makes the Biotechnology corpus follow the established
Genetics workflow.

**Consequence.** `./build_slides.sh biotech/LECT04/` selects Lecture 04, and `./build_slides.sh
biotech/` selects the complete Biotechnology corpus. Djot references remain local to each
lecture's `djot/` directory.

**Owner.** `biotech/` and `build_slides.sh`.

### Biotechnology protein Set #3 chapter decks

**Decision.** Keep all 146 pages from the instructor's Set #3 ODP across the chapter decks, including
its six hidden quiz answers. Convert the instructor's two on-click quiz sets and antibody-recognition
reveal into sequential visible question-and-answer slides, while retaining the six source answer
pages as hidden ODP slides.
Add all 30 protein topics as expanded study notes, with at least four slides per topic. Treat 04C
as a study resource, so presentation guidance about the instructor doing the talking does not fully
apply. Keep the text scannable while retaining explanations that help students study. Give every
slide at least one relevant local image and use several when they help explain the material. Let
source coverage and content determine the slide count; set no target or ceiling. Keep student names
and presenter identities out of canonical slides. Split the material into 04C Chapter 9: Proteomics,
04D Chapter 10: Recombinant Proteins, 04E Structural Biology (the added chapter outside the book),
and 04F Chapter 11: Protein Engineering. Keep each instructor chapter with its corresponding study
topics and retain the six hidden quiz answers in 04C. Give each standalone deck a relevant cover and
the dedicated `theend` closer.

**Why.** The instructor deck has good content but is incomplete, and the current student
presentations are incomplete too. Combining them preserves the instructor material while extending
coverage to all 30 protein topics; student figures add relevant visuals.

**Consequence.** The 30 topics are assigned by chapter: 1-13 in 04C, 14-20 in 04D, 21-24 in the
added 04E structural-biology deck, and 25-30 in 04F. The decks contain 214, 81, 31, and 66 slides,
respectively (392 total, including six hidden quiz-answer pages in 04C). All 146 instructor source
pages remain represented across 04C, 04D, and 04F. The hidden answer pages stay in the editable ODP
and are omitted from the classroom PDF. Instructor and student figures remain local with source-page
provenance; original source files remain under `biotech/LECT04/old/`.

**Owner.** `biotech/LECT04/djot/` and `biotech/LECT04/old/`.

### Biotechnology announcement workflow

**Decision.** Build a new lecture's announcements from the current-year preceding lecture and the
matching next lecture from the previous year. Use current course, instructor, and schedule sources
for policies, dates, links, contact information, office hours, and assignment or exam timing. Use
the prior-year matching lecture for recurring topics, agendas, readings, homework, activities, and
review questions. Use the numbered Veridian Dynamics filenames for the episode number and title,
while keeping its announcement image unchanged. Show talking marks as a big-image slide and leave
their spreadsheet out for instructor paste-in.

**Why.** The merge keeps current details accurate while carrying forward useful weekly material.
The instructor supplies the talking-marks spreadsheet directly in the editable ODP.

**Consequence.** The 2026 Biotechnology Lecture 04A deck uses Video #4, "Diversity Good for Us," and
retains the original Veridian image. Its talking-marks page is a large image, with no spreadsheet
embedded in the canonical Djot.

**Owner.** `biotech/LECT04/djot/lect04a-2026_biotech_announcements.djot` and the course sources in
`biotech/LECT04/old/`.

### Biotechnology Lecture 04B project archive

**Decision.** Keep all 42 archived individual-project slides after the eight current Fall 2026
slides in the Djot source and emit the archived pages as native hidden ODP slides.

**Why.** The complete project archive remains editable while only the current assignment appears in
classroom playback.

**Consequence.** The ODP contains 50 physical slides, 42 hidden; the classroom PDF contains the
eight visible Fall 2026 slides.

**Owner.** `biotech/LECT04/djot/lect04b-individual_project.djot` and its source material in
`biotech/LECT04/old/`.

### Genetics Lecture 04B character and trait quiz

**Decision.** Put the character and trait lists in two upper panels, then place the question and
answer choices together in a lower panel.

**Why.** Students need to compare the paired terms while reading the quiz prompt and choices.

**Consequence.** The slide uses a two-over-one panel composition rather than a text-only quiz layout.

**Owner.** `genetics/LECT04/djot/lect04b-mendel_history.djot`.

### Genetics Lecture 04C principle sequence

**Decision.** Highlight the principle being introduced next and gray the other principles on the
repeated overview slides. Use a lower-weight `subsection` slide for the open-ended principle prompt,
and keep allele definitions and genotype examples in left and right panels.

**Why.** The repeated highlights show the lesson's progression, while the prompt and paired
definitions/examples need distinct hierarchy and regions.

**Consequence.** The source sequence uses the existing `subsection` and `two-panels` layouts.

**Owner.** `genetics/LECT04/djot/lect04c-two_principles.djot`.

### Biotechnology Lecture 03 source merge

**Decision.** The canonical Biotechnology Lecture 03C Djot deck has a section slide, a canonical
student-question slide, and two short answer slides for each of the 25 current talking points.
Chapter dividers retain the curriculum sequence. Historical instructor and student sources
establish coverage, but student claims and identities are not published.

**Why.** The historical source collection is incomplete and includes unreliable student answers;
no individual instructor or student deck is authoritative. Together, the sources corroborate
coverage but do not certify factual claims.

**Consequence.** The merged Djot deck is the sole editable source for Lecture 03C. It provides a
105-slide classroom-ready 25-topic sequence without presenting unverified student work as course
content. The old ODP supplies relevant historical figures only; the Fall 2025 PPTX corroborates
complete topic coverage and supplies selected newer visuals.

**Owner.** `biotech/LECT03/djot/lect03c-talking_points_set_2.djot`.

### Lecture 03B section-divider hierarchy

**Decision.** Lecture 03B section dividers use `#` for the topic and `##` for its current Fall
2026 date or deadline.

**Why.** The legacy deck separated deadline text into an independently positioned visual object,
which produced visibly awkward spacing after conversion.

**Consequence.** Each generated divider has an intentional centered heading/subtitle hierarchy,
with no red-on-red dates or legacy midnight cutoff fragments.

**Owner.** `biotech/LECT03/djot/lect03b-individual_project.djot`.

### Chapter and topic divider hierarchy

**Decision.** Follow the instructor's November 10 section-header appearance reference and retain
editable slide text. Decorative shapes are an implementation choice; the current exporter uses
native master shapes and slide-owned text. `section` uses dark color, white text, and a rounded frame.
`subsection` uses an extra-light full-width center band with medium top/bottom and black text.
`subsubsection` uses a dark rectangular center with light edges and white text. Course palettes
provide `dark_color`, `medium_color`, `light_color`, and `ultra_light_color`; ordinary accents
remain separate. Ultra light uses 90% HSL lightness while retaining the course accent's hue
and saturation. Cover cards use ultra light, the top gradient starts at medium, and THE END
uses ultra light type on dark color.

**Why.** A shared transition treatment flattened the teaching hierarchy between chapters and their
individual talking points.

**Consequence.** All three dividers retain distinct layouts with editable text. The four course
palettes preserve the accent hue/saturation within 8-bit rounding. Every adjacent step from
black through dark, medium, and light to white exceeds 2:1, aiming near `21**(1/4)` (2.14:1).
Ultra light lies between light and white. All divider, closer, and prompt text pairs meet the
5.5:1 house target. The supplied reference's guessed colors serve as role illustrations.

**Owner.** `slide_lib/layout_specialty_builders.py`, `slide_lib/odp_export.py`,
`slide_lib/layout_primitives.py`, and `slide_lib/presentation_theme.py`.

### Questions to ponder and icebreakers

**Decision.** Use `question-ask` sparingly for one prominent centered question, like Genetics
Lecture 04H slide 5 and Lecture 06D slide 43. Its ultra light hexagon, dark corners, and dark red
text follow the instructor's section-header appearance reference. Icebreakers use the separate
`prompt` layout: a colored prompt with required dark supporting examples on a pale rounded card.
Keep text editable in both layouts.

**Why.** A question-to-ponder card creates an occasional pause in the lesson. An icebreaker
introduces a participation activity with examples and suggestions.

**Consequence.** Author question cards with one H1 heading and icebreakers with `@prompt` and
`@examples`. Apply the question-card layout at the instructor's identified examples and existing
Lecture 10 question-only dividers; preserve their wording and position.

**Owner.** `slide_lib/layout_registry.py`, `slide_lib/layout_specialty_builders.py`,
`slide_lib/layout_builders.py`, and `slide_lib/layout_validation.py`.

The native-ODP decision below supersedes earlier decisions that describe a maintained PPTX reader,
writer, animation adapter, temporary conversion, or sibling artifact. Current operation builds one
editable ODP from Djot and asks LibreOffice to make every classroom and review PDF from that ODP.
The desktop GUI may remain open during headless conversion. Import reads bounded ODP; a legacy PPTX
is first saved as ODP in LibreOffice. The active catalog has twelve LibreOffice layouts plus the
project-owned `multiple-choice`, `gallery`, and `big-image` layouts, and native reveals use ODF/SMIL.
Earlier references remain dated design history.

### Sequential LibreOffice PDF conversion

**Decision.** Resolve `soffice` and invoke it once per generated ODP in source order with direct
`subprocess.run` arguments: `--headless`, `--norestore`, `--convert-to`, the Impress PDF filter,
`--outdir`, and the ODP path. The desktop GUI may remain open during conversion. Wait two seconds
between successful conversions and require each expected PDF before continuing. `native_export`
stages the complete PDF set and publishes only after every conversion succeeds.

**Why.** This is the established author workflow in `~/nsh/junk-drawer/makePDFSlides.sh`. The
private-profile, one-process batch, process-group, and timeout-cleanup experiment added failure
states and triggered a LibreOffice recovery prompt without solving a demonstrated classroom need.

**Consequence.** Numeric quality and DPI are export defaults, not gates. The build does not control
the desktop GUI and does not require it to close. No AppleScript, private `UserInstallation`,
`Popen`, process killing, or conversion timeout policy belongs in the build path.

**Owner.** `slide_lib/libreoffice.py` and `slide_lib/native_export.py`.

### Explicit podcast announcement refresh

**Decision.** `refresh_podcast.py` reads the public playlist Atom feed on demand, selects the
newest eligible episode in its recent entries, and places an explicit
`repo:shared/stump_the_vibe_coder/<YouTube ID>.djot` include after the selected deck's unique
YouTube channel slide. Preview prints the selected shared and master references. With `--write`, it
saves the thumbnail as `shared/assets/stump_the_vibe_coder/<YouTube ID>.webp`, creates the shared
editable fragment only when absent, and then updates the selected masters.

**Why.** One dated shared fragment supports multiple courses while keeping ordinary builds
reproducible and historical lecture choices pinned.

**Consequence.** No API credentials or build-time network lookup are needed. The feed is a
recent-entry view, not a complete playlist history. Existing curated shared fragments remain intact;
an old inlined managed slide can migrate to its shared include during refresh. Full-size thumbnails
fall back to standard thumbnails only when YouTube returns HTTP 404. Episode 39 uses the destination
explicitly labeled `Project:`, Red Dead Cell Counter.

**Owner.** `slide_lib/refresh_podcast.py`, [../shared/README.md](../shared/README.md), and
[USAGE.md](USAGE.md).

## Related decision records

- [NATIVE_PRESENTATION_DECISIONS.md](NATIVE_PRESENTATION_DECISIONS.md) records native model,
  typography, layout, and export decisions.
- [SOURCE_PIPELINE_DECISIONS.md](SOURCE_PIPELINE_DECISIONS.md) records import, source,
  table, and capacity decisions.

## Local course URL resolution

Resolve explicit `{{course_url:key}}` references at the parser boundary using the resolved
course theme and ignored root YAML for private Discord and Zoom URLs. Public URLs, including
YouTube, remain in tracked sources. Preserve line numbers and native hyperlink parsing.
Load only when a reference exists; fail on missing keys rather than silently displaying a
Blackboard placeholder. Shared office hours and Biotechnology course Zoom are separate keys,
initially populated from the same meeting URL in the original Biotechnology ODPs. Existing
QR artwork is preserved. No source rewriting or network lookup occurs during builds.

## Mandatory URL typography

Recognize visible URL text independently of its destination. Use the condensed face and
start two points below surrounding text, with an independent 12 pt floor. Shared measurement
first fits the remaining line width; if that cannot fit at the floor, move the intact URL to
a new line and fit the full text width. Store the chosen size on the resolved run so ODP output
uses exactly the measured size. Keep complete display text and link destinations, including
URL labels inside explicit links and code spans. Human-readable link labels keep their ordinary
typography. The audit reports addresses still wider than the region at 12 pt; LibreOffice may
wrap these exceptional addresses. Ordinary paragraph sizing retains its own readability floor.

### Recovered LECT07C formula outlines

**Decision.** Use outlined SVG crops from the original PDF for recovered LECT07C formulas
with font-dependent spacing errors. Keep source slide and crop coordinates in
`genetics/LECT07/djot/assets/source_fidelity/lect07c/formula_sources.json`.

**Why.** The metafile-derived SVG text used substituted font metrics during PDF export,
shifting binomial entries and overlapping multiplication dots with parentheses.

**Consequence.** Figures remain sharp vectors with original spacing. Formula glyphs are
paths, not editable or copyable equation text; this does not implement LaTeX rendering.
Slide 18 uses the identical clean equation on source slide 19; slide 33 clips the separate
YUCK callout from the figure because the slide already contains that native text.

**Owner.** The LECT07C source-fidelity SVG assets and their `formula_sources.json` manifest.

### Biostatistics announcement source

**Decision.** Start the biostats announcement series at `biostats/LECT08/djot/` for
October 21, 2026, using the existing `biostatistics` green theme and shared HG layouts.
Use the freshly updated syllabus schedule source for topics, meeting format, quiz dates,
assignment dates, and graduate/group milestones. Keep tutorial cutoff times unspecified.

**Why.** The generated syllabus site still has the earlier generic schedule. The new source
provides the actual alternating in-person/asynchronous plan. Biostats has no exams.
Shared Discord and office-hours URLs remain in ignored course-link configuration.

### Tutorial art and citation footer

**Decision.** Use original schematic SVGs with flat fills, consistent outlines, and live labels
for the eight biostats tutorial reminders. Hospitals identify Fried Foods; soil-sample containers
identify Microbes. Comparison marks communicate means or variability without plotting results.
SVG assets remain canonical beside the Djot deck and are embedded as vector images in ODP.

**Why.** The reminders need simple, editable visual anchors while citations remain readable.

**Layout.** The layout-independent `@citation` region uses the bottom margin without
resizing normal content slots. Citation text starts at 14 pt in the condensed font, with
the standard 2 pt reduction for visible URLs. Citations remain editable and clickable in
ODP/PDF. Dark surfaces receive a white footer backing; the reference-only label moves
slightly upward when a citation is present. The tutorial sources use ordinary `two-panels`.

**Drawing references.** The SVG creator skill's local-only corpus supplied Robertson,
*How to Draw*, "Drawing boxes in perspective" (construction and line hierarchy), and
*Mastering SVG*, "viewBox and viewport in SVG" (stable coordinate system and scaling).
Source paths under the skill's `references/local-only/` are
`object_construction/How_to_Draw_Drawing_and_Sketching_Objects_and_Environments_from_Your_Imagination-2013.md`
and `svg_authoring/Mastering_SVG-2018.md`. Front elevations and simplified containers serve
as illustrative memory cues, not drawings of actual buildings or measured specimens.
### Tutorial illustration identity refinements

**Decision.** Keep the tutorial reminder marks stylistically consistent without changing their teaching meaning.

**Why.** Repeated visual cues should support recognition without implying unsupported scientific detail.

The hospital food signs, two small trophies, and repeated bacterial jar emblem are
story reminders. The microbial emblem is identical across years and does not encode
community composition. Existing mean dots, spread brackets, labels, and geometry remain
unchanged. Editable SVGs in `biostats/LECT08/djot/assets/tutorial_overviews/` remain the
source images embedded in the Djot two-panel slides and exported through ODP/PDF.

Construction references revisited in the SVG skill's `references/local-only/` corpus:
Robertson's `object_construction/How_to_Draw_Drawing_and_Sketching_Objects_and_Environments_from_Your_Imagination-2013.md`,
"Drawing boxes in perspective" (outline hierarchy), and
`svg_authoring/Mastering_SVG-2018.md`, "viewBox and viewport in SVG" (stable coordinates).
The additions use simple silhouettes and matching strokes within the existing viewBox.

## Final-paragraph runt exemption

The Djot audit suppresses runt findings for the last displayed paragraph of a native text
frame when its selected size reaches the theme's ordinary body-size ceiling. Use the theme
ceiling, not compiled typography `start_size_pt`, which currently equals the selected size.
Count suppressed runts separately; retain title-wrap and URL-width warnings. This changes
advisory reporting only, not text, font selection, or rendering.

### Podcast slide identification

**Decision.** Identify managed podcast references by an explicit
`repo:shared/stump_the_vibe_coder/<YouTube ID>.djot` include. Continue to recognize the legacy
inlined thumbnail path under `assets/stump_the_vibe_coder/` so refresh can convert it. Emit no
administrative notes or comments in Djot.

**Why.** The instructor reserves `@speaker-notes` for presentation note cards used while lecturing.

**Consequence.** Refresh replaces the previous reference in a selected deck while retaining the
shared fragment's curated content. Duplicate managed references still stop refresh.

**Owner.** `slide_lib/refresh_podcast.py` and [USAGE.md](USAGE.md).

### Announcement groups and visibility

**Decision.** Keep Genetics quiz and exam guidance, first-week assignments, course evaluations,
and constant course-information slides in `genetics/evergreen/`. Weekly masters use explicit
`repo:` includes and one visibility flag per group. Shared assets use the same `repo:` prefix.

**Why.** The instructor wants quiz guidance shown this week or next week when a quiz is due,
and early assignments and future evaluation slides preserved for reuse. Existing mixed
includes already support the required visibility behavior.

**Consequence.** Preserve the edited quiz wording and surrounding announcement slides.
Retain early assignments and evaluations hidden, and replace obsolete evaluation deadlines
with a published-deadline reminder. Future weekly decks reference these groups. Keep weekly
content and dated exam details in the master. Ordinary local includes retain their existing
containment boundary; explicit repository includes and images stay inside the Git checkout.
Podcast refresh recognizes include boundaries, preserving the shared channel and course slides.
Prior-week announcement copies are temporary starters for the new weekly A source. Once that
source uses the shared groups, remove unused starter copies and their extracted assets from
the new lecture folder; they are not additional lecture material.

**Owner.** [HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md), [slide-specs/DJOT_SLIDE_SYNTAX.md](slide-specs/DJOT_SLIDE_SYNTAX.md),
and `genetics/LECT08/djot/lect08a-2026_genetics_announcements.djot`.

### Shared evergreen slides

**Decision.** Keep slides shared across courses in root-level `evergreen/`, starting with
spring registration and the YouTube channel. Keep course-specific reusable groups in the
course's own evergreen folder. Use the existing `repo:` includes and inherit the master's theme.
Shared prompt collections such as `evergreen/icebreakers.yaml` and reusable teaching graphics
also belong here; catalog provenance stays repository-relative.

**Why.** Common announcements need one source that any course can include without copying text.

**Consequence.** Shared assets move with their owning group. Weekly podcast episodes and weather
snapshots remain with the lecture; this organization does not change their refresh tools.

**Owner.** [../evergreen/README.md](../evergreen/README.md) and
[../genetics/evergreen/README.md](../genetics/evergreen/README.md).

### Standalone project builds

**Decision.** Native source resolution finds an ancestor containing both `deck_tools.py` and
`slide_lib`, falling back to the current working directory when no such ancestor exists.

**Why.** A copied project folder must build independently.

**Consequence.** Run builds from the top-level project folder. Traversal and
symlink-containment checks use the resolved native root as their boundary.

**Owner.** [../slide_lib/djot_sources.py](../slide_lib/djot_sources.py) and [USAGE.md](USAGE.md).

### Bookend and definitions layouts

**Decision.** Share one `bookend` layout for learning objectives and key takeaways. Use its
ordinary one-panel geometry with an editable, angular course-colored frame. Give
`definitions` the same frame geometry and course accent color with automatic bold/underline on
leading terms. Keep `reference` gray with its later-study footer. Use the existing course accent for the long bands and its pale tint for the opposite corner
accents. Pair shapes with exact half-turn symmetry and diagonal gaps. The 16-unit bands
extend inward from the original outer edge, outside the standard content area.

**Why.** Objectives and takeaways bookend the lecture with equal prominence. Definitions need
consistent term emphasis; live teaching anchors need a distinct identity from later-study material.

**Consequence.** Authors select the semantic layout instead of repeating visual formatting.
Plain `Term: explanation` entries and existing leading bold terms are normalized before measurement.
Nested examples keep their authored formatting. Initial adoption covers LECT08B-F objectives and
takeaways plus LECT08B's linkage definitions, preserving their wording and sequence.

**Owner.** `slide_lib/teaching_layouts.py`, `slide_lib/layout_specialty_builders.py`, and
[slide-specs/DJOT_SLIDE_SYNTAX.md](slide-specs/DJOT_SLIDE_SYNTAX.md).

### Automatic runt balancing

**Decision.** Use the same runt criterion for advisory detection and automatic text balancing.
For a wrapped paragraph with a short final line, move whole words from the preceding line until
the tail is acceptable, without changing font size or adding a line. Retain run styles and links.

**Why.** The instructor prefers automatic layout handling and accepts more words on the next line.
Manual wording edits should not be required for a renderer-controlled line break.

**Consequence.** Sizing and final text projection share measured balanced lines. The ODP receives
soft line breaks only when balancing changes a paragraph. The audit measures those emitted breaks
and still reports unresolved runts. Explicit author breaks, URLs, and math keep their existing
handling. Leave an unfixable tail unchanged rather than overflowing or creating a new short line.
Source Djot wording remains unchanged. The final-paragraph audit exemption still applies.

**Owner.** `slide_lib/typography.py`, `slide_lib/layout_measurement.py`,
`slide_lib/layout_object_builders.py`, and `slide_lib/djot_audit.py`.

### Three-point procedure recaps

**Decision.** Store the pairwise-distance and quick DCO procedure slides as separate canonical
Djot files under `genetics/evergreen/`. Repeat the appropriate include before a new problem.
Use the roadmap colors in [REPO_COLOR_PALETTE.md](REPO_COLOR_PALETTE.md), including matching
colors on internal step references. The six-step procedure uses red/orange/yellow/green/blue/purple;
the four-step procedure uses red/green/blue/purple.

**Why.** The instructor wants a recurring colored roadmap. Full mapping and quick middle-gene
inference use different numbered methods; separate sources keep their instructions consistent.

**Consequence.** LECT08D includes the six-step procedure before its worked problem and activity.
The replacement BPW LECT08F includes it before its worked problem and at gene-pair transitions.
The original textbook F deck is retired; its separate DCO roadmap remains available for future use.

**Owner.** `genetics/evergreen/three_point_testcross_steps.djot`,

[SLIDE_CONVERSION_CHECKLIST.md](SLIDE_CONVERSION_CHECKLIST.md).

Procedure recap titles use explicit black text, leaving the fixed rainbow colors on
the steps. Six-step recaps also mark gene-pair changes and returns to summary/distance
work, alongside repeats before new practice problems.

### Native cell backgrounds

**Decision.** Use a whole-cell `[content]{background-color=#RRGGBB}` wrapper with the CSS
property name. Authored `TableCell` records retain inlines and an optional hex background;
physical cells carry the explicit fill into ODP `fo:background-color` cell styles.

**Why.** Worked examples need editable parental/recombinant shading and blank covered columns.
This extends the existing native table pipeline instead of adding picture overlays or CSS parsing.

**Consequence.** Explicit fills override theme/total defaults without changing text color or
geometry. Measurement and math/text traversal use the typed cell's inlines. Unattributed cells
keep their previous behavior. Partial-cell and non-table backgrounds are source errors.

**Owner.** `slide_lib/native_model.py`, `slide_lib/djot_blocks.py`,
`slide_lib/layout_object_builders.py`, `slide_lib/odp_text.py`, and
[slide-specs/DJOT_SLIDE_SYNTAX.md](slide-specs/DJOT_SLIDE_SYNTAX.md).

### BPW replacement for LECT08F

**Decision.** Replace the active textbook deck with a fixed, authored example (now 43 slides with phase dividers) from
BPW question `ae3b_1ad2`. Record the original source in the conversion review and retain
original ODP/PDF evidence. Folder discovery selects only the replacement `.djot`.

**Why.** The instructor teaches the pairwise method used by BPW and LECT08C/D.

**Consequence.** Each gene pair has six states: select/cover, classify, sum prompt, sum reveal,
divide, and multiply. A native results table accumulates completed calculations. Original BPW
answers remain 25, 9, 33 and dch/hcd; the map separately shows adjacent intervals totaling 34 cM.
No BPW repository changes or permanent conversion generator are required.

**Owner.** `genetics/LECT08/djot/lect08f-three_point_testcross_bpw.djot` and its lecture review/map.

### Merged and aligned table cells

**Decision.** Extend whole-cell wrappers with HTML-named `colspan` and CSS-named `text-align`.
The semantic cell retains a positive horizontal span and optional left/center/right alignment.
Grid validation counts logical columns, measurement uses the combined spanned width, and the
existing ODP writer emits merged cells plus native covered positions. Explicit text alignment
wins over numeric auto-alignment.

**Why.** The BPW example needs equal gene columns, a Total label spanning all three genes,
and centered class labels separated from right-aligned counts.

**Consequence.** Spanned rows omit covered source cells. Automatic/grouped sizing accounts for
spanned text without allocating the full label width to the first gene column. The BPW tables
use repeated explicit `1,1,1,2,1.5` proportions; backgrounds are stronger green/purple tints with
a gray covered column. Eight section/subsection dividers separate the lesson's teaching phases.

**Owner.** `slide_lib/native_model.py`, `slide_lib/djot_blocks.py`,
`slide_lib/layout_measurement.py`, `slide_lib/layout_object_builders.py`, and table syntax docs.

### Column-based numeric alignment

**Decision.** Classify numeric columns from nonempty, unmerged body cells. Apply the preset's
numeric region only to unmerged cells in columns whose values are all recognized numbers.
Mixed columns keep preset defaults, so identifiers such as 47, XY, and +21 align consistently.
Headers and merged cells do not classify columns. Equations and question marks are nonnumeric;
empty columns and merged cells keep preset alignment. Matrix styles retain cell-based roles.

**Why.** Per-cell numeric detection made scientific notation drift across a single column.
The shared style resolver can correct this without changing source syntax, geometry, or export.

**Consequence.** Rebuilt ordinary tables may change alignment. Existing table/cell overrides
still win; Punnett and testcross preset defaults remain centered. The numeric matcher retains
its existing vocabulary of signed integers, decimals, comma-separated numbers, and percentages.

**Owner.** `slide_lib/table_styles.py` and the native table authoring guide.

### Persistent parental references

**Decision.** In the BPW worked example, only the two original parental progeny rows retain green
backgrounds throughout all pairwise states. Other pairwise P rows use lime; recombinant rows use the fixed color assigned to their
gene pair (CD red, CH blue, DH purple). The unused gene column stays gray even where it intersects a reference row.

**Why.** Covering a gene changes the displayed projection, not the identity of the original parents.
Students need stable reference rows when deciding how to classify the remaining offspring.

**Consequence.** Known parental P labels and counts persist through pair-selection prompts.
Classification slides compare c++ / +dh to their two-gene projections in the same order, using
three short bullets in the main work panel. A compact slide-wide citation-footer legend explains
row colors, P/R labels, and pair colors without taking comparison space or causing the former awkward wrap.

**Owner.** `genetics/LECT08/djot/lect08f-three_point_testcross_bpw.djot`.

### Gene-pair color continuity

**Decision.** Use CD red, CH blue, and DH purple from the fixed palette, with hue-matched lighter
fills in progeny and summary tables. Reserve green for original parental rows and lime for other
pairwise parental rows. The assignments are recorded in [REPO_COLOR_PALETTE.md](REPO_COLOR_PALETTE.md).

**Why.** The instructor wants all classified rows colored and each recombinant sum visibly linked
to its own pair's results, while preserving stable parental reference rows.

**Consequence.** Summary pair labels establish the mapping; result cells reveal in the same color
as their source recombinant rows. Final percentages and the corresponding adjacent map intervals
use the pair's base color. Step colors and the gray covered-column mask keep their existing roles.

**Owner.** `genetics/LECT08/djot/lect08f-three_point_testcross_bpw.djot` and the color palette doc.

### BPW visuals follow the reasoning

**Decision.** Keep the full progeny table and each arithmetic reveal through the three pairwise
calculations. Add two matched question/answer slides at the first C-D classification: cd+ (120)
projects to recombinant cd; c+h (75) projects to parental c+. Use stable green original-parent
references and the same covered-H geometry in both states.

After all three results are known, replace the progeny table with a shared-scale recombination
bar chart and large endpoint, middle-gene, and proportional interval-map views. Separate the
50 cM interval sum from the 40% observed D-H recombination. Compare parental and double-recombinant
alleles in solved D-C-H order, then use a small native table to show that the same fifty offspring
are R for CD and CH but P for DH. State that these offspring are already included in both interval
counts. Preserve the original C-D-H genotype labels in the count table and identify both orders.

**Why.** The working table provides continuity during classification; afterward it competes with
the spatial reasoning. The two side-step examples explain the classification rule, while the
double-recombinant comparison connects the count correction to allele combinations.

**Implementation.** Twelve static SVG components use explicit labels and the fixed pair palette;
titles, explanatory text, and tables remain native Djot. The setup uses a native fly emoji and
lists heterozygous loci separately without revealing phase or gene order. Existing layouts and
export behavior suffice. The active deck has 49 visible slides, including three shared roadmaps.

**Owner.** `genetics/LECT08/djot/lect08f-three_point_testcross_bpw.djot`, its local SVG assets,
and its review/slide map. Book references and validation evidence stay in the review document.

**Follow-up.** Repeat the matching answer for CH and DH, keeping the covered-gene geometry and
original-parent references. Replace the small-gap bank instance with a locally generated example:
CD 30%, CH 20%, DH 40%, 1,000 offspring, and 50 double recombinants. Set up the 50 cM / 40%
mismatch before tracing two exchanges and comparing/counting the resulting offspring. A 50 cM
interval sum is not a claim of 50% recombination. Preserve semantic hue and saturation across
line/text colors and pale fills, adjusting lightness only. The generator and independent solver
are used during authoring; normal builds consume fixed Djot and SVG sources.

## StVC print showcase (2026-10-28)

**Decision.** Give the evergreen podcast approximately 53% of usable Letter-page height
and the four games 47%. Lead with the title, a 2.22-inch YouTube QR, the existing
StVC 36 "Bad Cell Day" host thumbnail, a personal invitation, and the Wednesday
livestream invitation. The thumbnail shows the hosts together; restore Dr. Voss' small
portrait beside the dominant headline to reinforce his personal invitation. Use the
human's "Check out Dr. Voss' podcast!" and "Watch us build them and see what happens!"
copy, framing the show as people experimenting together. Preserve Atkinson Hyperlegible
Next and mixed-case surrounding text.

**Podcast grouping.** Arrange the invitation and title with a secondary portrait at right,
then a full-width description. A thin teal rule introduces the livestream invitation,
schedule, and scan instructions at left, with the 160-point QR at right. Reduce the
episode thumbnail to 160 by 90 points beneath that invitation. Independent review of
two new upper-page layouts prefers these horizontal groups over a text column beside
a separate image rail. Keep the section boundary and lower game artwork unchanged;
render comparison confirms the entire game section is pixel-identical to the approved
version. These alternatives and QR checks are in `_temp/stvc-grouping/`.

**Games.** Use a compact two-by-two showcase with thin colored rules and white backgrounds.
Each advertisement has a solid-filled light-mode vector wordmark above a source-derived
action scene, a clean game QR beside the scene, and 10.5-point promotional copy beneath.
The scenes show a maze pursuit, plaque blasting, a cooperative climb, and a steroid moving
toward a porous nucleus. Recolor wordmark text for white paper and remove text outlines
and duplicate shadow layers; retain recognizable typography, helix, bow, and brand hues.

**Why.** The user superseded the initial game-heavy design with an evergreen podcast focus.
Independent designers explored a magazine-cover composition and a two-thumbnail editorial
composition. Both initially compressed game artwork too far. Independent visual reviewers
selected the refined single-thumbnail composition with larger scenes and clearer game
copy. One thumbnail limits image coverage while visibly representing the show. The page
remains predominantly white, with no filled game-card backgrounds. Actual printer ink
consumption was not measured.

**QR contract.** Use 160 points (2.22 inches) for the main YouTube code and 76 points
(about 1.06 inches) for each game. Preserve high error correction and four-module quiet
zones from `qrcode2.py`. Retain the central YouTube icon only; game codes have no embedded
logos or cleared center patches. Steroid Quest retains QR mask 0.
All five destinations decode in 200- and 300-dpi renders, including an independent check;
physical printer/phone scanning has not been performed.

**Colors.** Teal `#00775F` identifies Ms Taq Man; Light orange `#935D00`, Plaque Attack;
Sky blue `#076DAD`, Bad Cell Day; and Magenta `#C80085`, Steroid Quest. These fixed palette
colors keep QR modules dark on white while retaining game branding in the illustrations.

**Destinations.** The main QR opens `https://www.youtube.com/@VossLab/streams` for the
live invitation. Past episodes retain a clickable StVC playlist link in the PDF. The
channel handle was verified against the playlist owner's channel. The local recording
schedule is labeled Central based on the Chicago teaching context.

**Artifacts.** `output/pdf/build_stvc_flyer.py` builds the PDF and WebP from saved assets.
`output/pdf/stvc-flyer-assets/scenes/` contains editable SVGs and vector PDF derivatives;
`output/pdf/render_stvc_scenes.py` regenerates those derivatives using Chromium outside
the macOS sandbox. `output/pdf/render_stvc_wordmarks.py` renders the editable wordmarks
the same way. The saved host thumbnail is `output/pdf/stvc-flyer-assets/episode-hosts.jpg`,
copied from the existing `0zhh6g-DJFs` episode image. This supersedes the more cartoonish
`_9HjPmVv_MU` thumbnail at the human's request. Final alternatives and print-review
evidence are in `_temp/stvc-next/`; earlier explorations remain in `_temp/stvc-concepts/`.

### Shared upcoming-course announcements

**Decision.** Keep a summary of the instructor's spring and summer courses and one slide per
course in `evergreen/spring_registration.djot`, following the registration reminder. Use the
instructor's November 3, 2026 lecture/lab details and the recurring summer film-course format.
Mark the BIOL 301 teaching assignment tentative in both its summary entry and individual slide.
Omit historical enrollment counts, old session dates, and old grade/schedule spreadsheet links.

**Why.** One shared group keeps course promotion consistent across weekly announcement decks.
Refresh the term years each fall and update teaching details when the instructor changes them.

### General announcement ordering

**Decision.** Place general announcements after course-specific information, assessments, and
assignments, before THE END. Keep registration/upcoming courses and evaluations in that closing
sequence. Preserve the established weather, icebreaker, then YouTube/podcast opening, followed
by course logistics. Only spring registration needed moving out of logistics (clarified
November 3, 2026).

**Why.** The instructor requested that registration and evaluations close the announcements
instead of interrupting current-course material (November 3, 2026).

### Announcement divider hierarchy

**Decision.** Use exactly three main sections: Informational Slides, Course Content, and General
Announcements. Title, agenda, weather, icebreaker, and Next Week precede the first section. Informational
Slides contains YouTube/STVC and contact information. Course Content begins before the textbook
and contains grading, Quiz/Exam, Quiz, Exam, and Weekly Assignments as subsections. General
Announcements contains movie selection, registration, evaluations, and Natural Science Club as
subsections. Quiz-schedule votes belong at the normal Quiz position under Course Content.
Omit the redundant Textbooks divider. Use assessment overview, Exam, Quiz, then Assignments. Keep conditional groups controlled by
weekly master visibility; Natural Science Club remains hidden.

**Why.** The instructor clarified these three major sections on November 3, 2026 after supplying
the complete announcement sequence. Preserve all substantive slide content and the established
pre-section opening.

### Weekly lookahead and conditional reminders

**Decision.** Put a dated Next Week slide after the icebreaker, using the current course schedule
for deadlines and class events. Keep course-specific assessment rules. The common assessment
sequence is overview, Exam, Quiz, then Assignments; the old reverse order is not a defect.
Textbooks may sit under information or course content; use the current shared Genetics placement.

**Why.** The instructor is improving consistency across previously uneven weekly decks. Missing
recurring material can be accidental, but seasonal absence is appropriate. Show signup/profile
