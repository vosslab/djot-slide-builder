# Slide authoring overview

Use this overview for source organization, typography, layouts, and artifact conventions.
The authoritative subject specifications are:

- [COLOR_GUIDE.md](COLOR_GUIDE.md): concept colors, emphasis, continuity, and reveals.
- [VOICE_GUIDE.md](VOICE_GUIDE.md): student-facing wording and preservation of voice.
- [PEDAGOGY_GUIDE.md](PEDAGOGY_GUIDE.md): teaching structure, methods, and study support.

These specifications consolidate the earlier slide style and teaching-methods guides.
Their examples apply across Genetics, Biotechnology, Biochemistry, and other science courses.

For concrete patterns, browse [exemplars/README.md](../../exemplars/README.md).
Its seven short decks pair visual previews with teaching purpose, source credits, alternatives,
and adaptation notes. Copy a deck with its matching local asset folder; use the specifications
below to guide new authoring rather than treating a curated example as a universal rule.

## Authority and evidence

Apply the instructor's current request first, then explicit recorded preferences in
[../HUMAN_GUIDANCE.md](../HUMAN_GUIDANCE.md). The specifications are the working authority for their
subjects; this overview routes authors to them and retains presentation conventions.

When consolidating or extending guidance, distinguish the evidence:

| Evidence | How to use it |
| --- | --- |
| Explicit preference | Preserve its scope, exceptions, and strength. A scoped approval is not general permission. |
| Established convention | Corroborate it with recorded guidance, a settled decision, or identified instructor-cleaned material. |
| Observed habit | Treat it as an example to investigate, not automatically a requirement. |
| Inherited recommendation | Retain useful methods as recommendations; do not attribute them to the instructor without evidence. |
| Supplementary BPQ or research idea | Adapt when compatible and label a new suggestion clearly. |

Prefer instructor-authored originals and instructor-cleaned decks when selecting examples.
A provisional import or generated expansion does not establish instructor approval merely by
being recent. Repetition can suggest a habit; it does not by itself prove intention.

Investigate conflicts before replacing guidance. Use explicit corrections and their context to
resolve them. Keep an unresolved proposal identified as a proposal while retaining established
behavior. Preserve useful explanations and exceptions when moving rules, not just their titles.
Keep "prefer," "usually," and "when useful" distinct from requirements and keep approximate
targets approximate.

The specifications distinguish conversion from new authoring. Improving documentation does not
authorize rewriting slides, adding new scientific content, splitting source slides, or changing
the teaching sequence. Use [../SLIDE_CONVERSION_CHECKLIST.md](../SLIDE_CONVERSION_CHECKLIST.md) for
conversion and [../TALKING_POINT_DECK_RECIPE.md](../TALKING_POINT_DECK_RECIPE.md) for an authorized
annual-source merge.

## Source organization

Keep [Biology Problems activities](BPQ_PROBLEMS.md) in the lecture's `djot/bpq/` directory.

Maintain canonical Djot with reachable local assets. ODP and PDF are generated delivery artifacts.
Keep large lectures divided into their established decks and cohesive chapter files; use includes
instead of duplicate shared slides. Do not merge decks solely for tidiness.
Keep visible slide-number footers off the slides, following the instructor's recorded preference.
[DJOT_SLIDE_SYNTAX.md](DJOT_SLIDE_SYNTAX.md) covers includes, layouts, slots, and speaker notes.
[DJOT_SLIDE_CONTENT.md](DJOT_SLIDE_CONTENT.md) covers blocks, formatting, tables, equations, and reveals.
Use [TABLE_AUTHORING_GUIDE.md](TABLE_AUTHORING_GUIDE.md) for native table selection, worked examples,
and the maintained demonstration deck.

