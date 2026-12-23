# Biochemistry artwork renewal - audited ledger

Plan: [Spring 2027 biochemistry artwork renewal](../../archive/biochem_artwork_renewal.md)

Manager audit records production, independent quality PASS, and manager verification for M1-5 and M6.1-11. Production owners were fresh Luna specialists assigned by the named recipe/task in each linked note. Fresh Luna `spring_art_final_integration` completed M7 after specification and quality review. Manager verification confirmed 2,100 other slides were byte-identical, all four PDB WebPs re-rendered pixel-for-pixel including prescribed crop restoration, and all 169 proof image references matched source hashes per page. The 134 revised placements span 122 slides across 36 decks. Proof review used XML and PDF only with no GUI.

## Milestones

| Milestone | Production task / owner | Changed slots | Audit |
| --- | --- | ---: | --- |
| M1 | Census / manager | - | 45 imported decks, 2,222 slides; 1,734 visible and 5 hidden image placements, 1,468 distinct visible paths. |
| M2 | 03B alanine / `ferrum_bootstrap` | 8 | Eight alanine placements are included in the 03 total below. |
| M3 | 03E tetramer / `hemoglobin_03e` | 1 pre-snapshot | Spec, independent quality and manager checks passed. |
| M4 | GroEL aid / `groel_motion` | - | The earlier 125-view aid is superseded. The current 1OEL coordinate re-render has 500 distinct 640x640 frames at 25 fps over 20 seconds and is byte-matched to animator output. |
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

## Carbohydrate follow-up

Manager verification covers lectures 08B, 08C, 08D, 09B and 09B2. Across 45 content decks, 89
slides changed and 2,133 stayed byte-identical. There are 126 changed placements across 72 slides:
87 replacements and 39 recoveries from original 08B across 33 slides, including an 11-frame
animation. Another 17 slides received text or layout changes. The work uses 64 distinct drawn SVG
paths, including two existing C pyran and furan illustrations, and 47 associated CDML files.
Ferrum core validation reported zero diagnostics. Eighty `@replaceme` flags were removed; 40
unrelated flags remain in these five files.

All 170 proof images match their individual lecture ODP hashes by page. The 89-page review PDF has
no `REPLACE` text. Body text is 19.75 pt on proof page 59 against the 20 pt guideline. Strict repo
lint passed for 141 Spring sources, 5,855 slides and 3,705 images; 203 selected regression tests
passed. Fresh `verify_live_specs`, `quality_carb_live`, `spec_cutoff` and `quality_cutoff` reviews
passed. Fresh integration review by `integration_named_examples` passed. The generator dry run
passed all six cutoff checks. All 202 selected files out of 861 referenced SVGs rasterized and
decoded successfully without changing source bytes. Lecture 08B totals 1,607,880 bytes, which is
559,304 bytes over 1 MiB. The other four lecture PDFs are under goal. The 1,458,331-byte review
PDF keeps graphics and text legible. The 08C slides 3-18 source series remains because substitute
labels are crowded. Across both passes, there are 260 distinct mapped placements on 191 slides in
37 decks.

See the projection ledger `output/biochem_carb_projections.tsv`, image assessment `output/biochem_image_assessment.md`, editable proof `output/odp/biochem_carb_projections.odp`, and PDF proof `output/pdf/biochem_carb_projections.pdf`.

Counts in `output/biochem_artwork_renewal.tsv` show 131 snapshot slot changes plus three pre-snapshot additions (one 03E and two 11B), for 134 revised placements. The eight 03B alanine placements are included in the 03 total, not the pre-snapshot additions. There are 107 retained original paths and 122 revised slides across 36 decks. The placements comprise 102 shipped static paths with 93 content hashes, 64 toolkit SVGs with 21 recipes rebuilt and pyflakes-clean, 34 Ferrum `.drawn.svg`/CDML pairs, and 4 PDB WebPs. Ferrum CLI core validation had zero diagnostics. All 34 were rendered and matched 700 px rasters, preserving crops, four histidine dotted overlays and two live captions. Manager verification covered all 169 proof image references against source hashes per page, the revised placements, new assets and slot links, and byte matches for all 64 toolkit SVGs.

## Closed decisions

- **D1-D4:** Scope is the 45 imported content decks; preserve evidence, detail, source files and reveal order; use existing authoring tools; keep assets beside decks and provenance in their development notes.
- **D5-D6:** Milestones use actual checks; documented local builds were allowed. No human gate or deferred-work queue. Scratch audits are historical evidence only; no long-term scratch dependency or GUI/runtime claim.
- **D7-D9:** Audit image placements against source pixels and preserve reveals/evidence; retain original placement where appropriate. Required restoration and induced-fit checks were completed. LECT04E gradient precedes collected vials.
- **D10:** ODP files are the editable deliverable. Chemical structures and SVG figures may be finished artwork; their editability is optional. Preserve applicable hydrogens, stereochemistry and formal charges.
- **D11:** Ferrum `.drawn.svg` outputs and default XML namespace handling fixed the previously blank PDF.
- **D12:** Preserve all 12 native isolated quiz-answer reveals. EP's simultaneous marks are now one native red cue. `carvone_pair.drawn.svg` is integrated on 12B source slides 27 and 28; scent names are withheld on 27 and revealed with the photos on 28.
- **D13:** 08B source A-F mapping and parent pyran/furan namesakes were checked; repeated 09D items 10 and 54 were verified against source.

