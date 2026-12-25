# Slide voice guide

This is the authoritative working specification for slide wording. Your current instructions and
recorded preferences in [../HUMAN_GUIDANCE.md](../HUMAN_GUIDANCE.md) take precedence. Use
[COLOR_GUIDE.md](COLOR_GUIDE.md) for color and [PEDAGOGY_GUIDE.md](PEDAGOGY_GUIDE.md) for teaching sequences.
The [AUTHORING_GUIDE.md](AUTHORING_GUIDE.md#authority-and-evidence) explains how
to distinguish explicit preferences, established conventions, and observed habits.

Original wording examples below come from the instructor-used LECT10 ODP/PDF files, with
source slides, exact quotations, and limitations recorded in
[VOICE_SOURCE_EVIDENCE.md](VOICE_SOURCE_EVIDENCE.md). Observed patterns illustrate the voice;
recorded preferences set authoring choices, and editorial recommendations guide new writing.

## Practical summary

Write direct, concrete scientific teaching in the instructor's recognizable voice. Use familiar
words when they preserve meaning. Preserve the instructor's existing prose and first-person voice.
For new or intentionally revised live slides, give the figure room. Use short cues for where to
look or what to do. Keep useful technical terms, humor, and deliberate emphasis.

- Preserve existing instructor wording during conversion, including useful informal phrasing.
- Write new material plainly; name the particular mechanism, comparison, prediction, or task.
- **Recorded instructor preference:** Use a simple English voice. Many international students
  know the biology but find fancy English idioms difficult. Keep biological terms precise;
  use familiar words and short, direct sentences around them.
- Keep complete questions, problem assumptions, and needed study-reference explanations readable.
- Put spoken context and transitions in `@speaker-notes`.
- Give students enough visible information to solve the problem and study afterward.
- Distinguish actual instructor wording from proposed examples and generated prose.

## Keep statements easy to scan

The original slides use complete sentences as concise teaching points:

- 10B4: "Human somatic cells have 23 pairs of chromosomes" (8 words).
- 10B13: "G-bands are relatively gene poor" (5 words).
- 10D43: "Women with Down syndrome can and do have children." (9 words).

The last example keeps the full subject and emphatic "can and do". Preserve that force when
writing a direct statement. A short label can serve another purpose, as in original 10C4's
"p = petite" and "q = not p." Use the grammatical form that conveys the relationship clearly.

**Recorded preference:** review statements longer than roughly 10-15 words for embedded
definitions, extra modifiers, or several clauses that would read better as separate points.
Allow more room for long subjects and necessary scientific names. This is the instructor's
editorial cue, rather than a limit derived from the source sample. The original 10B15 question
uses 35 words of setup and task; its karyotype context is essential to interpreting the choices.

Use line breaks, bullets, or a term-and-definition arrangement to separate the ideas within the
slide. Preserve causal relationships, conditions, and qualifications, and keep direct short
sentences where they work. The conversion rules below protect established instructor wording.

## Preserve before polishing

Conversion preserves approximately 98% of the original slide prose, allowing minor grammar and
clarity corrections. This is an approximate preservation target, not an exact automated test.
Preserve the examples, questions, explanations, scientific meaning, and relative sequence.
When the instructor requests a visual rewrite, shorten the named live material and move spoken
context to `@speaker-notes`. Keep the on-slide evidence and task students need to respond.

Preserve the instructor's stated coverage, teaching sequence, and repeated visual steps as part
of their voice. Keep originally taught material in the teaching sequence. Use the instructor's
explicit designation when labeling material optional or for later study.

Keep existing first-person instructions, explanations, and announcements in the instructor's
wording, including complete sentences. Apply the preference for short teaching cues to new or
specifically identified verbose material. Preserve the rhythm and personal statements of existing
prose when improving its spacing, hierarchy, or emphasis.

For a voice review, identify LLM-authored additions first and target those passages. Treat
established instructor content as the wording baseline. Apply individual content changes to that
baseline when the instructor specifically requests them.

Retain deliberate ALL CAPS, bold, italics, underline, color, and meaningful punctuation. A
spelling correction is different from replacing an informal question with a formal explanation.
When the original wording works, keep it. Refer suspected scientific errors and substantive
changes to the instructor, respecting any correction already authorized for that task.

New objectives, a missing closing summary, and an optional early definitions slide can be written
from the lecture's existing content under the recorded conversion policy. Other new instructional
material follows the scope of the current request. See
[../SLIDE_CONVERSION_CHECKLIST.md](../SLIDE_CONVERSION_CHECKLIST.md).

## Ground the voice in evidence

These original-slide observations support concrete writing choices. Numbers refer to original
ODP slides, rather than current Djot pages:

| Exact source wording | Original slide | Supported choice |
| --- | --- | --- |
| "Gene density is not highly correlated with chromosome size!!!" | 10C3 | Keep a necessary qualification and deliberate emphasis in a concise statement. |
| "Chromosomes are grouped into 7 sets denoted by letter A to G." | 10C5-7 | Keep a complete teaching statement and useful repetition across a visual sequence. |
| "The CFTR gene is located at position 7q31.2." / "What does 7q31.2 mean?" | 10C11 | Pair a specific setup with a direct interpretation question. |
| "I took great care to make sure it is completely anonymous" | 10A10 | Preserve first-person reassurance in announcements. |
| "I receive 20 emails per day and only check once per day for mental health reasons" | 10A8 | Preserve the personal explanation even when it exceeds the short-word cue. |

[VOICE_SOURCE_EVIDENCE.md](VOICE_SOURCE_EVIDENCE.md) records fourteen checked excerpts, including
longer source prose and the original problem stem. This selected one-lecture sample demonstrates
variation by purpose; it does not establish a universal sentence length or idealize every old slide.

Prefer instructor-authored originals and identified instructor-cleaned material when choosing
examples. A recent import, generated expansion, unusual line break, or inconsistent old title is
not evidence of an intentional preference by itself. Corroborate a proposed rule with recorded
guidance or an established convention before making it mandatory.

## Write to the student

Use direct questions and instructions. "You" suits a task the student performs; "we" suits a
shared assumption or a calculation being developed together. Avoid inventing personal opinions,
anecdotes, or statements attributed to Dr. Voss.

Use concrete nouns and verbs. Name what changes, what is measured, or what students must decide.
Prefer a useful biological explanation to a generic paragraph that could fit any topic. A
citation or caveat belongs visibly when it is necessary to interpret the claim; administrative
provenance and repair history belong in separate review documents.

Original 10C11 names the actual gene and address before asking what the address means. Original
10D43 first states that women with Down syndrome can have children, then asks about their
offspring. These examples support keeping the specific setup and question connected.

## Match wording to purpose

| Slide purpose | Useful wording |
| --- | --- |
| Diagram or visual anchor | Short, direct labels near the objects they identify. |
| Definition or rule | A plain definition, its condition, and enough context to use it. |
| Teaching explanation | Concise statements, phrases, comparisons, and visual relationships for the instructor to explain. |
| Problem statement | The full setup, relevant assumptions, data, and an explicit task. |
| Guided worked step | Name what changed or ask students to attempt the next step. |
| Study reference | Use the `reference` layout for longer explanations such as diagram walkthroughs. [DJOT_SLIDE_SYNTAX.md](DJOT_SLIDE_SYNTAX.md#layout-catalog) |
| Today's agenda | The instructor's deck titles or short topic labels, such as "Natural Selection". |
| Announcement or assignment | Direct instructions with accurate dates, expectations, and course context. |
| Speaker notes | Natural speaking prompts, transitions, explanations, reminders, and expected answers. |

Original 10B13 pairs the short G/R-band comparison with a figure. Original 10C11 gives a setup
and a question, while 10A8 explains a personal contact policy. Match that variation in purpose
when choosing between a label, a complete statement, and a longer explanation.

Preserve meaningful list hierarchy. Prefer a comparison, figure, sequence, or table when that
expresses the relationship better; a real list can remain a list. There is no universal word or
bullet quota, and these choices do not authorize splitting an existing slide.

For agendas, follow the instructor's original examples and reuse their brief topic wording.
Use chapter groupings and scheduled activities where appropriate. Keep explanations and detailed
subtopic lists on the teaching slides. See [ANNOUNCEMENT_DECK_GUIDE.md](ANNOUNCEMENT_DECK_GUIDE.md#todays-agenda).

## Keep the humor recognizable

Preserve useful humor, seriously absurd choices, familiar references, opinions, and asides already
present in the source. The Biotechnology Veridian Dynamics ending is an explicit course-specific
convention; follow [ANNOUNCEMENT_DECK_GUIDE.md](ANNOUNCEMENT_DECK_GUIDE.md).

When writing new humor within the authorized task, keep the science and instructions clear.
An absurd choice can be delivered deadpan and in the same grammatical form as the other choices.
A rhetorical question or brief aside can also carry the voice. Humor is not restricted to
invented names or answer choices, and jokes are not required on every slide.

Use notes for delivery-only jokes or personal reminders. Keep student-facing humor visible when
it is part of the source's intended teaching character.

Original 10C4's "q = not p" and 10C14's "Dewey Decimal System for Genes" are concrete examples
of informal shorthand and a familiar analogy. They support recognizable phrasing without making
humor mandatory or attributing new jokes to the instructor.

## Introduce terms and notation

Use technical vocabulary when it adds precision. Check earlier decks in teaching order before
deciding a term is familiar: mentioning it is different from explaining it. Define essential
terms new to the sequence visibly in the first few slides, before students need them.

Keep definitions in familiar words and pair them with an example or visual when useful:

**mutually exclusive** = **cannot both occur**

Treat notation as vocabulary too. Explain `P(...)` and event labels before using them in
probability examples. Distinguish event placeholders from allele names. Reuse terms
consistently, and explain a new meaning of a familiar word.

Use the repository's native Djot conventions:

- Italicize allele and genotype symbols in prose, headings, tables, and equations: `_A_`, `_a_`,
  `_Aa_`. Ordinary words and answer-choice letters stay upright. Do not infer allele formatting
  from a matching letter alone.
- Render the null hypothesis with a subscript zero, `H~0~`; preserve superscripts and generation
  indices. Native chi-square title notation is `(&chi;^2^)`.
- Label the 5-prime and 3-prime ends of sequences when their direction matters; use the semantic
  monospace role when fixed-width sequence text helps.
- Keep visible spacing on both sides of multiplication signs.
- Use straight ASCII quotes/apostrophes and character references for non-ASCII symbols, such as
  `&alpha;`, `&times;`, or `&#x00BD;`. Let the backend own font selection.

See [DJOT_SLIDE_SYNTAX.md](DJOT_SLIDE_SYNTAX.md) for supported syntax. Blackboard HTML and
PGML conventions do not define this slide format.

## Keep numbers and choices consistent

State what is counted, the relevant units, and any rounding needed to interpret an answer.
Keep units and numeric formats consistent through questions, calculations, choices, and answers.
Use a space between a value and its unit. Do not introduce doubled wording such as "two (2)"
as a universal slide convention.

Avoid switching among fractions, percentages, and decimals while teaching another concept.
Lecture 05D v2 specifically uses fraction glyphs, with 0 for impossible and 1 for certain;
author those glyphs as character references in ASCII source. This scoped choice does not require
converting every course's probabilities to fractions. Counts and genotype ratios keep their
usual forms; teach conversions explicitly when conversion is the objective.

For newly written multiple-choice slides, use a direct question and short, parallel alternatives
of the same kind. Use a natural numeric or scientific order when it helps. If more than one
answer is expected, state the selection task clearly. Avoid a formatting or length difference
that gives away the intended answer. Preserve existing question wording during conversion.

## Write useful titles

Use Title Case for slide titles while preserving acronyms, proper names, gene symbols, and
scientific notation. This differs from sentence-case Markdown documentation headings. Prefer a
short title that fits on one line and identifies the slide's job.

Original title examples, normalized to the recorded Title Case convention:

- Topic: `Number of Chromosomes` (10B38).
- Mechanism question: `How Does SKY Work?` (10B21).
- Familiar analogy: `Dewey Decimal System for Genes` (10C14).
- Explanation question: `Why Is Age a Factor?` (10D19).

Shorten generated titles when useful. Flag a proposed substantive change to an instructor-authored
title rather than silently rewriting it to fit. Remove textbook figure identifiers while keeping
useful captions and diagram content, following the recorded conversion guidance.

## Review the wording

- Can the picture and a short cue direct students' attention while the instructor adds context aloud?
  22D4 asks "Find the attached Trp and the free Ser end."
  [lect22d-translation_5-mutations.djot](../../biol301/LECT22/djot/lect22d-translation_5-mutations.djot)
- Is the original task, scientific meaning, humor, and useful emphasis still present?
- Does each claimed voice pattern have an original-slide example or a recorded preference?
- Does new prose sound direct and specific rather than generic or falsely attributed?
- Can students read the complete problem and its assumptions without access to speaker notes?
- Are unfamiliar terms and symbols introduced before use?
- Are choices, quantities, units, sequence direction, and notation clear and consistent?
- Are spelling, articles, agreement, punctuation, and spacing polished in rendered output?

This review supports [SLIDE_VISUAL_REVIEW_RUBRIC.md](SLIDE_VISUAL_REVIEW_RUBRIC.md); it does
not turn lecture wording into a pytest gate.

## Adaptation boundary

The BPQ voice guide contributed clear tasks, lean wording, parallel choices, and mechanical
polish. Its assessment-specific limits on explanations and hints do not govern a teaching
sequence. Statement-bank clauses, entry-widget rules, mandatory word/digit counts, universal
monospace genotypes, and Blackboard markup are not imported as slide requirements.
