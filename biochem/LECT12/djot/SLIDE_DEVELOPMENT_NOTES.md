# Lecture 12 sensory decks

Use the [image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md) when updating slide artwork.

Import records list original slide ordinals and assets: `assets/lect12b-sensory_systems_1-intro_smell/import_report.json`, `assets/lect12c-sensory_systems_2-taste_touch/import_report.json`,
`assets/lect12d-sensory_systems_3-sight/import_report.json`, and `assets/lect12e-sensory_systems_4-hearing/import_report.json`. All imported slides are visible; numbering below is
the original Djot/source ordinal, including any hidden slide if present in a future import.

## `lect12b-sensory_systems_1-intro_smell.djot`

- Slides 8 and 14: `image_002.jpg` -> `gpcr_signaling.drawn.svg`; slide 12: `image_005.jpg` ->
  `g_protein_cycle.drawn.svg`. These redrawings keep the source signaling sequence and component names, with
  schematic shapes explicitly not to scale. Retain the original JPGs as source records.
- Slides
  27-28: `image_021.jpg` -> `carvone_pair.drawn.svg`. The paired molecule drawing has no smell names
  by design: slide 27 withholds them for the comparison; slide 28 supplies mint and caraway photos
  and native labels. Keep the original image slot/crop attributes on both references. SMILES used: R
  `CC1=CC[C@H](CC1=O)C(=C)C`; S `CC1=CC[C@@H](CC1=O)C(=C)C`. RDKit assigns CIP R and S, respectively, at atom 4;
  verify stereochemistry after edits.

## `lect12c-sensory_systems_2-taste_touch.djot`

- Slide 20: `image_013.png` -> `image_013.drawn.svg`; slide 46: `image_040.png` ->
  `image_040.drawn.svg`. The former preserves the comparison of odor-specific convergence with bitter
  receptor convergence; the latter shows a schematic seven-pass glutamate receptor, not a measured
  structure. Both source images remain.
- Slide 70: `image_055.jpg` -> `capsaicin.drawn.svg`.
  Preserve the existing image crop/placement attributes. SMILES: `CC(C)/C=C/CCCCC(=O)NCC1=CC(=C(C=C1)O)OC`; RDKit confirms
  formula C18H27NO3 and E alkene geometry. Keep OH, methoxy, amide NH, and trans side chain; recheck
  stereochemistry after edits.

## `lect12d-sensory_systems_3-sight.djot`

- Slide 16: `image_011.jpg` -> `11_cis_retinal.drawn.svg`. Preserve the original retinal image
  crop/placement. SMILES: `CC1=C(/C=C/C(C)=C/C=C\C(C)=C\[CH]=O)C(C)(C)CCC1`. Verify the polyene geometry `(2E,4Z,6E,8E)`
  (aldehyde end toward ring: E,Z,E,E) after any structure edit; the aldehydic hydrogen is explicit.
- Slide 46: `image_040.png` -> `image_040.drawn.svg` and `image_041.png` ->
  `image_041.drawn.svg`. Matched 8x8 isometric RGBE and Bayer filter mosaics retain their source
  blank-cell mask; only cyan becomes the second green in Bayer. Keep original rasters.

## `lect12e-sensory_systems_4-hearing.djot`

- Slide 27: `image_029.jpg` -> `image_029.drawn.svg`. Keep the 2x2 ordering of paired stereocilia
  states, spring attachments, membrane anchors, and stimulation arrows; retain labels "Tip
  link," "Stereocilia," and "Stimulation." The drawing omits the source's textbook art and figure
  number. Source credit: Figure 33.33, *Biochemistry*, Seventh Edition, © 2012 W. H. Freeman and
  Company.

## Reproduction records

The examples below run from the slide-builder root. Each builder writes to an isolated
`_temp` directory, leaving maintained deck assets untouched. The sensory geometry
builder is run once for both decks; its three outputs are the 12D `image_040.drawn.svg` and
`image_041.drawn.svg`, and the 12E `image_029.drawn.svg`.

```sh
mkdir -p _temp/lect12-rebuild
(
  cd /Users/vosslab/nsh/svg-creative-tools
  source source_me.sh && python3 -m illustrations.biochem.gpcr_cycle.build \
    --output-dir /Users/vosslab/Documents/teaching/CLASS/djot-slide-builder/_temp/lect12-rebuild/12b
)
(
  cd /Users/vosslab/nsh/svg-creative-tools
  source source_me.sh && python3 -m illustrations.biochem.bitter_senses.build \
    --output-dir /Users/vosslab/Documents/teaching/CLASS/djot-slide-builder/_temp/lect12-rebuild/12c
)
(
  cd /Users/vosslab/nsh/svg-creative-tools
  source source_me.sh && python3 -m illustrations.biochem.sensory_geometry.build \
    --output-dir /Users/vosslab/Documents/teaching/CLASS/djot-slide-builder/_temp/lect12-rebuild/sensory_geometry
)
```

From the slide-builder root, rerender a chemical drawing with Ferrum on `PATH`; for
example, retinal. The raw Ferrum output is not the shipped cropped drawing. For each of the three
chemical drawings (carvone, capsaicin, and retinal), retain the shipped root attributes, including
its `viewBox` and default SVG `xmlns`, when updating the drawing from raw
output. The raw retinal render has `viewBox="0 0 595.2755905511812 841.8897637795277"`; restore the shipped crop instead of copying
that raw viewBox.

```sh
mkdir -p _temp/lect12-rebuild
ferrum render biochem/LECT12/djot/assets/lect12d-sensory_systems_3-sight/11_cis_retinal.cdml \
  --output _temp/lect12-rebuild/11_cis_retinal.drawn.svg
ferrum validate biochem/LECT12/djot/assets/lect12d-sensory_systems_3-sight/11_cis_retinal.cdml --level typed
```

This Ferrum build reports core validation even when typed validation is requested.

Original raster sources remain beside the generated vector assets.