No changed layout markers were found. Unrelated prior `@replaceme` content and four unimported source decks remain outside this artwork plan. The final PDF `output/pdf/biochem_artwork_renewal.pdf` has 122 pages and is static. XML and PDF were the M7 proof formats, with no GUI review. Thirteen reveal targets were checked in XML. Manager-ran escalated repository lint and all-format build commands both exited 0:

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

## Reaction and motion follow-up

This follow-up records the later Spring reaction pass and motion trials separately from the earlier artwork first pass and carbohydrate follow-up above. The reaction placement map `output/biochem_reactions.tsv` records 78 changed placements across 71 slides in 11 decks: 33 distinct replacement SVGs, with 14 companion CDML graph files. The graph files are construction companions; their presence does not mean each is a finished SVG. Originals remain in place as source evidence. Together with the earlier first pass and carbohydrate follow-up, the three maps cover 338 placements on 262 distinct slides in 41 decks.

The later corrections address significant chemistry and layout issues in 02D/27, 05B/41, 05C/49, and 06xxx/20-21. In the reaction pass, 60 replacement markers were cleared and 63 equation screenshot placements were typeset. See the [LECT05 notes](../../../biochem/LECT05/djot/SLIDE_DEVELOPMENT_NOTES.md), [LECT06 notes](../../../biochem/LECT06/djot/SLIDE_DEVELOPMENT_NOTES.md), and [LECT08 notes](../../../biochem/LECT08/djot/SLIDE_DEVELOPMENT_NOTES.md) for placement-specific context.

At completion of the reaction pass, before further imports, native lint inventoried 142 sources (including the four-slide prototype) and 5,859 slides. Manager final checks passed: 11 decks rebuilt; 13 reveal targets on 71 pages and the packaged artwork matched. Seventy visible proof-to-live PDF comparisons matched except for the first timestamp; one hidden answer was checked. Ten static PDFs are each under 1 MiB. The 08B deck has an unrelated animation, and 52 capacity warnings remain on untouched pages. These checks used source/XML/PDF evidence; there was no GUI review or student study.

The motion prototype is a separate teaching trial, not an automatic rollout. It provides three offline HTML modes and real GIF motion in ODP, with static pages in PDF. The two user trials remain standalone. The [prototype deck source](../../../prototype/biochem_reaction_motion.djot) holds the content. The trial supports one-pass oxygen tracking for the hemiacetal and simultaneous cues for enolase; retain these as teaching options for their respective mechanisms. Ferrum graph files provide structural depictions, while final typography and callouts are in SVG. Review the HTML `output/biochem_reaction_motion.html`, editable ODP `output/odp/biochem_reaction_motion.odp`, motion PDF `output/pdf/biochem_reaction_motion.pdf`, reaction PDF `output/pdf/biochem_reactions.pdf`, and reaction ODP `output/odp/biochem_reactions.odp`.

## Final follow-up - 2026-12-22

The four decks described as missing in the first-pass history were subsequently recovered; that earlier description is historical. The later Spring reaction pass is recorded separately above. Durable coverage now includes 49 biochemistry content decks and 12 skeletons. The image assessment's 1,967-placement/1,519-image count was a snapshot before activity repair; see the later inventory closeout below. See the [image-tools guide](../../slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md), image assessment `output/biochem_image_assessment.html`, and animated-WebP review folder `output/biochem_animated_webp/` for details.

## Reaction trial closeout - 2026-12-23

The optional four-slide [reaction prototype](../../../prototype/biochem_reaction_motion.djot) pairs stills with 9-second GIFs for hemiacetal oxygen tracking and enolase dehydration. The editable ODP `output/odp/biochem_reaction_motion.odp` has 93-frame hemiacetal and 58-frame enolase GIFs with editable speaker notes. Its four-page static PDF `output/pdf/biochem_reaction_motion.pdf` is 81,606 bytes. The offline HTML `output/biochem_reaction_motion.html` compares Original, Highlights, and Animation. The stills support prediction before motion shows bond changes in place. Hemiacetal traces oxygen once and uses outward warm lightning for net heat release under its stated conditions. Enolase switches both bonds together, keeps phosphate on PEP, and uses inward teal lightning for net heat uptake. Rate and delta G remain separate from heat, with ATP shown in the following step.

The review folder `output/biochem_animated_webp/` contains exactly four WebPs, each byte-matched to its durable source. `01_hemiacetal_oxygen_tracking.animated.webp` is 745,478 bytes and `02_enolase_dehydration.animated.webp` is 375,024 bytes. Both are optional 9-second clips. `03_groel_rotation.animated.webp` remains the 500-frame, 20-second GroEL turn, and `04_g6p_equilibrium.animated.webp` remains the 142-frame, 11-second G6P equilibrium plot. Recipe and media frames matched at 450 sampled time points. ODP GIFs and HTML MP4s also matched. Offline player checks passed at 1280 px and 390 px with 225 video frames per clip and no drops. Independent specification, visual quality, and integration reviews passed, including the actual enolase snap and recoil path. No Impress GUI review was performed. See the [master image checklist](../../slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md) and [motion gallery](../../ANIMATION_GALLERY.md).

