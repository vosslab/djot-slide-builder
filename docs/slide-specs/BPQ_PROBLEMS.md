# Teaching with Biology Problems

Start with the BPQ problem you want to teach. Name what students must **do** with the evidence.
For example, "Use two markers to defend a mass estimate" tells you what to show, what to ask,
and when to uncover the answer.

## Keep one scenario together

**Make the next update easy.** Keep the lecture include stable. For a single MC vote put the variable prompt,
ordered choices and key in one `multiple-choice` slide with `@question` and `@answer`.
Keep durable cues, assumptions, discussion and transfer questions in speaker notes or
neighboring slides. Refer to features students can identify, such as the branch point,
instead of repeating a letter that changes on the next draw. Include a first-line Djot
comment with the generator path and the variant to use. For a new activity, leave enough
information for the next author to repeat the draw or replace it.

- Record the command, options, output filename and any manual changes in the lecture notes.
  Save the exact source record when a random draw cannot be reproduced from a seed.
- For `bpq-refresh`, copy the [text vote](../../prototype/bpq/buffer_ratio.djot),
  [data vote](../../prototype/bpq/half_maximum.djot) or [figure vote](../../prototype/bpq/feedback.djot).
  Update the first comment and asset paths. Supply your own record on the first write.
  The command saves the selected row beside the subdeck as `<topic>.bbq.txt`.
