# Slide color guide

Use this guide for slide color roles, emphasis, and reveal timing. Follow the recorded preferences
in [../HUMAN_GUIDANCE.md](../HUMAN_GUIDANCE.md). Use
[VOICE_GUIDE.md](VOICE_GUIDE.md) for wording and [PEDAGOGY_GUIDE.md](PEDAGOGY_GUIDE.md) for teaching sequences.
The [AUTHORING_GUIDE.md](AUTHORING_GUIDE.md#authority-and-evidence) explains how
to distinguish explicit preferences, established conventions, and observed habits.

## Practical summary

Use color to help students recognize a concept, follow a relationship, or find the current step.
Keep useful distinctions and repeat them consistently. Select fewer incidental words to highlight
when prose becomes busy; preserve meaningful multicolor roadmaps, figures, and comparisons.

Keep announcement explanations in regular dark type. Use the established color on a contact-method
label or another meaningful category, and let spacing and hierarchy organize its details. Choose
emphasis for a specific reading task; preserve the instructor's prose while formatting it.

- Choose hex values from [../COLOR_PALETTE.md](../COLOR_PALETTE.md). Reuse the local
  assignments in [../REPO_COLOR_PALETTE.md](../REPO_COLOR_PALETTE.md).
- Match references to the objects, concepts, or numbered steps they identify.
- Carry associations through the question, explanation, worked calculation, and summary.
- Pair color with words, symbols, labels, position, or shape.
- Check text against its actual background, including filled cells and gradients.

## Preserve source meaning

During conversion, preserve deliberate text color, bold, italics, underline, and capitalization.
These can carry teaching meaning. Standardizing colors does not authorize changing the wording,
answer, example, sequence, or reveal. Follow the
[../SLIDE_CONVERSION_CHECKLIST.md](../SLIDE_CONVERSION_CHECKLIST.md).

Use explicit palette hex colors for new emphasis. Preserve the source's color relationships
when standardizing and investigate uncertain relationships before recoloring them.

## Distinguish color roles

| Role | What color communicates | How to preserve the meaning |
| --- | --- | --- |
| Course theme | Course identity and navigation | Keep bookend/definition accents in the course hue, with light/dark variations. |
| Concept identity | A recurring rule, category, or entity | Reuse its color in labels, equations, diagrams, and callbacks. |
| Procedure step | A place in a method | Keep the same step colors and cross-references on repeated roadmaps. |
| Biological or data identity | A phenotype, chromosome, progeny class, or gene pair | Preserve the source's meaningful mapping through related views. |
| Current focus | The object or change being discussed now | Use a clear outline, arrow, mask, or selective highlight while retaining stable identities. |
| Answer or feedback | A result after students respond | Preserve the intended reveal and include a verbal or symbolic explanation. |

Choose general emphasis accents with the course hue in mind, using colors that remain distinct
from its theme surfaces. Measure foreground/background contrast on the actual surface, including
gradients. Preserve an established concept key while choosing accents for unrelated emphasis.

Use the fixed palette in [../COLOR_PALETTE.md](../COLOR_PALETTE.md) for authored figure colors.
When figures share a role or a concept, reuse its hue and shade across the sequence. Use the
established colors for course navigation and pair figure colors with clear labels.

## Figure shades

Choose the hex value for each hue and shade from [../COLOR_PALETTE.md](../COLOR_PALETTE.md).
Reuse that hue in labels, marks, and fills for the same concept. Use distinct hue families for
categories students need to distinguish and neutrals for outlines and telomere caps. See
[../REPO_COLOR_PALETTE.md](../REPO_COLOR_PALETTE.md) for existing figure-tool behavior.
Use the [image replacement checklist](IMAGE_REPLACEMENT_CHECKLIST.md) when deciding whether
existing artwork needs replacement.

## Distinguish divider levels

Use the instructor's November 10 `section_headers.odp` / `section_headers.pdf` design as the
shape reference and the measured course palette as the color source. The reference's guessed
colors illustrate the roles.

- `section`: dark background, white centered text, and a white rounded frame.
- `subsection`: extra-light full-width center band, medium top/bottom regions, and black centered text.
- `subsubsection`: dark rectangular center panel, light surrounding edges, and white centered text.
- `question-ask`: ultra light hexagon across a dark background, with a centered dark red question.
- `prompt`: Red Dark `#D40000` question on white for 5.53:1 contrast, with dark gray examples
  in an ultra light course-color rounded card below.

Preserve the course accent's hue and saturation, changing lightness. Keep every step in
`black -> dark -> medium -> light -> white` at least 2:1, aiming near `21**(1/4)` (2.14:1).
The theme's Ultra light uses the [shared palette's Extra light grade](../COLOR_PALETTE.md),
90% HSL lightness, while retaining the course accent's hue and saturation. These surfaces
remain recognizably blue, green, purple, or red. Native shapes and title sizes reinforce the levels.

