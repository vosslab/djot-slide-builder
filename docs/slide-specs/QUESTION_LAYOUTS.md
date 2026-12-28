# Question layouts

For a worked sequence across slides, see [Teaching with Biology Problems](BPQ_PROBLEMS.md).
For a [refreshable BPQ vote](BPQ_PROBLEMS.md#refresh-an-existing-vote), keep one
`multiple-choice` slide per problem subdeck. Put lasting teaching cues in speaker notes
or adjacent slides because refresh replaces the question and answer slots.

Choose the layout for the teaching task. Keep Djot editable. In ODP, keep authored slide text
editable above transparent objects and slide objects movable; labels integral to a figure can
remain in its image.
The [DJOT_SLIDE_SYNTAX.md](DJOT_SLIDE_SYNTAX.md) layout catalog supplies the complete vocabulary;
[PEDAGOGY_GUIDE.md](PEDAGOGY_GUIDE.md#ask-questions-with-a-purpose) covers teaching sequences.

| Layout | Teaching use | Authored content |
| --- | --- | --- |
| `question-ask` | An occasional question to ponder during the lesson | One H1 question. |
| `prompt` | An icebreaker with examples and suggestions | Optional H1, required `@prompt` and `@examples`. |
| `multiple-choice` | A choice-based problem with a revealed answer | Required `@question` and `@answer`. |
| `talking-points` | A complete talking-point question set with student readings | H1 with the numbered topic name, `@summary`, `@questions`, and `@wikipedia`. |

## Talking-point setup slides

Put each topic's complete assigned questions on one `talking-points` slide. In a lecture deck, place
it after its `subsection` divider and before the teaching slides. Use the numbered topic name on
the question slide. Start `@summary` with `Summary:` and put the full prompt verbatim in
`@questions`. Use one paragraph in `@wikipedia` with three labeled English Wikipedia links.
The reading links use 20 pt type. Dense question text can use smaller type on this slide.
See [TALKING_POINT_DECK_GUIDE.md](TALKING_POINT_DECK_GUIDE.md).

```djot
=== layout: talking-points

# 1. Ancient Biotechnology

@summary

Summary: People used living organisms to change food and drink long before they understood microbes.

@questions

- What were the earliest discoveries in biotechnology?

@wikipedia

Wikipedia: [History of biotechnology](https://en.wikipedia.org/wiki/History_of_biotechnology) &middot; [Food fermentation](https://en.wikipedia.org/wiki/Fermentation_in_food_processing) &middot; [History of beer](https://en.wikipedia.org/wiki/History_of_beer)
```

## Questions to ponder

Use `question-ask` sparingly for a divider-like slide whose central text is a question to ponder.
Write one H1 question. Its editable text is large, bold, centered, and dark red (`#7B1E2B`)
inside an ultra light course-color hexagon with dark course-color corners. The following teaching
slides supply the explanation. Genetics Lecture 04H slide 5 and Lecture 06D slide 43 are examples.

```djot
=== layout: question-ask

# What Are the Parental Phenotypes and Genotypes for a Color-Blind Female?
```

## Open prompts and icebreakers

Use `prompt` for an icebreaker supported by concrete examples or suggestions. The required
`@prompt` slot holds one nonempty paragraph; the required `@examples` slot accepts nonempty
editable paragraphs and lists. An optional H1 supplies the slide title. Both regions are visible
by default. Use sample answers to help students get started. Reserve name, major, and post-grad
introductions for the first third of the semester.

The layout puts the large, bold Red Dark (`#D40000`) prompt in a white rounded card with a
course-color outline. A separate rounded card below it holds dark gray supporting text
(`#333333`) on an ultra light course-color fill. The optional title sits above the cards.
Write ordinary text in the slots to inherit these styles.

```djot
=== layout: prompt

# Icebreaker

@prompt

Is a hot dog a sandwich?\
Is ice cream a soup?

@examples

- Pick one and defend your rule: ingredients, shape, temperature, or how it is eaten.
- Examples: "A sandwich needs two slices." "Ice cream becomes soup when it melts!"
```

## Multiple choice and answers

`multiple-choice` has fixed teaching semantics. `@question` supplies an optional first component
image, an optional prompt, and a visible choice list. `@answer` supplies one or two editable
paragraphs. The layout measures the question, choices, and answer, then places the answer popup
in the available left or right region with its bounded on-click appear reveal. The popup is a
rounded light-gray rectangle with dark-red outline and editable text. Plain `@answer` text inherits
bold dark-red answer styling automatically. Use that default for ordinary answer feedback.
The layout supplies the answer's reveal automatically.

Component figures can use up to 50 percent of the question area when the question and
answer remain at the body-size floor. Dense questions retain the smaller figure allocation.
Answer-shape text receives explicit measured line breaks so Impress keeps it inside the popup.