- For [other activities](#update-a-hand-authored-activity), list the fields and figures
  that change together. Include any worksheet or practice deck using the same example.

1. Retain one complete variant. Keep the stem, data, figures, ordered choices and answer key
   together through every step. Never mix draws. For a BPQ chain use its shared setup and all
   relevant parts in order. Treat the chain as one classroom activity.
2. Write one `bpq/<topic>.djot` under the lecture's `djot/` directory. Inherit the master theme.
   Use `assets/bpq/<topic>/` for new art. Image paths resolve from the **master**, even inside
   a subdirectory. Reuse existing lecture assets in place.
3. Insert the activity at the decision point in the lesson. In a manifest use bare `include:`.
   Between slides use this boundary from [Lecture 04C](../../biochem/LECT04/djot/lect04c-electrophoresis.djot).

```djot
=== include: bpq/kaleidoscope_unknown_band.djot
```

4. In the lecture's development notes record the BPQ source path, fixed inputs or seed and
   identifier when available, key with units and tolerance, independent check, adaptations,
   rights and asset recipe. Keep local paths and keys out of the student material. Credit the
   activity visibly with `@citation` and check separate artwork licenses.
5. Build the lecture from local Djot and assets. Regenerate only when intentionally revising
   the case. Check every dependent step again when data change.

## Refresh an existing vote

| What changed? | What to do |
| --- | --- |
| Lecture wording or teaching cues | Edit the subdeck. Keep lasting edits outside `@question` and `@answer`. Refresh replaces both slots. |
| Figure renderer only | Run `bpq-refresh` with the subdeck alone. It reuses the saved HTML and key. |
| BPQ wording, HTML styling or desired variant | [Generate a fresh bank once](../../prototype/SLIDE_DEVELOPMENT_NOTES.md#replace-one-activity). Preview and write from that same file and row. |

The saved record freezes the old HTML. To keep the same data after a BPQ change, reuse
the original inputs or seed and compare the new data, choices and key before writing.
Native text and tables use the slide theme. Check BPQ styling changes for meaning that
needs to be carried over by hand.

Try a preview from the repository root with the saved kinetics record.

```bash
source source_me.sh
deck=prototype/bpq/half_maximum.djot
python3 deck_tools.py bpq-refresh "$deck"
```

For a replacement, use trusted tab-separated Blackboard MC output with one correct
choice. This example uses the third nonblank row of a bank saved as `_temp/new.txt`.
Omit `--item 3` for a single record. Stop after the preview to review the changes.

```bash
python3 deck_tools.py bpq-refresh "$deck" _temp/new.txt --item 3
```

Check the printed context, staged subdeck and any rendered figure in the reported
`_temp/` directory. A figure can change even when the text diff is empty. After review,
apply the same row and check the master.

```bash
python3 deck_tools.py bpq-refresh "$deck" _temp/new.txt --item 3 --write
python3 deck_tools.py lint prototype/bpq_biochemistry.djot
python3 deck_tools.py capacity prototype/bpq_biochemistry.djot
python3 deck_tools.py build prototype/bpq_biochemistry.djot
```

- Each run creates its own directory. To undo a replacement, use the **write run's**
  `previous-*` backups. Restore the subdeck, saved record and any figure together to
  their original locations, dropping the `previous-` prefix. Only existing files have backups.
- The helper replaces the full question and answer slots, including any edits inside them.
  It keeps the leading image reference, other slides, citations and notes. Review those for
  stale assumptions, alt text, labels and numerical clues. Rebuild and check the master.
- Use one plain MC vote per subdeck. For table problems put the question in the last
  paragraph following the table. Check the printed introductory context against the
  evidence slide. For two-column data, copy the paired `bpq-left` and `bpq-right` tables
  in [half maximum](../../prototype/bpq/half_maximum.djot). Refresh replaces rows and
  keeps authored headers, so check units. For an HTML drawing use the first image of
  [feedback](../../prototype/bpq/feedback.djot) as the model. Use a dedicated
  `assets/bpq/<subdeck>/<name>.drawn.svg`. The renderer runs trusted scripts.

## Update a hand-authored activity

For chains, matching, numerical problems and custom layouts, open the included subdeck
and follow its source recipe. Keep the include and subdeck filename stable.

1. Compare the saved example with the new BPQ output. For a wording change, edit the
   affected prompt and check whether the answer still follows. For a visual change,
   recapture the same evidence under a temporary name and compare labels and scale.
2. For a new draw, replace the evidence, prompt, hints, reveals and instructor key
   together. Recheck every part of a chain against the same setup.
3. Search for the figure filename before replacing it. For example, the
   [GFP subdeck](../../biochem/LECT04/djot/bpq/two_dimensional_gel_spots.djot) shares
   `bpq_six_spots.drawn.svg` with a [worksheet](../../biochem/LECT04/gel_activity.md).
   If only the lecture changes, give the new figure its own path in the subdeck.
4. Update the source recipe and [check the finished activity](#check-the-finished-activity).

## Convert by content

Work from individual HTML fields or the underlying scientific data. A generator may need
several of these treatments in one problem.

| What students need | Treatment |
| --- | --- |
| Stem, choices, prompts, labels | Use editable Djot. Keep meaningful emphasis, sequence case and scientific scripts. |
| Values to compare | Use a [native table](TABLE_AUTHORING_GUIDE.md). Repeat row order and a problem-specific `table-group` across steps. |
| Equations and units | Use [Djot math](DJOT_SLIDE_CONTENT.md). Preserve precision through calculations. |
| Gel, pedigree or other drawing encoded in cells | Capture the outer visual including its scale, legend and evidence labels. |
| Existing artwork | Reuse the exact local asset. Check [SVG requirements](SVG_DIAGRAMS.md) and add descriptive alt text. |
| Canvas, photograph or plot | Prefer the original figure. Review a rendered raster at slide size when necessary. |
| Molecular structure | Follow the [Ferrum workflow](BIOCHEMISTRY_IMAGE_TOOLS.md) and check stereochemistry. |
| Unusual interactive content | Identify the essential states, reproduce them from the same data, and document the recipe. |

### Prepare editable text

Save a UTF-8 fragment under `_temp/`. This command prints a draft to standard output.

```bash
source source_me.sh && python3 deck_tools.py bpq-text _temp/stem.html
```

For example, `<p>Estimate the mass of <b>H<sub>2</sub>O</b>.</p>` gives
`Estimate the mass of *H~2~O*.` The helper handles paragraphs, flat lists, inline emphasis,
hex text colors and simple rectangular tables with a header row of `th` cells. It collapses
line breaks to spaces. Check every field against the source, particularly spacing, color
meaning and sequence alignment. Separate unsupported markup into simpler fields or author
the equivalent Djot directly. Keep answer flags and LMS controls out of the prompt.

### Capture an HTML figure

Use only trusted local HTML and a trusted Exam Formatting Tools checkout. The browser runs
authored scripts and can load referenced resources. Install that checkout's Python dependencies,
Playwright Chromium and Poppler (`pdftocairo`) for this operation. Set `--exam-tools` to
override the default sibling checkout under `~/nsh/PROBLEMS/`.

```bash
source source_me.sh
ladder=~/nsh/PROBLEMS/biology-problems/problems/biochemistry-problems/electrophoresis/kaleidoscope_ladder
mkdir -p _temp
python3 deck_tools.py bpq-figure "$ladder/kaleidoscope_table.html" \
  --selector table --output _temp/ladder.svg
```

Choose a CSS selector that matches exactly one visible element. The renderer prints the
element to PDF and converts it to SVG. For a raster result repeat with a new `.webp` path.
The command protects existing files. Inspect the crop, labels, line widths and colors before
placing the reviewed asset in the lecture. This example captures the reference card alone.
An unknown-band problem also needs the exact corresponding lanes.

## Design the interaction

### Preserve the response task

Read the generator's key alongside the rendered question. Some exports carry answers in
their source order. Keep an instructor copy of the mapping when preparing the student view.

| BPQ response | Classroom adaptation |
| --- | --- |
| MC or MA | Keep the displayed choice order. State whether to select one or all that apply. Check every correct choice after relabeling. |
| NUM | Ask for an estimate and units first. Keep the accepted tolerance in notes. |
| FIB or FIB_PLUS | Label each blank. Preserve equivalent answers in notes and debrief each blank in context. |
| MAT or ORD | Separate paired terms or mix ordered items before display. Verify the reconstructed key, including repeated matches. |
| Chain | Reuse the same draw throughout. Map each part's answer indices to its own displayed choices. |

For the BPQ dihybrid, multigene cross, testcross and tetrad chains, keep the common
observations visible while changing the question. A later question may supply a result
that students still need to derive on the previous slide.

### Plan the feedback

Give students a task before the first clue. Ask for an individual choice or written
prediction, a reason, and a chance to revise. In `@speaker-notes` specify a response channel,
time, likely misconception and follow-up. For example, allow 30 seconds alone, then 45 seconds
to compare with a partner or reconsider independently. If answers split, invite competing
reasons and repoll. If most agree, ask someone to defend the reasoning before moving on.

| Task | Classroom sequence and implementation |
| --- | --- |
| Concept check | Use `multiple-choice`. Vote, discuss a tempting distractor, revote, then click for the automatic answer. |
| Figure reading | Keep the figure in one panel. Ask for an observation before an inference. Reveal the decisive feature after the prediction. |
| Numerical estimate | Bracket the value, justify the scale, calculate and check units. Use `=> appear` for the result. |
| Matching or ordering | Give a mixed bank and blanks. Ask pairs to defend the hardest match. Repeat full descriptions with answers in the same rows. |
| Multistep inference | Ask what can be determined now. Add one constraint per click or slide. Retain established facts in place. |
| Error diagnosis | Present a plausible mistake. Ask which observation contradicts it and how to repair it. |
| Transfer | Change one condition and ask for a fresh prediction before showing the next solution. |
| Chain | Prefer the supplied progression when it fits. Repeat the evidence beside each decision. End with an interpretation of the entire case. |

A standalone question can support several decisions. For the [unknown band](../../biochem/LECT04/djot/bpq/kaleidoscope_unknown_band.djot),
ask which lane supplies the scale, which two markers bracket the unknown, then which marker
is closer. Ask why comparing heights directly with the reference card fails. Finish by asking
where a smaller protein would migrate. Stop after a single reveal for simple recall.

## Check the finished activity

- Recalculate the result independently. Verify choice order, every accepted answer, rounding,
  axes, labels and any binning. A plotted position may represent an interval.
- Inspect the first view for clues in titles, alt text, coloring or answer order. Keep the
  evidence accessible without color alone. Check [question layouts](QUESTION_LAYOUTS.md)
  and [teaching guidance](PEDAGOGY_GUIDE.md).
- Run [lint, capacity and build](../USAGE.md) on the master. Inspect ODP reveals and the flat
  PDF. A click reveal can be visible immediately in PDF. For unsolved practice use a separate
  [question-only source](../../prototype/bpq_gel_practice.djot) with no keys or solution notes.
- Compare the [chain exemplar](../../exemplars/bpq_activity.djot),
  [GFP interpretation](../../biochem/LECT04/djot/bpq/two_dimensional_gel_spots.djot),
  [gel classification](../../biochem/LECT04/djot/bpq/protein_dna_gel_matching.djot),
  [matching example](../../exemplars/matching_questions.djot) and
  [deletion walkthrough](../../genetics/LECT12/djot/lect12c_deletion_six_genes.djot).
