# Biotechnology evergreen talking-point slides

## Goal and context

Give each of the 233 question slides its existing numbered topic title, a separate summary, and three visible Wikipedia readings. All seven evergreen files already contain the topic names, including `1. Ethics and Morals`. Use those exact headings and update the authoring guide's generic `15. Questions` example.

## Design philosophy

Use the existing Biotechnology question frame and give each kind of content its own editable text box.

## Scope

- Preserve each numbered title and every question verbatim, including framing, examples, and order. This pass covers the seven evergreen masters.
- Add a dedicated `talking-points` layout with required `@summary`, `@questions`, and `@wikipedia` sections. Place the summary above the questions and the three clickable reading labels below them at **20 pt**, with room for a second line.
- Move the **59 existing summaries** into `@summary` verbatim. Write the **174 missing summaries** as one or two plain-English sentences, using the existing `Summary:` format.

## File scope

| Location | Change |
|---|---|
| `biotech/evergreen/talking_points_set_*.djot` | Apply the layout and add summaries and readings. |
| `slide_lib/` and focused layout tests | Add the required sections, measured text boxes, and clickable links using the existing native renderer. |
| `docs/slide-specs/` | Document the layout and numbered topic-title convention. |

## Milestones

| M | Title | Summary | Goal |
|---|---|---|---|
| 1 | Build the layout | Measure the summary and link regions first, then fit the full question block in the remaining space. | Four separate editable objects for title, summary, questions, and readings. |
| 2 | Update all seven sets | Reuse relevant existing links and fill gaps. Keep non-Wikipedia resources in speaker notes. Use the Three Ideas checker's `resolve()` function to validate and canonicalize every selected destination. Replace invalid or ambiguous destinations. | Exactly three distinct English Wikipedia articles per topic, with **699 link placements** and a live check report under `_temp/`. |
| 3 | Verify the masters | Compare every title and question block against the current Djot. Run strict lint and focused layout tests, then build all seven ODP and PDF exports. Check clickable destinations and inspect the densest slides for clipping and overlap. | All 233 slides retain their titles and full questions, and students can read and click the links. |

*Plan created with `vosslab-skills:modest-plan-drafter`.*
