# Lecture 10 source and artwork notes

Use the [image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md) when updating slide artwork.

## `lect10b-lipids_1-fatty_acids.djot`

- Slides 24-26: repeated `image_010.svg` -> `butyric_acid.drawn.svg`; repeated `image_013.png` ->
  `butyrate.drawn.svg`. Acid/pH and pKa reveal placements and text remain. Slide 36:
  `image_021.png` -> `stearate_trans_cis_oleate.drawn.svg`.
- Preserve the acid/base exercise's original A/B order
  and pair each prompt with its corresponding reveal; the repeated images on slides 24-26 remain in
  source order. The exact structures are butanoic acid `CCCC(=O)O`, butyrate
  `CCCC(=O)[O-]`, saturated stearate `CCCCCCCCCCCCCCCCCC(=O)[O-]`, trans-oleate `CCCCCCCC/C=C/CCCCCCCC(=O)[O-]`, and
  cis-oleate `CCCCCCCC/C=C\CCCCCCCC(=O)[O-]`. Each C18 structure has 18 carbons; trans is straight and cis
  bends 120°.

## `lect10c-lipids_2-phospholipids.djot`

- Slide 5: `image_003.jpg` -> `fatty_acid_packing.drawn.svg`; five saturated chains are compared with eight
  mixed chains (five saturated, three cis-unsaturated), with highlighted double bonds, varied
  mixed-tail ends, and no crossing paths.
- Slide 17: `image_013.png` -> `stearate_trans_cis_oleate.drawn.svg`.
  Slide 20: `image_014.png` -> `glycerol_numbered.drawn.svg`; `image_015.png` -> `butyrate.drawn.svg`.
  Slide 37: `image_025.jpg` -> `glycerophospholipid_components.drawn.svg`. Slide 38: `image_026.jpg` ->
  `phospholipid_shorthand.drawn.svg`.
- Glycerol uses `OCC(O)CO`; carbon numbering stays in original
  C1-C2-C3 order, and OH labels remain red. The component figure retains green fatty-acid blocks,
  gray glycerol, and pink phosphate/alcohol blocks. The shorthand keeps two green curved tails and
  one pink polar head; "Shorthand depiction" remains editable Djot text. Source credits are in SVG
  descriptions and course source materials.

## Reproduction

Run the maintained lipid-class recipe from the slide-builder root; its outputs go under
`_temp/`:

```sh
mkdir -p _temp
out="$PWD/_temp/lipid_classes"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.lipid_classes.build --output-dir "$out")
```

For an individual Ferrum figure, each shipped chemical SVG has an adjacent CDML sidecar. Example raw
render:

```sh
mkdir -p _temp
ferrum render biochem/LECT10/djot/assets/lect10b-lipids_1-fatty_acids/butyric_acid.cdml --output _temp/butyric_acid.raw.svg
```

To match the shipped crop, preserve its root `viewBox`, `width`,
`height`, and default SVG namespace on the raw render. For `butyric_acid.drawn.svg`, the
values are `viewBox="216.159 249.256 163.701 87.798"`, `width="163.701"`, and `height="87.798"`. Every figure's values
are in its adjacent SVG root. Keep raw renders in `_temp/`; do not overwrite the shipped
source. Original image assets remain alongside replacements.

Stable import records: `assets/lect10b-lipids_1-fatty_acids/import_report.json` and `assets/lect10c-lipids_2-phospholipids/import_report.json`.
