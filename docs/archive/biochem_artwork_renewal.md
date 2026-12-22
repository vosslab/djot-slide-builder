# Plan: Spring 2027 biochemistry artwork renewal

Completed 2026-12-22. See the [execution ledger](../active_plans/workstreams/biochem_artwork_renewal.md) for verified results.

## Goal and context

Review the imported BCHM 355/455 teaching decks and renew substantial, suitable original artwork
for Spring 2027. The baseline contains 45 imported content decks, 1,734 visible image placements
and 1,468 distinct paths. Improve scientific recognition and teaching clarity while preserving
the lecture's evidence, reveal order and slide structure.

## Design philosophy

Create original, recognizable artwork with focused edits. Preserve photographs, data, gels,
micrographs and specialized projections, ribbons or mechanism details when their appearance
matters. Keep original files. Change labels or layout only when needed to make replacement art
work in the existing placement. Record why a candidate is retained or deferred.

## Scope

- Inventory all 45 imported content decks and their visible image placements.
- Renew suitable original art in the listed course topic rounds.
- Deliver assets beside their owning decks, update only necessary Djot image references, and
  record provenance and reasons in each applicable `SLIDE_DEVELOPMENT_NOTES.md`.
- Use existing small authoring tools: `ferrum-chemical-forge` for SMILES to CDML to
  SVG; `goodsell-oxillustrate-rs` for verified PDB to WebP; `protein-structure-animator` for a
  separate rotating aid; and `svg-creative-tools/illustrations/biochem/` Python recipes for
  `.drawn.svg` illustrations.

## Non-goals

Ignore announcement decks, BIOL 301 and four unimported source decks. Do not add an engine or
pipeline. Do not replace evidence-bearing images or specialized scientific detail with generic
art. Do not change reveal order or original files. No human review gate or deferred-work queue is
part of milestone completion.

## Architecture boundaries and ownership

Each deck owns its delivered assets and Djot references. Tool repositories remain authoring
sources; finished files are copied into the matching deck. A rotating GroEL aid is a separate
deliverable and must not replace static lecture art or alter slide reveal order.

## File scope

| File or directory | Intended change | Canonical source, for generated output |
| --- | --- | --- |
| Imported BCHM 355/455 deck folders | Inventory; add accepted assets and necessary image-reference updates | Tool recipe/source noted per asset |
| Each changed deck's `SLIDE_DEVELOPMENT_NOTES.md` | Record asset provenance, rationale and checks | N/A |
| `docs/active_plans/workstreams/biochem_artwork_renewal.md` | Maintain concise execution ledger and evidence | N/A |
| `~/nsh/RUST/ferrum-chemical-forge/` | Use existing SMILES/CDML/SVG authoring tool | Existing tool source |
| `~/nsh/RUST/goodsell-oxillustrate-rs/` | Use existing verified-PDB/WebP tool | Existing tool source |
| `~/nsh/protein-structure-animator/` | Build separate rotating aid | Existing tool source |
| `~/nsh/svg-creative-tools/illustrations/biochem/` | Use existing Python illustration recipes | Existing tool source |

## Milestones

| M | Title | Summary | Goal |
| --- | --- | --- | --- |
| 1 | Inventory decks | Review all imported content decks, placements and distinct paths; note explicit keep reasons and high-value renewal candidates. | Coverage map distinguishes suitable original art from evidence and specialized detail. |
| 2 | Alanine pilot 03B | Renew the alanine example with the existing chemical-art route; inspect intended-size fit and preserve teaching content. | Integrated pilot has clear recognition gain and provenance. |
| 3 | Tetramer 03E | Renew suitable hemoglobin/tetramer artwork from verified structure input. | Static artwork accurately communicates the intended structure at its placement. |
| 4 | GroEL rotation aid | Build and review a separate rotating structural aid. | Aid communicates rotation without changing the lecture's static art or reveal sequence. |
| 5 | Micelle and bilayer 11B | Renew suitable lipid assembly illustrations. | Micelle/bilayer forms are clear and fit existing placements. |
| 6.1 | 02 Water and buffers | Renew suitable water and buffer artwork while retaining source and lecture context. | Compare each replacement at its slide size; verify labels, chemistry, source references and teaching content against the slide. |
| 6.2 | 03 Proteins | Renew suitable protein artwork while preserving evidence and specialized structural detail. | Inspect each replacement at its slide size; verify structure and labels against the source slide and cited structure evidence. |
| 6.3 | 04 Purification | Renew suitable purification artwork without changing the demonstrated procedure or data. | Compare the replacement with the slide; verify every retained step, label, result and reveal position. |
| 6.4 | 05 Enzymes and induced fit | Renew suitable enzyme and induced-fit artwork while retaining mechanistic meaning. | Inspect the art in slide context; verify substrate, enzyme, states, labels and reveal order against the source. |
| 6.5 | 06 Kinetics and catalysis | Renew suitable kinetics and catalysis artwork without replacing data or mechanism evidence. | Compare plots and mechanism art with source material; verify axes, species, labels, scale and slide placement. |
| 6.6 | 07 Allostery | Renew suitable allostery artwork while retaining specialized mechanism detail. | Inspect at presentation size; verify states, sites, transitions and labels against the lecture source. |
| 6.7 | 08 Carbohydrates | Renew suitable carbohydrate artwork with chemically meaningful structures and labels. | Check structures and labels against source slides; inspect readability and fit at the existing placement. |
| 6.8 | 09 Nucleic acids | Renew suitable nucleic-acid artwork without replacing sequence, data or specialized structural detail. | Verify bases, backbone, direction and labels against the source; inspect size and slide context. |
| 6.9 | 10 Lipids | Renew suitable lipid artwork while preserving meaningful assembly and membrane detail. | Verify molecular orientation and assembly against source slides; inspect fit and labels in context. |
| 6.10 | 11 Transport | Renew suitable transport artwork while retaining gradients, directionality and mechanism meaning. | Check movement, gradients, compartments, labels and reveal position against the lecture source. |
| 6.11 | 12 Senses | Renew suitable sensory-system artwork while preserving specialized anatomy and evidence. | Verify structures and labels against source slides; inspect legibility and placement in slide context. |
| 7 | Integration and review | Finish notes and provenance, lint changed sources, inspect visuals and perform independent review with real checks. | Changes preserve slide boundaries and reveal order; the ledger reports only completed checks. |

*Plan created with `vosslab-skills:medium-plan-drafter`.*
