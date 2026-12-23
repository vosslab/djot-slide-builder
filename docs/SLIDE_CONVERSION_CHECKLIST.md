# Slide conversion checklist

This checklist governs conversion of existing lectures, not pedagogical redesign. Follow
[HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md) when preserving existing content and sequence.
Adding missing learning objectives, a closing summary, and an optional definitions slide for
terms used in the lecture is explicitly authorized. Other substantive instructional changes
require separate authorization.

Any slide splitting requires human approval. Keep existing content slides one-to-one with their
source slides; authorized opening and closing additions may shift numbering.

For an explicitly authorized annual-source talking-point merge, use
[TALKING_POINT_DECK_RECIPE.md](TALKING_POINT_DECK_RECIPE.md). Record the merge authorization and
source/topic correspondence; mark one-to-one conversion items inapplicable with a reason.

Managers must complete this checklist for each conversion and subsequent conversion review.
Copy it into the lecture's review report. Check successful routine items without extra evidence.
Record findings and evidence for failures, repairs, unresolved conversions, and significant
decisions; mark inapplicable items `N/A` with a reason. Identify affected source decks and slide
numbers. A checked review item may retain a documented `@replaceme`.

For initial conversion, complete all sections. For recurring lecture updates, refresh the
announcements and repeat the affected inventory, repair, build, and handoff checks; reuse the
existing slide map and import artifacts.

For content policy, consult [HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md). For slide construction,
consult [slide-specs/COLOR_GUIDE.md](slide-specs/COLOR_GUIDE.md),
[slide-specs/VOICE_GUIDE.md](slide-specs/VOICE_GUIDE.md), and
[slide-specs/PEDAGOGY_GUIDE.md](slide-specs/PEDAGOGY_GUIDE.md). Layout and typography remain in
[slide-specs/AUTHORING_GUIDE.md](slide-specs/AUTHORING_GUIDE.md); supported source syntax is in
[slide-specs/DJOT_SLIDE_SYNTAX.md](slide-specs/DJOT_SLIDE_SYNTAX.md). Commands below run from the repository root; replace
`LECTURE_DIR`, `SOURCE.odp`, and `DECK.djot` with actual paths. Run commands that can launch
LibreOffice outside the sandbox on this Mac, including imports and builds.

## Inventory the inputs

- [ ] List every source ODP and existing Djot deck in the review report; identify the version
  being converted and the canonical announcement deck before copying or importing anything.
- [ ] Record each source deck's authored slide count, hidden slide numbers, section order,
  and slides with animations or answer reveals.
- [ ] Generate or locate a source PDF for visual comparison. Map source slide numbers to
  visible PDF pages, explicitly accounting for hidden slides.
- [ ] Record the lecture date and the schedule/spreadsheet used for weekly updates, including
  its path or URL. Identify the instructor-cleaned announcement deck used as a format example.

## Initial conversion and assembly

- [ ] Follow the instructor-edited announcement formatting: put very long URLs in `@citation`,
  keeping their complete clickable destinations.
- [ ] Show the quiz-guidance group if a quiz is this week or next week; hide it otherwise.
  Control the included group's visibility with one `hidden` setting.
- [ ] Reference course-wide evergreen groups for recurring opening slides and quiz/exam guidance.
  Keep the agenda, selected icebreaker/podcast, assessment colors, and dated deadlines weekly.
- [ ] Retain first-week assignments and future course-evaluation slides as hidden reusable
  groups. Verify their inventory survives the weekly update; refresh dates before showing them.

- [ ] Keep source filenames, source slide numbers, and conversion provenance out of Djot files,
  including `@speaker-notes` and comments. Use separate import reports, slide maps, or review files for
  traceability; reserve `@speaker-notes` for presentation note cards used while lecturing. Exclude selection history,
  publication metadata, refresh commands, repair details, and verification logs from Djot files.

- [ ] Import each source with the repository importer documented in [USAGE.md](USAGE.md).
  Save the generated Djot, component assets, and import report; list their paths in the review.
  For an existing conversion, locate these artifacts instead of overwriting reviewed source.
- [ ] Build a source-to-Djot slide map. Account for every source slide, its relative order,
  and hidden status; verify one-to-one correspondence through existing content and list added
  slides separately so counts reconcile. Record human approval for any source-slide splitting.
- [ ] Update each cover's course, lecture number, date, and topic. Check the rendered cover
  against the cover requirements in the pedagogical guide.
- [ ] Verify each cover's chapter number against the relevant BPW course index linked from
  [HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md). Do not infer it from the lecture number;
  announcements have no chapter.
- [ ] Locate the learning objectives in each content deck. If absent, add content-derived
  objectives on slide 2; record the resulting slide number.
- [ ] Inspect generated objectives for runts. Shorten generated wording to one line where practical;
  otherwise avoid a single-word final line and aim for a final line at least one-third of the text
  width. Recheck the render. Preserve instructor-authored wording unless edits are authorized.