| Course | Dark | Medium | Light | Ultra light | Original HSL saturation |
| --- | --- | --- | --- | --- | --- |
| Genetics | `#1C4470` | `#3177C3` | `#8CB5E2` | `#d6e5f5` | 59.8% |
| Biostatistics | `#0C4F17` | `#158928` | `#1FCC3B` | `#d3f8d9` | 73.5% |
| Biochemistry | `#45405C` | `#78709C` | `#B3AEC7` | `#e3e1ea` | 18.2% |
| Biotechnology | `#861614` | `#DF2D2A` | `#F09B9A` | `#f8d3d3` | 74.0% |

The source of these values is `CourseColorTheme` in
[presentation_theme.py](../../slide_lib/presentation_theme.py). Saturation and hue vary slightly
after rounding to 8-bit RGB. All four steps measure 2.10-2.17:1 across the course palettes.

The header gradient runs from medium to white. Cover metadata uses an ultra light rounded card.
The closer uses a dark background and ultra light THE END text, retaining its white frames/star.
All divider and prompt text/surface pairs meet the 5.5:1 house target.

## Highlight the important reference

Color the words students need to distinguish. A short label can carry color across its full name.
In a longer statement, a compact reference may do enough: color `H~0~` or the term it refers to,
leaving the surrounding explanation comfortable to read. Preserve scientific notation and useful
bold or underline.

Incidental words such as "sample," "organism," and "reaction" do not automatically deserve
color. They may deserve it when they are the concepts being compared. Do not color every technical
word just because it has a palette entry.

An explanation that refers to another concept should use that referenced concept's established
color. For example, a statement about the alternative hypothesis can refer to the null hypothesis
in the null hypothesis's color. The color identifies the reference, not the truth of the sentence.

Use distinct hues from the fixed palette when several concepts need tracking. Reuse established
assignments across related slides and check the distinctions in the rendered figure.

## Carry associations through sequences

Keep recurring concepts consistent across related decks in a lecture. Carry the association into
singular/plural forms, aliases, labels, worked steps, and summary references when they identify
the same concept.

Established examples:

- **Probability rules:** Genetics Lecture 05 uses blue for addition/OR and orange for
  multiplication/AND. Keep the rule names and operators visible. In mixed calculations, color
  each operation according to its own rule, including general and special forms.
- **Procedure roadmaps:** use the recorded step colors and matching colored step references.
  Keep roadmap titles black so the steps receive attention. Reuse the canonical shared roadmap
  rather than maintaining slightly different copies.
- **Three-point testcross:** original parental rows stay green; other pairwise parental rows use
  lime; gene-pair recombinants and results retain their pair colors. The covered gene remains
  gray. A step color and a data-class color are separate roles.
- **Tetrads:** retain PD gold, TT magenta, and NPD green through related formulas and examples,
  following the instructor's labeled-diagram guidance.
- **Banding/chromatin comparison:** use teal `#00775F` for G-bands and heterochromatin,
  and magenta `#C80085` for R-bands and euchromatin. Carry these hues through the comparison.
  Keep stain names and shared processes, such as both forms condensing, in neutral text.
- **Chromosome alterations:** use the full alteration names and the mappings recorded in
  [../REPO_COLOR_PALETTE.md](../REPO_COLOR_PALETTE.md). Chromosome fills identify source chromosomes.
- **Contact options:** preserve green Office hours, red Discord, blue Email, and purple
  Anonymous Google Form, with their nested details. See
  [ANNOUNCEMENT_DECK_GUIDE.md](ANNOUNCEMENT_DECK_GUIDE.md).
