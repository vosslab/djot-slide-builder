# Biochemistry artwork renewal — audited ledger

Plan: [Spring 2027 biochemistry artwork renewal](../../archive/biochem_artwork_renewal.md)

Manager audit records production, independent quality PASS, and manager verification for M1–5 and M6.1–11. Production owners were fresh Luna specialists assigned by the named recipe/task in each linked note. Fresh Luna `spring_art_final_integration` completed M7 after specification and quality review. Manager verification confirmed 2,100 other slides were byte-identical, all four PDB WebPs re-rendered pixel-for-pixel including prescribed crop restoration, and all 169 proof image references matched source hashes per page. The 134 revised placements span 122 slides across 36 decks. Proof review used XML and PDF only with no GUI.

## Milestones

| Milestone | Production task / owner | Changed slots | Audit |
| --- | --- | ---: | --- |
| M1 | Census / manager | — | 45 imported decks, 2,222 slides; 1,734 visible and 5 hidden image placements, 1,468 distinct visible paths. |
| M2 | 03B alanine / `ferrum_bootstrap` | 8 | Eight alanine placements are included in the 03 total below. |
| M3 | 03E tetramer / `hemoglobin_03e` | 1 pre-snapshot | Spec, independent quality and manager checks passed. |
| M4 | GroEL aid / `groel_motion` | — | Separate 1OEL aid has 125 distinct 640×640 frames at 40 ms; byte-identical to animator output. |
| M5 | 11B micelle/bilayer / `lipids_11b` | 2 pre-snapshot | Spec, independent quality and manager checks passed. |
| M6.1 | LECT02 water/buffers / `water_bonds`, `ph_buffers` | 7 | PASS; dependencies and slide context checked. |
| M6.2 | LECT03 proteins / `domain_structure`, `protein_motifs`, `histidine`, `e2_core` | 21 | PASS; structures, chemistry, evidence and reveals checked. |
| M6.3 | LECT04 purification / `dialysis`, `centrifuge_art`, `purification`, `chromatography` | 11 | PASS; sequence, source evidence and placement checked. |
| M6.4 | LECT05 enzymes / `enzyme_fit`, `energetics` | 5 | PASS; mechanisms and slide meaning checked. |
| M6.5 | LECT06 kinetics/catalysis / `inhibitor_art`, `serine_proteases`, `catalytic_cycle` | 16 | PASS; plots, mechanism context and placement checked. |
| M6.6 | LECT07 allostery / `allostery`, `modification` | 9 | PASS; states, sites and source-specific restraint checked. |
| M6.7 | LECT08 carbohydrates / `sugar_chem`, `polysaccharides` | 13 | PASS; structures and labels checked. |
| M6.8 | LECT09 nucleic acids / `nucleic_schemes`, `base_quiz` | 19 | PASS; sequence, chemistry and quiz reveals checked. |
| M6.9 | LECT10 lipids / `fatty_chem`, `lipid_classes` | 12 | PASS; chemistry and assembly details checked. |
| M6.10 | LECT11 transport / `transport_art`, `lipid_packing` | 9 | PASS; direction, gradients and context checked. |
| M6.11 | LECT12 senses / `senses_chem`, `bitter_senses`, `gpcr_cycle`, `sensory_geometry` | 12 | PASS; chemistry and anatomy checked. `carvone_pair.drawn.svg` is integrated on 12B source slides 27 and 28; scent names are withheld on 27 and revealed with the photos on 28. |

Counts in [`output/biochem_artwork_renewal.tsv`](../../../output/biochem_artwork_renewal.tsv) show 131 snapshot slot changes plus three pre-snapshot additions (one 03E and two 11B), for 134 revised placements. The eight 03B alanine placements are included in the 03 total, not the pre-snapshot additions. There are 107 retained original paths and 122 revised slides across 36 decks. The placements comprise 102 shipped static paths with 93 content hashes, 64 toolkit SVGs with 21 recipes rebuilt and pyflakes-clean, 34 Ferrum `.drawn.svg`/CDML pairs, and 4 PDB WebPs. Ferrum CLI core validation had zero diagnostics. All 34 were rendered and matched 700 px rasters, preserving crops, four histidine dotted overlays and two live captions. Manager verification covered all 169 proof image references against source hashes per page, the revised placements, new assets and slot links, and byte matches for all 64 toolkit SVGs.

## Closed decisions

- **D1–D4:** Scope is the 45 imported content decks; preserve evidence, detail, source files and reveal order; use existing authoring tools; keep assets beside decks and provenance in their development notes.
- **D5–D6:** Milestones use actual checks; documented local builds were allowed. No human gate or deferred-work queue. Scratch audits are historical evidence only; no long-term scratch dependency or GUI/runtime claim.
- **D7–D9:** Audit image placements against source pixels and preserve reveals/evidence; retain original placement where appropriate. Required restoration and induced-fit checks were completed. LECT04E gradient precedes collected vials.
- **D10:** ODP files are the editable deliverable. Chemical structures and SVG figures may be finished artwork; their editability is optional. Preserve applicable hydrogens, stereochemistry and formal charges.
- **D11:** Ferrum `.drawn.svg` outputs and default XML namespace handling fixed the previously blank PDF.
- **D12:** Preserve all 12 native isolated quiz-answer reveals. EP's simultaneous marks are now one native red cue. `carvone_pair.drawn.svg` is integrated on 12B source slides 27 and 28; scent names are withheld on 27 and revealed with the photos on 28.
- **D13:** 08B source A–F mapping and parent pyran/furan namesakes were checked; repeated 09D items 10 and 54 were verified against source.

No changed layout markers were found. Unrelated prior `@replaceme` content and four unimported source decks remain outside this artwork plan. The final [`PDF`](../../../output/pdf/biochem_artwork_renewal.pdf) has 122 pages and is static. XML and PDF were the M7 proof formats, with no GUI review. Thirteen reveal targets were checked in XML. Manager-ran escalated repository lint and all-format build commands both exited 0:

```sh
source source_me.sh && python3 deck_tools.py lint --require-native --native-executable "$PWD/_temp/art_jotdown/bin/jotdown" biochem/LECT*/djot/lect[0-9][0-9][b-z]*.djot
source source_me.sh && python3 deck_tools.py build _temp/art_review/review.djot --format all
```

## Durable task records

- [LECT02](../../../biochem/LECT02/djot/SLIDE_DEVELOPMENT_NOTES.md)
- [LECT03](../../../biochem/LECT03/djot/SLIDE_DEVELOPMENT_NOTES.md)
- [LECT04](../../../biochem/LECT04/djot/SLIDE_DEVELOPMENT_NOTES.md)
- [LECT05](../../../biochem/LECT05/djot/SLIDE_DEVELOPMENT_NOTES.md)
- [LECT06](../../../biochem/LECT06/djot/SLIDE_DEVELOPMENT_NOTES.md)
- [LECT07](../../../biochem/LECT07/djot/SLIDE_DEVELOPMENT_NOTES.md)
- [LECT08](../../../biochem/LECT08/djot/SLIDE_DEVELOPMENT_NOTES.md)
- [LECT09](../../../biochem/LECT09/djot/SLIDE_DEVELOPMENT_NOTES.md)
- [LECT10](../../../biochem/LECT10/djot/SLIDE_DEVELOPMENT_NOTES.md)
- [LECT11](../../../biochem/LECT11/djot/SLIDE_DEVELOPMENT_NOTES.md)
- [LECT12](../../../biochem/LECT12/djot/SLIDE_DEVELOPMENT_NOTES.md)