Content-deck bookends and their teaching purpose are specified in
[PEDAGOGY_GUIDE.md](PEDAGOGY_GUIDE.md#give-each-deck-a-structure).
Weekly announcements follow [ANNOUNCEMENT_DECK_GUIDE.md](ANNOUNCEMENT_DECK_GUIDE.md).

For figure replacement and source matching, see
[IMAGE_REPLACEMENT_CHECKLIST.md](IMAGE_REPLACEMENT_CHECKLIST.md). For raster sourcing, editing,
and review, see [RASTER_IMAGE_GUIDE.md](RASTER_IMAGE_GUIDE.md).
Apply the [scientific illustration standard](SCIENTIFIC_ILLUSTRATION_STANDARD.md) when creating
or reviewing scientific figures. See the [biochemistry image tools](BIOCHEMISTRY_IMAGE_TOOLS.md)
for chemistry generation, protein rendering and motion, and biology drawing recipes.

### Slide development notes

Use `@speaker-notes` in Djot for oral explanations, questions, transitions, and delivery cues.
Use `@citation` for a credit or reference that should appear on the slide.

Keep author-facing source references, data provenance, and slide-design decisions in
`SLIDE_DEVELOPMENT_NOTES.md` beside the decks. Create the file when the directory has notes
worth keeping. Group entries under the deck filename and identify each relevant slide by title
or stable identifier. Link to existing import reports, slide maps, and detailed source records.
The Markdown file is maintained by authors and stays outside the build.

Record figure-specific reasoning in the [Python recipe](https://github.com/vosslab/svg-creative-tools/blob/main/docs/SVG_TOOLKIT.md#name-and-place-recipes)
where it can guide the next change.

## Cover and layout conventions

Use the leading heading for the lecture number and letter or the course code. Follow it with a
topic, an optional chapter, Dr. Neil Voss, and the teaching date when applicable. Cover
validation reads these fields from the slide itself.

- Numbered lectures use the teaching date including the year.
- Reusable materials use the course code, such as `BIOL 301` or `BIOL 301 Lab`, and may omit the date.
- For a known chapter, put the topic and chapter on separate lines or use `Chapter ##: Topic`.
  Verify the chapter in the course sequence.
- Use `Announcements` as the topic of a dated announcements cover. Omit the chapter.
- Keep taglines and vertical-bar separators off covers.

For example, a known-chapter cover can have these separate lines: Lecture 05D, Probability
Concepts, Chapter 5, Dr. Neil Voss, and Sept 29, 2026. This illustrates the format, not a rule that
every deck needs five fields. The detailed authority is [../HUMAN_GUIDANCE.md](../HUMAN_GUIDANCE.md#slide-1-title-slide).

Use supported layouts for recurring jobs. The shared `bookend` layout serves Learning Objectives
and Key Takeaways; `definitions` gives terms a recognizable frame. Keep their shared angular frame,
opposite-corner symmetry, and light/dark accents in the selected course hue. `section`, `subsection`,
and `subsubsection` use the course's framed, banded, and inset transitions. Use `question-ask`
sparingly for one question to ponder in a pale hexagon with dark corners. Icebreakers use `prompt`
with required examples inside a pale rounded card. These decorations remain
native master shapes in the current exporter. Keep Djot editable and slide text selectable in
PDF; choose the simplest decoration implementation that reproduces the reference appearance.
The `reference` layout supplies its gray outline and later-study footer, described in
[PEDAGOGY_GUIDE.md](PEDAGOGY_GUIDE.md#keep-explanations-visible).

## Typography and visible URLs

The backend owns font-family selection. Use semantic formatting in Djot rather than font-name
overrides. Its established roles are:

- Atkinson Hyperlegible Next for ordinary text, including titles and prompts.
- Atkinson Hyperlegible Mono when fixed-width text helps.
- IBM Plex Sans Condensed for narrow text, including visible URLs.
- Backend-selected supporting fonts for missing glyphs and mathematics.

Use readable type, clear hierarchy, sensible margins, and preserved image proportions.
The visual rubric uses 36 pt titles, 28 pt body text, and a repository-owned readable floor.
Keep essential diagram labels and captions readable at the intended viewing size. Review a slide
at classroom distance or its normal Zoom display size, not only enlarged on the author's screen.

Show complete clickable destinations as visible URLs, with helpful context alongside them.
URLs start at 80% of surrounding text size and can shrink independently down to 12 pt. Move an intact
URL to the next line when needed; flag one still too wide. Preserve the full address and target,
including an explicit link whose display differs from its target. Do not insert spaces, hide
the address behind "Read online," or force ordinary prose to shrink with it.

Resolve crowding within the authorized task. Balance line breaks and preserve instructor wording;
do not treat generic advice to shorten text or split slides as conversion permission.
[VOICE_GUIDE.md](VOICE_GUIDE.md) owns title case, notation, and wording by purpose.

## Editable artifacts and review

Keep titles, body text, tables, links, definitions, and reference text editable in Djot and
editable in ODP.
Place decorative frames behind text with no fill where needed so borders do not obstruct copying.
Equations remain editable in Djot; their MathJax SVG output is an established exception to native
text inside the presentation. Use the figure-plus-labels pipeline for actual figures, keeping
titles, captions, and ordinary prose native.

Choose hex values from [../COLOR_PALETTE.md](../COLOR_PALETTE.md) and local mappings from
[../REPO_COLOR_PALETTE.md](../REPO_COLOR_PALETTE.md). See [COLOR_GUIDE.md](COLOR_GUIDE.md) for
their application on slides.
Use [SLIDE_VISUAL_REVIEW_RUBRIC.md](SLIDE_VISUAL_REVIEW_RUBRIC.md) for advisory rendered review;
source checks do not prove classroom quality, editability, or playback.

Commands and validation lanes are in [../USAGE.md](../USAGE.md) and [../DEVELOPMENT.md](../DEVELOPMENT.md).
Run any command that can invoke LibreOffice outside the sandbox on this macOS host. Keep temporary
source comparisons and review artifacts in root `_temp/`.
