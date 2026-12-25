# BIOL 301 Spring 2027 content refresh closeout

The instructor-approved refresh closed within its 10-hour window, 2026-12-23 05:48-15:48 UTC. There was no grading or policy change. The [course inventory](../../../biol301/SPRING_2027_INVENTORY.md), [teaching guide](../../../biol301/SPRING_2027_TEACHING_GUIDE.md), and [reading map](../../../biol301/practice/SPRING_2027_READING_MAP.md) are the current instructor references.

## Workstream closeout

| Workstream and owner | Dependency | Outcome and review evidence |
| --- | --- | --- |
| Baseline and source audits, manager with fresh audit owners | Starting course snapshot and local OpenStax and BPQ evidence | Baseline was 89 sources, 3,669 slides, and 2,087 images. Final native scan was 89 sources, 4,117 slides, and 2,150 images in `_temp/biol301_refresh/end_native.log`. Local source audits informed the inventory, credits, reuse choices, and practice. |
| Inventory, guide, and offline course view, manager | Baseline and source audits | Inventory and teaching route cover 63 academic decks and 25 optional `LIVE` selections. The reading map has 130 links to 78 distinct OpenStax targets. The offline calendar has 636 links, including 610 local file references and 250 local book references verified against the outline, and was checked at 375px and desktop. Schedule notes retain provisional Feb 18 and Mar 25 exam dates without adding lecture numbers, Mar 11 scheduled pending confirmation, and a May 4 finals-week start with the final slot unconfirmed. |
| Unit refreshes and chapter metadata, manager with unit owners | D1-D5 and independently checked OpenStax mapping | All 63 academic slide-two readings map to OpenStax Biology 2e. Content grew from 3,175 to 3,623 academic slides, including six hidden slides. Academic flags fell from 1,205 to zero and fit concerns from 549 to zero. The only remaining capacity issue is shared `evergreen/instructor_contact.djot:48` at 19.5pt against 20pt, repeated 26 times. All 26 announcement drafts retain intentional date-specific templates with 234 prompts. SPEC and QUALITY rounds completed, followed by targeted revisions and independent closeout review. |
| Optional routes and practice, manager with route and practice owners | Completed lecture sources and answer-separation rules | All 25 optional routes are available in editable ODP and PDF teaching forms, with 1,270 source-matched slides, 1,965 teaching minutes, and 12 Thursday breaks. The full decks contain 180 click reveals, including one on a hidden slide. The LIVE decks use 39 of these reveals. Exported PDFs display the answers. The student practice and worked key contain 63 pages each, with 22 BPQ adaptations across units 1, 2, and 3 in an 8/5/9 split. BPQ has 31 slide credits in 28 decks. |
| Figure, credit, and rendering review, manager with figure owners | Source and reuse audit plus full-course rendering | Across 2,020 academic image placements, 66 match 54 distinct OpenStax assets byte for byte and 50 use fresh drawings. The `LIVE` selections contain 591 placements. The refresh favored verified CC artwork. Older classroom artwork has no blanket reuse clearance. The private 17B examples remain only in the full local source and deck, outside `LIVE` and practice. Render evidence covers 114 decks, 5,381 PDF pages, and 2,730 image frames. There are no flagged empty regions after repairing the 22B spectrum and five RNA drawings. |
| Cancer teaching reference, manager | Cancer sequence, supplemental scholarship, and mechanism comparison | The one-page instructor guide teaches nine capabilities and five separate enablers in the 2026 Hanahan framework. It uses NCI sources to distinguish checkpoint blockade from CAR recognition and is linked from the inventory. |
| Course integration and quality acceptance, manager and fresh independent Luna 6 reviewer | Refreshed content, route, schedule, privacy, cancer, and render evidence | Independent `endbiol301integration` PASS covered the Jan 21 and Mar 9 lecture checks, private 17B handling, cancer material, and schedule. The manager accepted the integrated course. The local Git-free inventory test run recorded 10,288 passed and eight unrelated Markdown-link failures in `_temp/biol301_refresh/tests5.log`. The eight failures involve seven distinct paths, all verified physically present on disk but omitted by local discovery. This is not a full green-suite claim. |

## Decisions retained

- **D1 Preserve teaching and order.** Keep existing content, figure sequence and repeated placements, notes, questions, reveals, hidden states, and slide purposes in order. Use local Update File patches. Add required objectives in position 2, a meaningful opening where absent, activities with feedback, Summary, and penultimate Key Takeaways. Repair the original `THE END` in place as the single final native `theend` slide. Explain changes in `SLIDE_DEVELOPMENT_NOTES.md`. Use verified old-PDF mappings, never Djot line-number guesses, and retain `import_report.json` with deck assets. Put an `@citation` line after visible content, then a blank line and credit text. Avoid bare `[text]`, Markdown `**` emphasis, and inline Markdown backticks in Djot.
- **D2 Teach actively and separate answers.** Keep student tasks apart from keys, put prompts before answers, and give feedback. The practice pages and instructor key remain separate.
- **D3 Centralize verification.** The manager owns repository builds and tests, with required escalation. Two agents ran read-only Git commands against instructions. `signals_15b` ran `git status` and `case26eorder` ran `git diff` with no output. Both incidents were disclosed. No staging is known.
- **D4 Use OpenStax Biology 2e numbering.** Replace Campbell numbers in refreshed material while preserving lecture IDs, dates, paths, filenames, and figure credits. Use `## Chapter N` or `## Chapters N and M` without an `OpenStax` prefix. Slide 2 names mapped sections, checked against the crosswalk. The mapped ranges are chapters 6-9 for 16C and chapters 21-24 for 26D.
- **D5 Preserve legacy figure evidence.** Retain credit-preserving recovered figures and labels. Replace with verified open art only when genuinely equivalent or better. No blanket licensing claim is made for older classroom art.
- **D6 Keep optional routes separate.** Preserve the full library and provide dated selections for all 25 meetings across 63 source decks. Keep selected blocks in source order and include a timed exercise with feedback per date. Tuesday has 45+5 minutes and Thursday has 70+5 followed by 45+5 minutes.