- [ ] Run `python3 deck_tools.py audit <djot-file-or-folder>` using the repository Python
  environment. The audit exempts final-paragraph runts at maximum body size.
  Review title-wrap and runt findings against the rendered slides; record skipped
  coverage and unresolved warnings. Findings are advisory, not automatic wording changes.
- [ ] Verify condensed URLs remain intact after independent sizing down to 12 pt. Review
  `url-too-wide` audit warnings; preserve complete displayed addresses and clickable destinations.
- [ ] Compare important terminology with previous lectures and locate existing definitions.
  If useful, add a definitions slide near the beginning for important terms new to the lecture
  sequence. Keep definitions concise and limited to terms used in the lecture; list the added
  slide in the slide map.
- [ ] Locate the closing summary in each content deck. If absent, add content-derived
  takeaways immediately before THE END; verify the closing slide order in the PDF.
- [ ] Check the hierarchy across the lecture's content decks: sections for broad units and
  Summary, subsections for teaching topics. Aim for a topic divider roughly every ten slides in
  long Genetics decks, at conceptual transitions. Preserve the teaching sequence and complete
  question/explanation pairs; list inserted dividers in the slide map.

## Recurring lecture announcement updates

Use [slide-specs/ANNOUNCEMENT_DECK_GUIDE.md](slide-specs/ANNOUNCEMENT_DECK_GUIDE.md) for the announcement order,
section hierarchy, seasonal groups, and signup/profile deadlines.

- [ ] Replace the copied agenda with this lecture's topics and activities; compare each agenda
  item with the content decks and current course schedule.
- [ ] Check every assessment and assignment date against the schedule/spreadsheet. Update
  relative wording, deadline/status colors, and expired assignment entries for the lecture date.
- [ ] Compare announcement visibility with this week's plan. Record every changed hidden flag;
  confirm evergreen Discord information remains even when its signup assignment expires.
- [ ] Select or write a fun icebreaker tangentially related to the week's content, using
  `evergreen/icebreakers.yaml` or an instructor selection. Compare the previous two lectures'
  prompts and examples, then vary the premise and type of response. Use `layout: prompt` and the
  **Icebreaker** title for face-to-face classes. Verify automatic prompt emphasis and dark examples
  in the render; record the selected catalog key or new prompt's content connection.
- [ ] Preview the StVC refresh with
  `source source_me.sh && python3 -m slide_lib.refresh_podcast DECK.djot`.
  Inspect the selected episode before applying `--write`.
- [ ] Confirm the latest published regular StVC episode available on the lecture date, excluding
  specials, and use it as the default. Record its number; if another episode is more appropriate,
  select it and document why.
- [ ] Verify the saved StVC episode number/title, video URL, thumbnail, and playable game/tool
  URL all refer to the selected episode. Open both links and inspect the downloaded image.
- [ ] Inspect the rendered StVC slide: confirm three caption lines, visible clickable video
  and game/tool URLs, and placement immediately after the YouTube channel slide.
- [ ] Check the YouTube channel, anonymous-message, Discord, and applicable Zoom slides.
  Verify their images/QR codes and visible clickable URLs; keep private course URLs in
  `course_links.local.yaml` through `{{course_url:key}}` references.

## Repair individual slides

- [ ] Compare every source slide with its rendered conversion, including slides without importer
  warnings. Record missing text, labels, objects, emphasis, and changed reading order by slide.
- [ ] Inspect the content underneath existing replacement watermarks using separate diagnostic
  copies. Reassess the actual failure rather than inheriting an old import warning. Keep diagnostic
  copies clearly labeled; removing a watermark for inspection does not clear the canonical marker.
- [ ] Copy colored text and emphasis faithfully from the source: match colors, colored spans,
  bold, underline, and cross-references in the Djot and rendered PDF. Do not flatten colored text
  during conversion. Check repeated procedure slides against the same canonical colored version.
- [ ] Before a new three-point testcross problem, repeat the matching colored roadmap: the
  pairwise-distance checklist for full mapping, or the DCO checklist for quick gene-order exercises.
  Keep the two methods' step numbering distinct. Use the roadmap colors in
  [REPO_COLOR_PALETTE.md](REPO_COLOR_PALETTE.md) and match the step cross-references.
- [ ] Remove textbook figure-number artifacts from titles, captions, citations, and editable
  diagram labels. Keep meaningful explanatory captions and all diagram content.
- [ ] Inspect every rendered title for single-line fit, following the preference in
  [HUMAN_GUIDANCE.md](HUMAN_GUIDANCE.md). Flag wrapping titles and record proposed shorter
  wording for review; permission to rewrite titles remains separate from checking their length.
- [ ] For textbook diagrams assembled from artwork and positioned labels, compare label placement,
  arrows, and diagram relationships with the source. Record whether a labeled image reconstruction
  is a suitable repair; retain the replacement marker until the rendered result is verified.