- **Assessment schedule** uses light gray for past assessments, red for current assessments, dark
  red for the next class meeting, and black for later assessments. In Genetics, use the same Red
  Dark `#D40000` for current and next-class assessments.

Use the procedure sequence assignments in [../REPO_COLOR_PALETTE.md](../REPO_COLOR_PALETTE.md).
Repeat roadmaps at useful problem and gene-pair transitions.

See the actual shared
[three_point_testcross_steps.djot](../../genetics/evergreen/three_point_testcross_steps.djot)
for a multicolor procedure with cross-references. It illustrates recorded instructor guidance;
its punctuation and line breaks are not universal requirements for new methods.

## Chromosome address colors

Use this key across chromosome-address definitions, examples, comparisons, worked answers,
reference slides, and summaries. Both p and q identify the arm and share orange.

| Address component | Text color | Example in 7q31.2 |
| --- | --- | --- |
| Chromosome | Red `#D40000` | 7 |
| Arm | Orange `#B74300` | q |
| Region | Green `#007A00` | 3 |
| Band | Blue `#003FFF` | 1 |
| Subband | Purple `#A719DB` | .2 |

Color each part of a complete address according to its identity, including repeated prefixes
and range endpoints. Keep the explanation readable in regular dark text; color the relevant
terms when students compare these five components. Preserve the established banded source
figures and their labels.

A question asking students to identify an address's parts can keep that address neutral until
the worked answer. Its response prompts can use the five concept colors. In band-order
questions, apply the same component key to every choice and retain the answer reveal.
Use fixed palette hues for chromosome material in karyotypes, complements, and rearrangements.
Carry each role's color through related figures and use labels to identify chromosomes and arms.

## Preserve questions and reveals

Before students answer, apply concept colors equally to correct and incorrect alternatives.
Avoid introducing a visual key that supplies an answer the student is meant to reason out.
After the response, color can intentionally show the answer, classification, or current worked
step. Keep question, scaffold, and answer states distinguishable.

This distinction does not require stripping color from questions. Colored terms and diagrams can
help students recognize what they are comparing. Preserve an existing reveal instead of judging
its final PDF state as though it had been visible before the question.

When converting, compare question/answer slides and any original animations or masks. Use labels
and more than color alone to distinguish changed conditions. Hints and worked explanations may
be visible teaching scaffolds; their placement follows [PEDAGOGY_GUIDE.md](PEDAGOGY_GUIDE.md).

## Keep theme and content readable

Use explicit black for multiple-choice question stems that cross the course header gradient.
Measure against the gradient under the entire text footprint. Carry component colors in the
choices and explanations over their white content area.

Use black table-header text on light course-colored backgrounds. Explicit cell fills do not
automatically change text color; check headers, colored rows, and total rows together. Distinguish
totals visually and keep numbers readable over their fills.

Preserve meaningful figure colors, such as purple flowers, rather than repurposing them as an
unrelated emphasis scheme. For concepts students must distinguish, the instructor prefers
blue/orange or blue/red over the too-similar blue/purple pairing in that context. This is not a
ban on using purple elsewhere.

Use [../COLOR_CONTRAST_ACCESSIBILITY.md](../COLOR_CONTRAST_ACCESSIBILITY.md) for the contrast
method and house target. Measure the actual foreground/background pair; passing against white
does not prove readability over a colored cell, photo, or gradient. Hue separation alone does not
prove contrast or distinguishability for every viewer.

Keep chosen palette hex values explicit in Djot so slide builds reproduce the same colors.

## Review as a student

- Are the concepts or steps that need tracking easy to find?
- Do repeated colors still refer to the same things through this teaching sequence?
- Is surrounding prose quiet enough to read without erasing useful colorful structure?
- Can words, symbols, labels, or position carry the meaning when colors are hard to distinguish?
- Does the question preserve its intended uncertainty until the appropriate reveal?
- Are text, labels, table fills, and summary references readable in the rendered output?

These questions support the advisory
[SLIDE_VISUAL_REVIEW_RUBRIC.md](SLIDE_VISUAL_REVIEW_RUBRIC.md); they do not create a new build gate.

## Adaptation boundary

The BPQ color guide contributed selective concept highlighting and the distinction between
concept identity and answer clues. Bank shuffling, term-pool assignments, and hue-angle recipes
are assessment-specific and are not slide requirements. Existing instructor mappings remain the
starting point.
