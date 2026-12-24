# Djot slide syntax

Djot is the one authored source for a lecture. Each source slide compiles to one editable native
ODP slide. Hidden source pages remain native hidden ODP pages. Convert legacy ODP and PPTX slides
to Djot before including them in a build.

Run `source source_me.sh && python3 deck_tools.py lint SOURCE` with one or more deck files or
directories. Lint uses the repository's presentation parser and checks layout rules, includes,
links, and assets. Use `capacity` for fit diagnostics and `build` to compile and export the slides.

The catalog uses the twelve built-in Impress layouts, with author-facing names where that makes a
teaching choice clearer, plus explicit project layouts. LibreOffice documents the built-ins in
its [Slide Layout help](https://help.libreoffice.org/latest/en-US/text/simpress/01/05080000.html).
The additional `image-comparison` layout and self-contained SVG components are documented in
[SVG_DIAGRAMS.md](SVG_DIAGRAMS.md). Bold, underlined definition terms use
`[*Term*]{underline=true}`; optional semantic color uses `[*Term*]{color=blue underline=true}`.

See [DJOT_SLIDE_CONTENT.md](DJOT_SLIDE_CONTENT.md) for content blocks, text formatting, tables,
equations, and reveals.

Use Title Case for all slide titles. Preserve standard spelling of acronyms, proper names,
gene symbols, and scientific notation.

## Movie Slide Maker pages

Generate every new film-profile slide in Movie Slide Maker. Set up its local `tmdb_key.yml`, then
run the CLI from the Movie Slide Maker checkout with an IMDb link, ID, or title.

```bash
cd ~/nsh/SLIDES/movie-slide-maker
source source_me.sh && python3 make_movie_slide.py --djot
```

Use the generated Djot as the source for film profiles. Copy it and the WebP poster beside the
lecture master, then include the Djot file.
If the pair lives in an assets subdirectory, give the poster link an explicit `repo:` path.
Keep event details and activities on their own Djot slides. The generated slide has this form.

```djot
=== layout: movie-panel

# Movie Title (2026)

@body

- Movie synopsis and available details.

@poster

![Movie Title (2026) poster](movie_2026_poster.webp)
```

## Teaching layouts

Use the same `bookend` layout for opening learning objectives and closing key takeaways.
The author supplies the appropriate title; both use the same outline and content geometry.
These are live teaching slides. They do not receive the reference-only footer.

```djot
=== layout: bookend

# Learning Objectives

@body

- Distinguish parental and recombinant progeny.

=== layout: definitions

# Concepts in genetic linkage

@body

- Parental type: allele configuration is the same as the parents in a cross.
  - A nested example remains ordinary text.
- Recombinant type: allele combinations differ from the parental chromosomes.

=== layout: bookend

# Key Takeaways

@body

- Crossing over produces recombinant gametes.
```

In `definitions`, top-level list entries use `Term: explanation`. The parser applies bold and
underline to the term before text measurement and ODP export. Existing entries that start with
`*Term*` or a styled bold term also receive underline automatically. Nested examples retain their
authored formatting. An entry without a term boundary is a source-located error. Keep longer
explanations on ordinary teaching slides or in lecturing notes.

The layouts inherit the deck's course theme and preserve standard title/body geometry. Their
editable angular frames remain behind the text. Both use 16-unit bands that extend inward from
the original outer edge, with paired diagonal breaks at opposite corners. Long bands use the course
accent, and matching corner accents use its pale tint. The neutral gray `reference` layout retains
its later-study footer.

## Deck color theme

Put one optional `color-theme` line before the first layout directive. The value applies to the
whole deck. Omission uses `genetics` for compatibility with the existing lecture corpus.

```djot
color-theme: biochemistry

=== layout: title-slide

# Lecture 04A
```

Use one of the four course names:

| Value | Course color | Readable accent |
| --- | --- | --- |
| `genetics` | Blue | `#24578F` |
| `biostatistics` | Green | `#127622` |
| `biochemistry` | Purple | `#6B638F` |
| `biotechnology` | Red | `#C9211E` |

The selected theme controls the top band, links, table headers, cover accents, section dividers,
and the closer. Keep the line exact and unindented. A duplicate, an unknown value, or placement
after the first layout is an error.

Each course defines dark, medium, light, and ultra light colors in the
[course palette](COLOR_GUIDE.md#distinguish-divider-levels). The three divider layouts combine
them into distinct frames, full-width bands, and inset panels; `question-ask` uses an ultra light hexagon.

## Chapter files and includes

A one-line Djot comment on the first line, such as `{% Include this fragment directly. %}`,
stays in the source and does not appear in the deck.

A large lecture can use a small master `.djot` file containing ordered chapter includes:

```djot
color-theme: biotechnology

include: set4_opening.djot
include: set4_chapter_12.djot
include: set4_chapter_13.djot
include: set4_summary.djot
```

Each chapter contains complete slides with the ordinary `=== layout:` and `@slot` syntax.
Build, lint, and inspect capacity using the master filename. Its filename also names the combined
ODP/PDF. Folder commands select the master once and omit its included files as separate decks.
Lint follows includes from the master. Diagnostics retain chapter filenames and physical line
numbers.

The include contract is deliberately small:

Keep introductory and closing slides in the main file by inserting an include block between
slides. Unlike a bare manifest line, `=== include:` is an explicit slide boundary:

```djot
=== include: lect07b2-one_great_idea.djot
hidden: true

=== layout: one-panel
# Back to the main deck
```

Reusable slides shared across courses live in root-level `evergreen/`. Dated material shared
across courses, such as podcast episodes, lives in `shared/`. Course-specific reusable content
stays in folders such as `genetics/evergreen/`. Use explicit repository-relative includes:

```djot
=== include: repo:evergreen/youtube_channel.djot

=== include: repo:shared/stump_the_vibe_coder/Iyz6WX2r8Rg.djot

=== include: repo:genetics/evergreen/exam_guidance.djot
hidden: true
```

The same form is used for quiz guidance, first-week assignments, evaluations, and constant
course information. Set the quiz include's `hidden: false` when a quiz is this week or next
week. Each weekly master controls its own groups without changing the shared source.

The optional `hidden: true` hides every slide in that include, including nested chapters.
Set it to `hidden: false` or remove it to restore the chapter's own slide visibility.
Individually hidden slides remain hidden. Included slides stay editable in ODP and are omitted
from PDF when hidden. Include blocks contain only the path and optional visibility metadata.

- A manifest contains optional leading `color-theme` metadata, blank lines, and exact unindented
  `include: <relative.djot>` lines. Put opening and closing slides in their own files; do not mix
  layout directives with include lines in a manifest.
- Ordinary include paths are relative to the containing file and stay inside the master directory.
  A `repo:` prefix resolves from the project root, enabling course-wide evergreen
  sources. Only UTF-8 `.djot` files are accepted. Absolute paths, `..`, backslashes, missing files,
  and symlinks escaping the allowed tree are rejected. Includes use no network lookup, glob
  expansion, or executable source code. Root discovery searches upward from the source's containing
  directory for a `deck_tools.py` file and `slide_lib` directory, then falls back to the current
  working directory.
- Nested manifests are supported up to 32 levels. Circular includes fail at the offending
  directive. Repeating a chapter deliberately repeats its slides in the combined deck.
- The master controls the course theme. Chapters inherit it when omitted; an explicitly different
  chapter theme is an error. Keeping a matching theme on a chapter also supports standalone builds.
- Shared images use a repository-relative asset path under `repo:evergreen/`, `repo:shared/`,
  or the course's evergreen directory.
  Use raster images or SVGs for components. Author slide text in Djot and save document visuals
  as image assets before building. Use ordinary reading links for Office files and PDFs.
  Lint, measurement, and ODP packaging use the same resolver. Ordinary image paths remain relative
  to the master file's directory. Keep sibling
  chapter files beside the master when they share its `assets/` directory. Moving slides between
  those files does not require changing image paths. A chapter in a subdirectory still uses the
  master image base when included.
- `include:` inside a slide's notes or prose is ordinary text, not a file-loading instruction.

These local input rules implement ASVS 2.1.1, 2.2.1, and 5.3.2. This is a trusted local authoring
workflow, not a public upload service. If include validation fails, correct the reported path,
theme, or cycle before rebuilding; a partial lecture is not accepted.

## Slide framing

Begin every slide with one exact, unindented layout directive. After optional deck color metadata,
the first layout directive begins the first slide and the next directive begins the next slide.

```djot
=== layout: one-panel

# DNA replication

@body

- Templates guide complementary base pairing.
- Each daughter duplex has one original strand.
```

Use an exact `@slot` line to enter a named layout region.  Every named slot appears once.  Content
before a slot is global content; it supplies titles, subtitles, or root content only when the
chosen layout accepts it.  Keep ordinary prose and lists in normal Djot form; a layout directive
and a slot directive are short, whole lines.

## Mixed content in one panel

A panel is a region for a sequence of blocks, not a single-object container. Put a question
image, ordinary text, and a diagram together in `@body` when they form one top-to-bottom
explanation. The compiler places all three automatically; no manual text-box positioning or
new layout is needed.

```djot
=== layout: one-panel

@body

![Question](assets/question.png)

- How many different ways can we get 4 boys and 3 girls? 35 ways!!!

![Arrangements](assets/arrangements.svg)
```

Blocks retain their authored order. Text stays editable native text; PNG and SVG remain separate
component assets. An image containing the question or heading can be the first body block without
an additional title. The same grouping works inside a named region of another supported layout.

**Choose regions for teaching relationships, not object counts.** A sequential question, sentence,
and figure often work better in one panel than in equal-height stacked panels. Shared flow lets
the measured content use the available height, with independent image scaling and half-point
font selection. LECT07B slide 24 is the reference example: its PNG, sentence, and SVG are more
prominent together in one panel than divided across stacked panels.

Keep separate regions when side-by-side comparison, independent groups, or a spatial relationship
carries meaning. One panel is a strong candidate, not a universal replacement for multiple panels.
Review embedded figure labels as well as the overall fit. If readability bounds cannot be met,
use `@replaceme` and recommend splitting; preserve the original prose and unresolved source facts.

Use the [image replacement checklist](IMAGE_REPLACEMENT_CHECKLIST.md) when a slide needs replacement
artwork.

## Slides needing replacement

Put an exact, unindented `@replaceme` line after the layout directive, before headings, notes,
or named slots, when the existing slide cannot be faithfully represented in Djot. It works with
every layout. The converting agent makes this decision; the marker is not a request for human
judgment or a flag for routine content updates.

```djot
=== layout: one-panel
@replaceme

# Diagram needs reconstruction

@body

The editable source content remains here.

@speaker-notes

Ask students to explain the relationship shown in the diagram.
```

The marker adds a large red **REPLACE ME** watermark above the slide content in ODP and PDF.
Its white backing keeps it obvious on dark surfaces. Content, layout, notes, and reveals remain
editable underneath. Remove the marker after review and rebuild to clear the watermark.

The marker applies only to its slide. It can precede or follow `hidden: true`; a hidden marked
slide retains the warning in ODP and stays out of the PDF. Duplicates, indentation, trailing prose,
and placement after content are errors. Inside fenced code or `@speaker-notes`, it remains literal text.
The marker does not fill required slots or bypass source validation, image checks, or capacity.

New ODP imports add `@replaceme` to slides with nonempty `review_reasons`. The adjacent
`import_report.json` retains the reasons and original source evidence for human review.

## Slide citations

Use one optional `@citation` region on any slide layout. It accepts ordinary text paragraphs,
inline emphasis, and clickable URLs or links. Keep citations short enough to read at footer size. Compact instructional keys/legends may
also use this footer to leave the main panels available for the current comparison or calculation.
The region ends at the next slot, `@speaker-notes`, or slide boundary. It does not replace a layout slot.

```djot
=== layout: two-panels

# Tutorial overview

@left

- A short memory cue.

@right

A comparison or illustration.

@citation

Author (2026). _Article title._ https://example.org/article
```

Citations appear as editable condensed text in the bottom margin. Ordinary text starts at 14 pt;
visible URLs start at 80% of surrounding text size and fit independently with a 12 pt floor.
Normal layout slots retain their full space.
Longer citations fit the margin by reducing type; capacity reports flag sizes below 12 pt.
On dark section/closing slides, a white footer strip keeps the citation readable. Reference-only
slides move their existing reference label slightly upward to keep it separate from the citation.
Empty or duplicate citations fail validation. Images, tables, lists, equations, and reveals belong
in the main slide content, not in `@citation`. Citation paragraphs may use native sub/superscripts.

## Instructor notes

Use `@speaker-notes` for speaking prompts, explanations, and reminders for lecturing.
Record provenance and authoring decisions in [slide development notes](AUTHORING_GUIDE.md#slide-development-notes).

Use one optional `@speaker-notes` section on any slide. It continues until the next exact named-slot
directive, such as `@body` or `@answer`, the next `=== layout:` line, or the end of the file.
The next slot must belong to the chosen layout; `@section` is not a slot name.

```djot
=== layout: one-panel

# DNA replication

@speaker-notes

Ask students which strand serves as the template.
- Pause for discussion before explaining the answer.

@body

- Each daughter duplex has one original strand.
```

Place notes after the title and any `hidden` metadata, before or between named slots, or at the
end of the slide. Notes do not replace required slots. Use an exact, unindented `@speaker-notes` line;
duplicates are errors. An empty notes section is allowed as an authoring placeholder.
Update older decks by replacing each `@notes` directive with `@speaker-notes`.

Notes are plain text: line breaks and internal blank lines remain, and leading/trailing blank
lines are omitted. Complete character references such as `&alpha;` decode once. Bullet markers,
inline markup, links, images, and action-like lines remain literal text. Code fences are also
literal in notes; they do not protect a following slot or slide directive from ending the section.
A `@speaker-notes` line inside a visible fenced code block remains part of that code example.

Notes become editable speaker notes in the ODP, including on hidden slides. They do not occupy
slide space or affect capacity checks. The normal PDF export excludes notes and notes pages.
The editable ODP retains them; distribute the PDF when students should receive only slide content.

## Hidden slides

Keep optional or previously hidden material in source with `hidden: true` after the layout line:

```djot
=== layout: one-panel
hidden: true

# Optional review

@body

- Material to keep for a future lecture.
```

The metadata is one exact, unindented line before any heading, slot, or other content. Blank lines
may surround it. Accept only lowercase `true` or `false`, without a semicolon. Duplicate metadata,
invalid values, and metadata after content are errors. Inside a fenced code block it is ordinary
code text.

Omission or `hidden: false` makes the slide visible. Change the value or remove the line to restore
the slide at its existing source position. This setting belongs to one slide and never carries
forward to the next slide.

Hidden slides and their assets remain in Djot, receive the same structural and asset lint checks,
and compile to native hidden pages in ODP. Capacity inspection includes them. PDF export explicitly
excludes hidden pages, and LibreOffice omits them from classroom slideshow playback. An entirely
hidden deck can be imported and linted, but a build reports no visible slides. ODP import preserves
all source slides in order and emits `hidden: true` for hidden pages.

## Heading placement

`#` is the level-one slide title in title-bearing layouts.  In `section`, it is instead the centered
text in that layout's only outline box on the dark transition surface.  `##` is a subtitle on
`title-slide`, `section`, `subsection`, and `subsubsection`. The `theend` layout accepts exactly
one level-one `THE END` heading.
Inside a named content slot, `##` is that slot's optional local heading. Other heading levels have
no native slide destination.

### One-panel without a title

Omit the root `# Heading` when a one-panel slide has no title. Its body starts at the
normal top content margin and expands upward into the title area; no empty title
placeholder is created. Ordinary paragraph/list content is vertically centered at
the standard body size, retaining its horizontal alignment. Mixed media retains its
source-order layout. This uses the existing layout, not a separate titleless layout.

```djot
=== layout: one-panel

@body

Content using the full available height.
```

## Layout catalog

The catalog includes LibreOffice-backed layouts and intentional project layouts such as
`multiple-choice`, `question-ask`, `prompt`, `gallery`, `big-image`, and `theend`. "Root" means ordinary content may appear
outside a named slot; required named slots still appear where listed.

| Djot layout | Impress layout and AutoLayout | Slots | Root | Choose it when |
| --- | --- | --- | --- | --- |
| `blank` | Blank, `AUTOLAYOUT_NONE` | none | no | You need an intentionally empty teaching pause. |
| `title-only` | Title Only, `AUTOLAYOUT_TITLE_ONLY` | none | H1 plus ordinary root body | A title introduces flexible editable text, lists, component images, or one table below when no panel layout fits. |
| `title-slide` | Title Slide, `AUTOLAYOUT_TITLE` | none | title/subtitle only | You are opening a lecture or major presentation. |
| `one-panel` | Title, Content, `AUTOLAYOUT_TITLE_CONTENT` | `body` | yes | One coherent explanation, outline, table, or contained component image needs the full content area. |
| `bookend` | Title, Content, `AUTOLAYOUT_TITLE_CONTENT` | `body` | yes | Learning objectives and key takeaways use a symmetric course-colored frame with ordinary one-panel content space. |
| `talking-points` | Custom | `summary`, `questions`, `wikipedia` | no | Numbered topic title, one summary paragraph, full editable questions, and one paragraph with three distinct English Wikipedia links. |
| `definitions` | Title, Content, `AUTOLAYOUT_TITLE_CONTENT` | `body` | yes | Definition entries receive automatic bold, underlined terms inside a course-colored frame. |
| `reference` | Title, Content, `AUTOLAYOUT_TITLE_CONTENT` | `body` | yes | One-panel study material with an unfilled light gray border and automatic reference-only footer. |
| `section` | Centered Text, `AUTOLAYOUT_ONLY_TEXT` | none | title/subtitle only | A dark framed chapter transition needs one prominent centered heading and little else. |
| `theend` | Centered Text, `AUTOLAYOUT_ONLY_TEXT` | none | `# THE END` plus an optional root image | You are closing a lecture with the framed native closer. |
| `subsection` | Centered Text, `AUTOLAYOUT_ONLY_TEXT` | none | title/subtitle only | An extra-light center band with medium top/bottom regions marks a topic within a chapter. |
| `subsubsection` | Centered Text, `AUTOLAYOUT_ONLY_TEXT` | none | title/subtitle only | A dark inset panel with light surrounding edges marks a subdivision within a topic. |
| `two-panels` | Title, 2 Content, `AUTOLAYOUT_TITLE_2CONTENT` | `left`, `right` | no | Two related ideas, figures, or comparisons belong side by side. |
| `movie-panel` | project custom | `body`, `poster` | optional H1 | Movie text fills the left beside a narrower 2:3 poster area on the right. |
| `one-plus-two-panels` | Title, Content over 2 Content, `AUTOLAYOUT_TITLE_CONTENT_2CONTENT` | `left`, `top-right`, `bottom-right` | no | One broad idea pairs with two stacked supporting items. |
| `two-plus-one-panels` | Title, 2 Content over Content, `AUTOLAYOUT_TITLE_2CONTENT_CONTENT` | `top-left`, `bottom-left`, `right` | no | Two stacked supporting items pair with one broad idea. |
| `stacked-panels` | Title, Content over Content, `AUTOLAYOUT_TITLE_CONTENT_OVER_CONTENT` | `top`, `bottom` | no | The reading sequence is top to bottom. |
| `two-over-one-panels` | Title, 2 Content over Content, `AUTOLAYOUT_TITLE_2CONTENT_OVER_CONTENT` | `top-left`, `top-right`, `bottom` | no | Two related upper items lead to one shared conclusion or figure. |
| `four-panels` | Title, 4 Content, `AUTOLAYOUT_TITLE_4CONTENT` | `top-left`, `top-right`, `bottom-left`, `bottom-right` | no | Four comparable items form a compact 2 by 2 teaching grid. |
| `image-comparison` | project custom | `top-left`, `top-right`, `bottom-left`, `bottom-right` | title only | Two diagrams above two independently editable captions; captions determine the shared lower row height. |
| `six-panels` | Title, 6 Content, `AUTOLAYOUT_TITLE_6CONTENT` | `top-left`, `top-center`, `top-right`, `bottom-left`, `bottom-center`, `bottom-right` | no | Six short, comparable items need a 3 by 2 grid. |
| `multiple-choice` | project custom | `question`, `answer` | no | You are asking a closed question with visible choices and a revealed answer. |
| `question-ask` | Centered Text, `AUTOLAYOUT_ONLY_TEXT` | none | one H1 question | An occasional divider-like pause gives students one question to ponder. |
| `prompt` | project custom | `prompt`, `examples` | optional H1 | You are opening an icebreaker or discussion with a prominent question and visible examples. |
| `gallery` | project custom | `gallery` | title only | Two through six component images are the teaching focus. |
| `big-image` | project custom | `image`, `caption` | no | One focal image needs the main page area with a short bottom caption. |

`section` uses a large centered white title on dark color, inside a rounded white frame.
`subsection` uses a smaller black title in a light full-width band with medium color above/below.
`subsubsection` uses a smaller white title inside a dark rectangular panel with light surrounding
edges. Each accepts a `#` heading and optional `##` subtitle lines. The colors retain the course
accent's hue and saturation. Successive dark/medium/light steps and their black/white endpoints
meet 2:1 background separation; actual title/surface pairs exceed 5.5:1.

For `two-panels` with an image and text, place either kind in `@left` and the other in `@right`.
Vary the image side through the deck, alternating on consecutive image/text slides. Express the
placement in these existing slots; the compiler renders the sides exactly as authored.

### Portrait image panels

The `movie-panel` layout places a portrait image beside
editable text. Put the text in `@body` and exactly one image in `@poster`. The 2:3 image slot uses
containment to keep the image's aspect ratio. Create film profiles through
[Movie Slide Maker](#movie-slide-maker-pages).

A body or panel may contain paragraphs, lists, component images, and one table together.
The compiler lays out mixed table content vertically in source order. An optional local heading
comes first; use separate slots for multiple tables.

`section` and `title-only` are deliberately different.  `section` is `ONLY_TEXT`: one centered,
Subtitle-style outline box, no title placeholder, and a `#` heading becomes that centered text.
Use it for a divider.  `title-only` is `TITLE_ONLY`: it has a top title placeholder and a native
blank region below.  It begins with one `#` heading; following root paragraphs, lists, component
images, or one table become ordinary editable native objects in source order.  That body region is
not an invented content placeholder, so use `one-panel` when its native outline placeholder is
the useful semantic surface.

`theend` selects a dedicated closer through its layout name. It requires one exact `# THE END`
heading. A single component image may follow the heading; the closer keeps its two large editable
ultra light text lines on a dark background and places the image on the right side of its framed
surface.

Use the dedicated `theend` layout for a final closer:

```djot
=== layout: theend

# THE END
```

Add one component image after the heading when the closer needs a final teaching figure:

```djot
=== layout: theend

# THE END

![Designed protein folds](assets/protein-folds.png)
```

The layout requires exactly that one heading and renders the words as two giant centered editable
text lines. A native LibreOffice vector star sits inside the D; it is decoration rather than a font
character. Every authored character in the ODP and derived PDF remains a font-backed glyph. The
layout never rasterizes lettering.

Use `big-image` for a single focal image and an editable caption. Longer captions can extend
downward into the lower margin without moving or shrinking the image allocation. Short captions
retain their usual geometry, and slides with `@citation` reserve that footer. Captions start at
22 pt. The capacity report flags a caption only when it needs less than 15 pt.

```djot
=== layout: big-image

@image

![Blackboard Discord signup page](assets/discord-signup.png)

@caption

Sign up for the course Discord server through Blackboard.
```

Place an arrow or transparent outline directly after the image when it annotates that image. The
four numbers are percentages of the image content actually displayed after aspect-ratio fitting.
An arrow uses start x, start y, end x, and end y. An outline uses x, y, width, and height. Every
coordinate must remain from 0 through 100, and an outline must stay inside the displayed image.

```djot
=== layout: big-image

@image

![Gel lanes](assets/gel.png)

{color=red}
arrow: 15 20 80 65

=> appear
{color=green}
outline: 35 25 30 35

@caption

The arrow identifies migration; advance once to reveal the sample region.
```

The shapes remain editable LibreOffice vector objects. Omit `color` to use the deck accent. This
first version accepts only one-ended `arrow` and no-fill `outline` records owned by the single image
in `big-image`; it does not expose page coordinates or a general drawing language.