- [ ] For instructor-owned artwork, use one quality-90 WebP inside SVG with live overlapping labels
  where suitable. Keep third-party artwork in its original local JPEG or PNG format. Keep titles,
  captions, surrounding prose, and native tables outside the asset. Verify the LibreOffice render
  and review any source reveals separately; a static figure does not certify animation fidelity.
  See [Fair use in classroom slides](CLASSROOM_SLIDE_FAIR_USE.md) for classroom asset and export handling.
- [ ] Preserve source vector figures as vectors and retain their source labels. Restore static diagram highlights
  and masks within their figure, and preserve paint order so hidden answers do not reappear above
  opaque masks. Verify both masked and unmasked regions against the source.
- [ ] Check each figure's identity against the source render, including orientation and cropping;
  a plausible diagram or matching subject is insufficient evidence that it is the right asset.
- [ ] Distinguish static masks from actual reveal targets using the source ODP. Use an image-relative
  native cover for an explicitly intended click-to-remove image mask; check bounds against the final
  displayed image. Test native targets/order and record unperformed click playback separately.
- [ ] Confirm local headings and all other content share region sizing, and subsection backgrounds
  follow the course accent. Do not compensate for allocation defects by rewriting source prose.
- [ ] For sequential text/image content split across panels, try the existing one-panel mixed
  flow and compare the render. Keep the grouping with readable labels and correct reading order;
  record unresolved fit failures rather than adding a special layout.
- [ ] Inspect images for excess borders and composite panels. Trim empty margins and cut,
  split, or crop images where this improves their fit and associations with nearby text.
  Use derived assets or cropped views so the original remains recoverable. Compare against
  the source to preserve labels, arrows, scale bars, legends, and meaningful spacing; update
  overlapping label coordinates when cropping labeled images. Image splitting is authorized;
  splitting slides still requires human approval. For source matching and review when replacing
  figures, see [slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md](slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md).
  For photo handling and raster editing tools, see
  [slide-specs/RASTER_IMAGE_GUIDE.md](slide-specs/RASTER_IMAGE_GUIDE.md).
- [ ] Run the [image-area audit](USAGE.md#audit-image-shrinkage) for matching source/conversion
  slides. Inspect flagged shrinkage and record the chosen repair or retained review reason;
  after slide insertions, use the source map rather than assuming page numbers still align.
- [ ] Compare every table's headers, values, totals, blank calculation cells, and progressive
  steps with the source. Rebuild representable tables as native tables and inspect their PDF.
- [ ] Inspect rendered equations and genetic notation against the source: fractions, chi-square,
  allele superscripts, generation subscripts, and H~0~. Correct misplaced or baseline characters.
- [ ] Compare source animation targets/order with the converted reveals. Inspect final PDF states
  and test click playback in Impress for affected slides, or explicitly record playback as untested.
- [ ] For each unresolved slide, add or retain `@replaceme` and record its source number, specific
  missing feature, and next action. When readable sizing cannot fit, retain the source slide with
  `@replaceme`, the preferred outcome over splitting. Do not make splitting the default repair;
  any split requires human approval.
- [ ] Before clearing any replacement marker, compare the repaired render with the original and
  verify the previously missing content or behavior; record the evidence in the review report.

## Build and hand off

- [ ] Run `source source_me.sh && python3 deck_tools.py lint --require-native
  --native-executable "$(command -v jotdown)" LECTURE_DIR` as one command.
  Save its result and resolve parser/semantic errors.
- [ ] Run `source source_me.sh && python3 deck_tools.py capacity LECTURE_DIR`.
  Inspect each diagnostic and record a repair or slide-specific unresolved finding.
- [ ] Run `source source_me.sh && python3 deck_tools.py build LECTURE_DIR --format all`
  outside the sandbox. Confirm an editable ODP and ODP-derived PDF exist for every deck.
- [ ] Inspect every visible PDF page against the source using
  [the visual review rubric](slide-specs/SLIDE_VISUAL_REVIEW_RUBRIC.md) as assessment guidance. Inspect dense
  text, small diagram labels, tables, and repaired slides at readable size; record problems and
  repairs, then rerender and recheck subsequent edits. Routine conversion review does not require
  per-slide numerical scores; the separate scored review is advisory and runs on demand.
- [ ] Reconcile final ODP authored counts and PDF visible counts with the slide map, hidden flags,
  and added slides. Count remaining replacement markers per deck and list their source numbers.
- [ ] Finish the lecture review report with output paths, validation results, repaired slides,
  unresolved slides, and unperformed checks. Distinguish reviewed draft completion from
  classroom readiness when replacement slides remain.
- [ ] Add a concise conversion/review entry to [CHANGELOG.md](CHANGELOG.md), naming the lecture
  and resulting artifacts; report the review and output paths to the instructor.
