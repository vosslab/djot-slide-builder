# Lecture 04 development notes

For SVG recipe commands and asset handling, see the [biochemistry image tools guide](../../../docs/slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md) and the [image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md).

## `lect04b-purification.djot`

Import record: `assets/lect04b-purification/import_report.json`.

- B28 and B29 replace `image_017.jpg` and `image_018.jpg` with
  `assets/lect04b-purification/lect04b-dialysis-buffer-exchange-servier.svg` and
  `assets/lect04b-purification/lect04b-dialysis-tubing-equilibrium-servier.svg`. Both diagrams
  adapt Servier beakers; their slide captions credit Servier Medical Art via Bioicons and link CC BY 3.0.
- B31 uses `assets/lect04b-purification/paper-chromatography-servier.svg`, a paired start/run
  diagram adapted from two Servier Medical Art icons. Its visible caption credits the source via
  Bioicons and links CC BY 3.0.
- Other purification placements remain as imported.

## `lect04c-electrophoresis.djot`

Edit the [ladder estimate](bpq/kaleidoscope_unknown_band.djot),
[GFP identification](bpq/two_dimensional_gel_spots.djot) and
[gel classification](bpq/protein_dna_gel_matching.djot) in their individual subdecks.
Build the lecture master to resolve the shared gel worksheet images and course theme.

Import record: `assets/lect04c-electrophoresis/import_report.json`.

- C38 adapts the BPQ unknown-band item from
  `problems/biochemistry-problems/electrophoresis/kaleidoscope_ladder/kaleidoscope_ladder_unknown_band.py`.
  Seed 9 gives CRC16 `3316_b16b` and 31.834 +/- 3.183 kDa. The slide asks for an individual
  estimate, partner comparison, reconsideration, and reveal, following Barkley and Major,
  *Interactive Lecturing* (2018), "Asking Students Questions."
- C39 shows the ten colored Kaleidoscope ladder markers with their mass labels; C40 shows the
  calibration plot used to estimate an unknown mass. They are marker and calibration figures, not
  staining examples.
- C82 and C88 replace `image_065.jpg` with
  `assets/lect04c-electrophoresis/lect04c-isoelectric-focusing.drawn.svg`. C89 replaces
  `image_070.jpg` with
  `assets/lect04c-electrophoresis/lect04c-two-dimensional-gel-electrophoresis.drawn.svg`. The first
  dimension's four colored bands map to 15 SDS-PAGE spots: four pink, five blue, three yellow, and
  three coral.
- C96 presents the four-protein plotting task and C97 its worked solution. C98 replaces the repeated
  historical four-protein `identify.drawn.svg` with the six-spot BPQ item in
  `assets/gel_worksheet/bpq_six_spots.drawn.svg`, adapted from
  `problems/biochemistry-problems/electrophoresis/two_dimensional_gel_spots.pgml`. The fixed 16 x 16
  grid selects Xyl, PK, Lip, GFP, Ela, and Cyt. B and D share a column; D and E share a molecular-mass
  row/bin.
- C99 adapts a three-item classification from
  `problems/matching_sets/laboratory/protein_v_dna_gels.yml`, using Coomassie blue, GelRed, and
  electric field. Keep C100 and C101's comparison scoped to the pictured agarose DNA and acrylamide
  protein PAGE examples.
- C38, C98, and C99 show visible attribution to Neil R. Voss, Biology Problems (BPQ), CC BY 4.0.
  See the related [gel activity notes](../gel_activity.md) for teaching context and provenance.
- The [stand-alone gel practice source](../../../prototype/bpq_gel_practice.djot) scales C38, C98,
  and C99 into three questions. Its student PDF is answer-free; the full flat lecture PDF shows the answers.

## `lect04d-youtube-2D_gel.djot`

Import record: `assets/lect04d-youtube-2D_gel/import_report.json`.

- All artwork remains unchanged. The three retained imported frames support the linked instructional
  demonstration and its repeated step-by-step review; no replacement was needed.
- The later worksheet sequence reuses `gel_worksheet/blank.drawn.svg` and progressively reveals
  the six-protein gel in `six_15.drawn.svg` through `six_26.drawn.svg`, building the pI and mass
  axes, protein positions, and final spots in steps.

## `lect04e-centrifugation.djot`

Import record: `assets/lect04e-centrifugation/import_report.json`.

- E18 uses `assets/lect04e-centrifugation/gradient-loading-servier.svg`, adapting the Servier
  micropipette into the existing loading diagram. Its visible slide caption credits Servier Medical
  Art via Bioicons and links CC BY 3.0.
- E19 uses `lect04e-gradient-centrifugation.drawn.svg`; E22 uses
  `lect04e-gradient-fraction-collection.drawn.svg`. These make sample layering, sedimentation bands,
  and collection order readable. The band nearest the bottom exits first. Fraction 3 is green, 5 is
  magenta and 7 is yellow. Fractions 1, 2, 4 and 6 show buffer only.
- Kept the
  full workflow recap at `image_024.jpg` and all remaining source figures for their method
  context and examples.

## `lect04f-chromatography_1.djot`

Import record: `assets/lect04f-chromatography_1/import_report.json`.

- Ordinal 21: `image_014.jpg` -> `lect04f-size-exclusion.drawn.svg`. The replacement shows pore access and the
  expected large-first, small-last elution order described in the adjacent slide text.
- Kept all
  other chromatography figures for their separate media, methods, and examples.

## `lect04g-chromatography_2.djot`

Import record: `assets/lect04g-chromatography_2/import_report.json`.

- Ordinal 9: `image_006.png` -> `lect04g-hic-rpc.drawn.svg`; compares short HIC and longer RPC
  hydrophobic ligands, matching the slide's stated distinction. Ordinal 19: `image_012.jpg` ->
  `lect04g-affinity.drawn.svg`; shows target retention on immobilized ligand while unmatched proteins pass
  through. It depicts one binding state, not the later elution step.
- G29 uses `assets/lect04g-chromatography_2/specific-activity-servier.svg`. It adapts Servier
  beakers and uses a qualitative reconstruction of the source particle arrangement. The slide
  caption credits Servier Medical Art via Bioicons and links CC BY 3.0.
- Kept all other source images
  for their distinct chromatography examples and sequence.

## `lect04h-purify_summary.djot`

Import record: `assets/lect04h-purify_summary/import_report.json`.

- No artwork changed. The existing summary diagrams and examples already serve the lesson's recap;
  all source placements remain.

## Recipes

Run from the slide-builder root; outputs go under `_temp/`.

```sh
out="$PWD/_temp/dialysis"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.dialysis.build --output-dir "$out")
```

```sh
out="$PWD/_temp/purification"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.purification.build --output-dir "$out")
```

```sh
out="$PWD/_temp/centrifuge_art"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.centrifuge_art.build --output-dir "$out")
```

```sh
out="$PWD/_temp/chromatography"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.chromatography.build --output-dir "$out")
```
