# BIOL 301 scientific illustration plan

The manager assigns lecture batches to editor subagents and routes each batch to separate
scientific and visual review subagents. Work from the current Djot masters and their includes.
Preserve experimental evidence, coordinate-based 3D views, teaching intent, and applicable credits.
[Scientific illustration standard](../../slide-specs/SCIENTIFIC_ILLUSTRATION_STANDARD.md)

## Milestones

- **M1 Inventory | Complete.** Refresh the placement ledger after edits, including hidden and
  repeated uses. The illustration review tracks open findings by placement.
  [Placement ledger](../audits/biol301_artwork.tsv),
  [illustration review](../audits/biol301_illustration_review.md)
- **M2 Ferrum | Core commands confirmed.** The installed 26.12.0 CLI provides static atom and
  bond highlights, `--skeletal`, and Haworth, Fischer, and chair commands from configured SMILES.
  ATP highlighting and glucose projections have passed smoke checks. The earlier build reports
  the same version. Identify the actual executable, build or binary hash, and flags used for each
  qualified route. Use the installed build read-only.
  [Ferrum evidence](../audits/ferrum_26_12_handoff.md)
- **M3 Scientific corrections | In progress.** Resolve material findings on the affected slide
  using the recorded sources. Preserve data, units, scale, molecular identity, and question and
  feedback pairs. Check each use of a revised shared figure.
- **M4 Standard and exemplars | Complete.** Apply the standard and its examples to redraws and
  reviews. Judge geometry, clarity, and teaching effect in context.
- **M5 2D chemistry | In progress.** Rebuild explicit structures, including structures in
  composites, with Ferrum from verified isomeric SMILES. Record the source, version, and command
  with the lecture's recipe. For sugars record the known sugar code and, for cyclic projections,
  the ring size and anomer. Replace temporary styling when the native output passes both the
  chemistry and slide-size checks.
  [Chemistry recipes](../../../biol301/chemistry/README.md)
- **M6 Redraws | Raster wrapper batch complete.** Separated or replaced all 19 raster wrappers
  found in the inventory. Rebuilt 14 ODP and PDF pairs and independently reviewed all 23 affected
  PDF pages for scientific accuracy and readability. The chemistry backlog remains open under M5.
  Keep vectors free of raster content, including linked rasters. Place owned raster artwork as
  standalone WebP and supplied third-party originals as separate local files in their original
  format. Compose labels and evidence in Djot and update component credits.
  [Illustration review](../audits/biol301_illustration_review.md#raster-wrapper-replacements)
- **M7 Verification | In progress.** Earlier lint, credit, export, and sample reviews are a baseline.
  Verify the current sources, all affected placements, and the final local artifacts using the
  checks below. Record current coverage and actual outcomes in the illustration review.

## Verification and completion

1. **Check source, assets, and credits.** Run `deck_tools.py lint` and `deck_tools.py capacity`
   for the active masters. Pass one deck or folder per capacity invocation. Resolve diagnostics
   that affect delivery or teaching, and document the observed effect and disposition of inherited
   diagnostics. Refresh the ledger with `devel/biol301_artwork_inventory.py` and inspect every
   `asset_problem`. Confirm revised rasters decode and SVGs render at their placement sizes.
   The ledger includes 26 shared announcement masters alongside 73 academic and writing masters.
   For the latter, reconcile all placement dispositions, including hidden uses, and stale evidence
   against the ledger using the `figure_credits.py` API (`credit_decks`, `deck_placements`,
   `evidence_review`, `placement_review`, and `stale_evidence`). Resolve or record each
   exception locally.
2. **Check chemistry and exports.** Regenerate revised structures using the recorded build and
   command. Check connectivity, bond order, charge, stereochemistry, and applicable reaction
   balance against verified inputs. Separately inspect the projected bonds, labels, highlights,
   and sugar ring size, anomer, and substituent orientation at slide size. Compile the affected
   decks with `slide_lib.native_export.compile_deck` and write native ODPs with
   `slide_lib.odp_export.write_odp` in `_temp/`. Compare package slide order, hidden states,
   image placement, and reveal targets and sequence with the authored intent. Where available,
   check current ODP-derived PDFs for visible page order, content, and fit. Use repository scripts
   with `sandbox_permissions="require_escalated"` for LibreOffice-capable commands. For hidden
   slides and where current PDF output is unavailable, use the compiled canvas, palette, picture
   rectangles, and adjacent text to compose slide-size proofs for distinct placement contexts in
   `_temp/` with Pillow and `rsvg-convert`. Record which artifact and presentation checks ran
   and which remain unverified.
3. **Review independently.** Scientific reviewers trace claims and labels to the source, inspect
   the original evidence and slide-size proofs, and verify whether the visual supports the lesson.
   Visual reviewers inspect readability, hierarchy, contrast, clipping, overlaps, and geometry at
   the intended slide size. Both record placement IDs, evidence, and specific findings. Editors fix
   material findings on the affected slides, then regenerate proofs and rerun affected checks.
   For regressions in SVG handling, layout, or ODP export, use the focused tests in
   `tests/test_svg_and_definition_contracts.py`, `tests/test_layout_engine.py`, and
   `tests/test_odp_export.py`. Independent reviewers recheck material fixes. The manager resolves
   disagreements against the cited evidence.
4. **Resolve genuine limitations locally.** Check authorized sources and other verified Ferrum
   routes for the required representation. Retain a scientifically sound original when its terms
   permit and it supports the lesson. If the original is incorrect or reuse is unauthorized, use
   a source-backed replacement or withhold the figure and report the unresolved teaching item.
   Record the placement, sources, expected and actual results, local disposition, and reproduction
   command where applicable. Close when material fixes pass and independent review confirms
   each limitation and disposition. Optional polishing and upstream changes can proceed separately.
