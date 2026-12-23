# Lecture 04 development notes

For SVG recipe commands and asset handling, see the [biochemistry image tools guide](../../../docs/slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md).

## `lect04b-purification.djot`

Import record: [purification import report](assets/lect04b-purification/import_report.json).

- Ordinals 28 and 29: `image_017.jpg` and `image_018.jpg` -> `lect04b-dialysis-buffer-exchange.drawn.svg` and
  `lect04b-dialysis-tubing-equilibrium.drawn.svg`. Reconstructed clamped and tied bags clarify membrane exchange and
  equilibrium; both show four retained proteins and a schematic 2-inside/10-outside salt
  distribution. The discrete count approximates concentration and is not a dimensional measurement.
- Kept all other purification figures for their distinct techniques and process examples.

## `lect04c-electrophoresis.djot`

Import record: [electrophoresis import report](assets/lect04c-electrophoresis/import_report.json).

- Ordinals 82 and 88: `image_065.jpg` -> `lect04c-isoelectric-focusing.drawn.svg`; ordinal 89: `image_070.jpg` ->
  `lect04c-two-dimensional-gel-electrophoresis.drawn.svg`. The first retains the four focused bands and pH direction; the second maps
  those band positions to 15 SDS-PAGE spots (4 pink, 5 blue, 3 yellow, 3 coral). This keeps the
  source gel's band-to-spot relationship while clarifying the perpendicular second dimension.
- Kept
  every other source figure and placement, including gel images, because they document distinct
  electrophoresis methods and examples. The source JPEGs remain intact.
- The added gel worksheet assets (`blank`, `solution`, and `identify`) support prediction,
  worked placement, and spot-identification practice. They use pI for the horizontal position and
  molecular mass for the vertical SDS-PAGE position.

## `lect04d-youtube-2D_gel.djot`

Import record: [2D gel video import report](assets/lect04d-youtube-2D_gel/import_report.json).

- All artwork remains unchanged. The three retained imported frames support the linked instructional
  demonstration and its repeated step-by-step review; no replacement was needed.
- The later worksheet sequence reuses `gel_worksheet/blank.drawn.svg` and progressively reveals
  the six-protein gel in `six_15.drawn.svg` through `six_26.drawn.svg`, building the pI and mass
  axes, protein positions, and final spots in steps.

## `lect04e-centrifugation.djot`

Import record: [centrifugation import report](assets/lect04e-centrifugation/import_report.json).

- Ordinal 18: `image_016.jpg` -> `lect04e-gradient-loading.drawn.svg`; ordinal 19: `image_017.jpg` ->
  `lect04e-gradient-centrifugation.drawn.svg`; ordinal 22: `image_021.jpg` -> `lect04e-gradient-fraction-collection.drawn.svg`. These make sample
  layering, sedimentation bands, and collection order readable. The band nearest the bottom exits first. Fraction 3 is green, 5 is magenta and 7 is yellow. Fractions 1, 2, 4 and 6 show buffer only.
- Kept the
  full workflow recap at `image_024.jpg` and all remaining source figures for their method
  context and examples.

## `lect04f-chromatography_1.djot`

Import record: [chromatography 1 import report](assets/lect04f-chromatography_1/import_report.json).

- Ordinal 21: `image_014.jpg` -> `lect04f-size-exclusion.drawn.svg`. The replacement shows pore access and the
  expected large-first, small-last elution order described in the adjacent slide text.
- Kept all
  other chromatography figures for their separate media, methods, and examples.

## `lect04g-chromatography_2.djot`

Import record: [chromatography 2 import report](assets/lect04g-chromatography_2/import_report.json).

- Ordinal 9: `image_006.png` -> `lect04g-hic-rpc.drawn.svg`; compares short HIC and longer RPC
  hydrophobic ligands, matching the slide's stated distinction. Ordinal 19: `image_012.jpg` ->
  `lect04g-affinity.drawn.svg`; shows target retention on immobilized ligand while unmatched proteins pass
  through. It depicts one binding state, not the later elution step.
- Kept all other source images
  for their distinct chromatography examples and sequence.

## `lect04h-purify_summary.djot`

Import record: [purification summary import report](assets/lect04h-purify_summary/import_report.json).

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