## Export and reuse limits

Lossless compression reduced export sizes without changing the generator. Of the 63 complete academic PDFs, 42 are below 1 MiB. Of 25 `LIVE` PDFs, 21 are below 1 MiB. The four larger `LIVE` files are 04, 15, 18, and 22. Static PDFs expose answers, so use editable `LIVE` decks for instruction. Figure-specific rights still require source-level review where not established.

The December 23 build and test evidence is in `_temp/biol301_refresh/end_native.log`,
`_temp/biol301_refresh/end_LECT01_capacity.log`, and `_temp/biol301_refresh/tests5.log`.

## Accepted teaching milestone

The manager accepted the teaching-level refresh against OpenStax Biology 2e for 63 academic decks,
with 3,623 slides and 3,617 visible slides. The 25 optional `LIVE` routes use 1,270 slides and
include 12 Thursday breaks. Display text over 70 words moved from slides to notes: academic decks
fell from 196 to 67 such slides, and `LIVE` decks fell from 125 to 40. Native tables grew from 26
to 145 academic slides and from 12 to 102 `LIVE` slides. `deck_tools.py stats` flags of 4 or more
fell from 61 to 26 academic slides and from 42 to 12 `LIVE` slides; remaining flags include real
activities. The 1,129 edited blocks retained all image placements. Private 17B material stayed
protected, all 26 announcement drafts remain, and 13D gained a pigment response.

All 88 required escalated native `lint --require-native`, capacity, and `build --format all`
checks passed in `_temp/biol301_refresh/level*.djot.{lint,capacity,build}`. Timings, 636 index
links, and 249 PDF tables were checked. Independent SPEC and QUALITY reviews passed after repairs
to the missing answer bank, a cut word in 09C, an isotope overlap, nine labels on 22E16, and
answer limits on 26E18. Tests and integration remain pending at this milestone.

At the December 23 milestone, the artwork index had 521 unresolved `LIVE` placements out of 591
across 25 meetings. See the [current artwork audit](biol301_open_lecture_content.md#current-state).
Keep private teaching materials local and make no uploads. No public-release readiness is established.

## General biology level review

The December 24 alignment pass reviewed the current 63 academic masters across all 25 lecture
days. OpenStax Biology 2e and Campbell 12e serve as benchmarks for a third course in general
biology. Students explain mechanisms, predict consequences, and interpret figures or data.
The baseline for this pass had 234 objective bullets over 2,547 physical slides. Teaching edits
in 55 masters and fit adjustments to existing figure activities in two others retain the slide
count. The new 22D A-site objective brings the current total to 235 bullets. The earlier closeout
numbers above record their respective milestones. See the
[instructor objective review](../../../biol301/OBJECTIVE_REVIEW.md) for current findings and
`output/biol301_lecture_alignment.html` for the offline instructor reader.

At the live-check milestone, 139 existing slides had changed across 51 of the 63 academic
masters. In 48 masters, students have a planned response and diagnostic feedback for the 77
previously Partial objectives and 11C objective 1, previously assigned for study. With the 157
objectives checked during the first alignment, the scheduled routes cover all 235. The live-check
pass also strengthened 15C and 16B5 and updated the image description in 14E. The academic source
count remains 2,547 physical slides, including 22 hidden. These results document the source and
the planned routes. Timing, live presentation behavior, and student mastery require classroom
evidence.

Choose **New check delivery** in `output/biol301_lecture_alignment.html` for the prompt, key, and
slide evidence. The instructor reader includes 31 figures. The
[teaching guide debriefs](../../../biol301/SPRING_2027_TEACHING_GUIDE.md#when-two-answers-sound-right)
help students work through plausible competing answers. The 78 checks use 34 oral debriefs, 24
click reveals, and 20 later feedback slides. Open `output/biol301_lecture_questions.html` for the
same questions grouped by lecture day, with 25 figures and learner-controlled feedback. See the
[editable lecture questions](../../../biol301/practice/lecture_questions.html.in).
For the 12 independent Thursday graph handouts, open `output/biol301_thursday_figures.html` or print
`output/pdf/biol301_thursday_figures.pdf`. The
[editable Thursday figures](../../../biol301/practice/thursday_figures.html.in) use the class graphs
with selected observations and links to the sources.

The 22D revision carries the A-site question from 22C into a UGG and UAG comparison, then asks
students to interpret Glowzyme assay data and choose what to count in cells. The separate 22E
case uses division and death counts to explain net growth. Open `output/biol301_22d.html` for
the short walkthrough. The student visual checks are at `output/biol301_visual_checks/index.html`.
For the current figure collection and credit reconciliation, see the
[Open Lecture Content workstream](biol301_open_lecture_content.md#course-artwork).

## Classroom projection

The projection pass reviewed all 63 academic masters. Short labels and questions give the
drawings and comparisons room. The speaker notes carry walkthroughs, timing, and feedback
cues. The planned live routes retain their teaching and checks. The native reference layout
marks 90 study slides, up from 31. The nine new evidence drawings appear in the
[artwork record](biol301_open_lecture_content.md#course-artwork). Ten original check illustrations
now support the 78 new questions across the live-check and projection updates.

Open `output/biol301_lecture_visuals.html` offline to skim selected projection slides, their
figures, and earlier slide text. The projection review checked the editable sources. Assembled
deck behavior and classroom timing remain to be verified.