## Course and inventory closeout - 2026-12-23

The repaired course export contains 150 ODP files and 6,351 slides. The current image assessment TSV contains 2,009 placements: 1,949 content placements (including five hidden) and 60 announcement placements, with 1,557 distinct exact-byte images. These are the post-repair counts; the 1,967/1,519 figures above were an earlier snapshot. The artwork maps retain their separate historical scope of 338 placements across 262 slides in 41 decks. Two additional matched &Delta;G prediction diagrams on 05C slides 28-29 use the existing `svg-creative-tools` recipe and remain outside the historical maps. See the [05C notes](../../../biochem/LECT05/djot/SLIDE_DEVELOPMENT_NOTES.md).

The metafile repair addressed 117 failed conversions across 82 physical slides in 14 BCHM decks. The affected diagrams were rebuilt or represented with existing figures, native equations, or text as appropriate. The course now has 268 interaction pages: 139 multiple-choice pages and 129 pages with `=> appear`, including two hidden pages, with 271 click steps total. All active prompt clicks have zero banners. Single-panel answer lists reveal independently of the prompt; this behavior is implemented in `slide_lib/layout_builders.py` and covered in `tests/test_odp_export.py`.

The GroEL quality-82 animation is 22,911,008 bytes, down from 76,006,976. It has 500 distinct 640 x 640 frames over 20 seconds. A fresh native replay is byte-identical; five sampled views have MAE 1.74-1.90 /255, with minor smoothing. The 05D G6P/G1P exercise and solo/peer revision remain documented teaching options. Reaction movement is optional; the motion trials above remain optional classroom material.

## Servier adaptation assignment

This assignment starts from the historical inventory above; it does not change prior map totals or imply completion beyond the evidence listed here. Use supplied Servier icons, crop and normalize them into self-contained transparent plain SVGs for course use, retain original vectors, and add visible editable credit and links. The local license is in `OTHER_REPOS/bioicons/README.md`. Allowed processing is `rsvg-convert` plus `svg_tools.normalize_svg`.

- `servier_viewports`, `servier_bchm_scout`, `servier_biol_scout`: inventoried 83 local `Chemistry/Lab_apparatus` icons and matched actual deck slots.
- `servier_glass_component`, `glass_recover`: shared glass component and recovery; `servier_ph_triptych` checks recovered 02C pp. 10, 66; 02C pp. 24-25; 02D p. 5; and shared dialysis glass on 04B pp. 28-29 against the original ion, buffer, and dialysis models.
- Initial slot owners: `servier_paper` (04B p. 31); `servier_loading` (04E p. 18); `servier_activity` (04G p. 29); `servier_mixing_entropy` (05C p. 16); `servier_assay` (06F p. 27).
- First escalated `deck_tools.py build --format all` succeeded for 04E p. 18 and 06F p. 27. `servier_citations_fix` owns typography.
- No other task completion or projected values are recorded here; closeout results belong in the later closeout record.

## Servier assignment closeout - 2026-12-23

The [shared image replacement checklist](../../slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md) supports choices beyond biochemistry. This assignment added 12 cropped, normalized, visibly credited Servier SVGs used 14 times across eight decks. BPQ is a ninth affected deck. Ten assets have 12 BCHM uses and two celery assets have two BIOL301 uses. The current image assessment `output/biochem_image_assessment.tsv` records 1,558 distinct images across 2,009 placements. The historical artwork maps remain unchanged.

BPQ prompts 04C38, 04C98, and 04C99 use native answer clicks. Two simulated gels show 21 bands with a 31.834 kDa key and six spots with GFP D. See the [student source](../../../prototype/bpq_gel_practice.djot), student PDF `output/pdf/bpq_gel_practice.pdf`, editable ODP `output/odp/bpq_gel_practice.odp`, and [gel extension](../../../biochem/LECT04/gel_activity.md). The condensed 20-page instructor review `output/pdf/spring_2027_artwork_review.pdf` is 668,590 bytes and omits the repeated 02C66 placement. Manager review checked all 21 listed slide placements, including the duplicate 02C66 entry, matched every included page to its export at 1100 px, and checked all 29 URLs. No clipping was found.

All 150 lecture and announcement decks passed native lint, covering 6,351 pages, 271 interaction pages, and 274 click steps by XML. No live GUI review was done. The 04C electrophoresis PDF `output/pdf/lect04c-electrophoresis.pdf` is 1.55 MiB with 83 referenced graphics. Implementation tasks: `svg_attribution_final`, `bpq_lane_asset`, `bpq_spot_asset`, `bpq_lecture`, `gel_companion`, `practice_source`, and `figure_packet`. Reviews passed: `sv_export_spec`, `bpq_set_spec`, `sv_proof_spec`, and `cross_course_quality`. Supporting checks passed: `sv_current_gallery` and `chooser_examples`.
