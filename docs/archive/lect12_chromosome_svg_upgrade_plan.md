# Plan: Upgrade the chromosome schematics in Genetics LECT12 B-E

## Context

The production decks use the earlier shared chromosome drawing API. Later prototype recipes
model chromosome material, copies, and rearrangements explicitly. B-E contain 42 candidate
figures across 64 placements, including 15 with direct prototype counterparts.

## Objectives

- Rebuild every eligible B-E schematic with the current tools and deliver four editable ODPs
  and their matching PDFs.
- Preserve the teaching sequence, reveal timing, source evidence, and editable text. Correct
  figure errors when the original teaching sequence establishes the intended result. Record
  ambiguous disagreements for instructor review.
- Leave a lecture-local figure map with the source, recipe, and every slide placement.

## Design philosophy

Follow **Keep it simple (KISS)**. Define material once and derive products with
`chromosome_topology`. Use `render`, `render_sisters`, `render_path`, and `render_ring` for the
appropriate poses. Reuse prototype model logic where it matches the lesson. Keep poses, labels,
and composition in the lecture recipes, with stable asset paths and existing rebuild commands.

## Scope

- Migrate all schematics in B-E, including repeated placements and schematic components of mixed
  figures. Preserve photographs, measured data, and standalone molecular tracks.
- Adjust existing layouts for the updated figures where needed. Preserve slide count, order,
  hidden state, notes, and the timing of answers.
- Clear an existing `@replaceme` marker only when the upgrade fixes the documented issue and
  the export confirms it. Review all 39 markers as part of the baseline.

## Non-goals

Reserve announcements, other lectures, general conversion cleanup, and shared renderer redesign
for separate work.

## Architecture boundaries and ownership

### Mapping (milestones -> components)

M1 owns evidence and source reconciliation. M2 has four workstreams, one per recipe. M3 owns
serialized native exports, independent review, and the final evidence.

### File scope

- The four recipe entry points and their owned SVGs and Djot placements under
  `genetics/LECT12/djot/`. The B recipe owns the ploidy notation figure on C slide 50. Give C
  immutable authored inputs for any figures it currently regenerates by reading its own output.
- Use the prototype inventories to trace candidate recipes and the original ODP/PDF to settle
  count, composition, and reveal differences.
- Add `genetics/LECT12/djot/LECT12_CHROMOSOME_MAP.md` with each migrated asset, recipe, prototype ID
  where applicable, all placements, and any evidence retained or correction. Link it from
  `LECT12_REVIEW.md` and record delivery in the changelog. Keep detailed receipts under `_temp/`.

## Milestone plan

| M | Title | Summary | Goal |
| --- | --- | --- | --- |
| M1 | Establish the baseline | Reconcile live placements and original teaching sources | Every schematic has an owner and a source-backed check |
| M2 | Migrate the four decks | Run four recipe workstreams after the baseline | Each recipe regenerates and passes biology and slide checks |
| M3 | Verify the deliverables | Build and inspect the four decks together | The ODPs, PDFs, and figure map agree |

**M1.** Record expected counts, products, coordinates, and reused placements before migration.
Use the original teaching sequence to settle clear errors. Preserve current meaning and record
any unresolved disagreements. Parallel-plan ready after the B/C asset ownership is confirmed.

**M2.** Dispatch independently by recipe. Review biological checks before visual quality.

| Deck | Prototype starting points and acceptance checks |
| --- | --- |
| B | Port C40-C43. Reuse the same nine chrysanthemum identities. Check sister attachment and chromosome counts at each cell stage, including the six-chromosome parent and unreduced gametes and twelve-chromosome products. Migrate the remaining set, hybridization, colchicine, and shared C notation figures. |
| C | Port C44-C46. Derive each Barr body from its X and preserve lineage state. Use C46's reciprocal tip exchange as a model check and keep the paired-tip introduction and the later question and answer timing. Migrate the other dosage and summary figures. |
| D | Port C47-C52 and migrate the other overviews, testcross figures, and complements. Verify shortened products, the acentric ring, separate Mbp and cM scales, original polytene micrograph, unequal V and VI endpoints, and deletion memberships and sequence on all 16 placements of the equal-slot map (D28-43). |
| E | Port C53 and C54 and migrate the overview and copy-number interval. Verify 2, 1, 3, 2 tandem copies in order, reciprocal ancestry, and one centromere per product. Preserve the whole-X bands, locus connection, and `r + 1-3 g` arrays. |

**M3.** After M2 passes, export serially and obtain an independent review of the affected output
pages. Correct source or recipe failures and repeat the affected builds. Close after every
changed placement has been reviewed and the figure map reconciles with the exports.

## Test and verification strategy

1. Regenerate the assets in an isolated copy from the documented inputs. Check that the
   SVGs open and show the intended copy counts, product order, locus ownership, conservation,
   and source evidence. Keep lecture-specific checks temporary.
2. Use `source source_me.sh && python3` in the project environment. Run pyflakes on the changed
   recipes, strict Djot lint with Jotdown 0.10.0 on the four masters, the two focused chromosome
   test modules, and the base `python3 -m pytest tests/` suite. Fix material capacity regressions.
3. Use `deck_tools.py build <master.djot> --format all` outside the sandbox for LibreOffice.
   Verify authored/visible counts of 49/48, 69/69, 112/112, and 37/37. Confirm that each ODP
   contains the intended figures on the mapped slides, with editable text, hidden states, and
   answer reveals as authored. Inspect the changed PDF pages for readable labels, meaningful
   scale, clipping, and the relationships students need to interpret.
