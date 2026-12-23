# LECT12 chromosome SVG upgrade ledger

Plan [lect12_chromosome_svg_upgrade_plan.md](../../archive/lect12_chromosome_svg_upgrade_plan.md)

For current slide use, see [IMAGE_REPLACEMENT_CHECKLIST.md](../../slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md).

| Task | Owner | Status | Depends on | Acceptance evidence |
| --- | --- | --- | --- | --- |
| M1 source and placement baseline | Manager and map owner | Complete | None | 42 target figures, 64 placements, and the current slide/PDF map in `LECT12_CHROMOSOME_MAP.md` |
| M2B polyploidy | B recipe owner | Complete | M1 | Native division and hybridization counts, conserved lineage, and equal lengths for homologous types |
| M2C sex dosage | C recipe owner | Complete | M1 and B ownership of C50 | Immutable inputs, paired-only PAR, focused review |
| M2D deletions | D recipe owner | Complete | M1 | Shortened products, acentric ring, regional scales, retained empirical data, and aligned native cut arrows |
| M2E duplications | E recipe owner | Complete | M1 | Repeat separators, early native display, focused review |
| M3 regeneration | Verification owner | Complete | M2 source changes | All 42 figures regenerated from documented inputs and were checked in their slide context |
| M3 native exports and visual review | Manager | Complete | M2 and M3 regeneration | Four ODP/PDF pairs, 57 changed PDF pages reviewed, editable text and reveal order preserved |
| M3 integration review | Fresh reviewer | Complete | M3 native review | All 64 mapped placements verified in the ODPs, strict Djot lint and pyflakes passed, 10,377 pytest cases passed and one skipped |

## Decisions

| ID | Decision | Evidence | Affected workstreams |
| --- | --- | --- | --- |
| D1 | Use the current `chromosome_topology` and rendering APIs for the initial figure migration. | The prototype C40-C54 recipes exercise the necessary operations. | M2B, M2C, M2D, M2E |
| D2 | Correct a rebuilt figure only when the lecture source establishes the result. Record ambiguous discrepancies. | Instructor direction during planning. | M2B, M2C, M2D, M2E |
| D3 | Keep existing `@replaceme` markers unless the actual export proves the underlying source issue resolved. | Marker audit found no omitted chromosome-body target. | M2B, M2C, M2D, M2E, M3 |

## Spec review corrections

| Stream | Requested correction | Status |
| --- | --- | --- |
| B | Bind the actual topology model to each source stage and correct the rendered body counts. | Complete |
| C | Keep source inputs immutable and introduce the PAR only as a paired reciprocal exchange. | Complete |
| D | Replace the remaining nine legacy-rendered targets, including the direct-repeat ring. | Complete |
| E | Restore repeat separators and resolve the early native-export display failures. | Complete |

## Delivery notes

- The upgraded set contains 42 assets at 64 placements. It changes 57 pages across B (14), C
  (8), D (30), and E (5). Expanded and visible placements are B 49/48, C 69/69, D 112/112,
  and E 37/37.
- The 39 inherited `@replaceme` markers still document layout or reveal work.
- D regeneration reads either the extracted images or the original local ODP. See the
  [figure map](../../../genetics/LECT12/djot/LECT12_CHROMOSOME_MAP.md).
- B's dense Chrysanthemum grids use flat vector shading to keep all chromosome shapes and
  type colors clear in the PDF.
- The December 1 source-size cleanup moved shared chromosome models and rearrangement operations
  into `svg_tools/chromosome_models.py` and multiple-choice assembly into
  `slide_lib/multiple_choice_layout.py`. The existing chromosome API and layout entry point still
  serve their callers. Pyflakes, isolated figure regeneration, and the full pytest suite passed.
