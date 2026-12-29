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

Run from the slide-builder root. Each recipe owns the final geometry and labels for the assets
it exports. `gpcr_cycle` builds the signaling pathway and G-protein cycle for 12B. `bitter_senses`
builds `image_013.drawn.svg` and `image_040.drawn.svg` for 12C. `sensory_geometry` builds the
12D `image_040.drawn.svg` and `image_041.drawn.svg` mosaics and the 12E `image_029.drawn.svg`
tip-link comparison. Match a filename to its recipe and lecture before placing it.

```sh
out="$PWD/_temp/lect12-rebuild"
(
  cd ~/nsh/svg-creative-tools
  source source_me.sh && python3 -m illustrations.biochem.gpcr_cycle.build \
    --output-dir "$out/12b"
)
(
  cd ~/nsh/svg-creative-tools
  source source_me.sh && python3 -m illustrations.biochem.bitter_senses.build \
    --output-dir "$out/12c"
)
(
  cd ~/nsh/svg-creative-tools
  source source_me.sh && python3 -m illustrations.biochem.sensory_geometry.build \
    --output-dir "$out/sensory_geometry"
)
```

The adjacent CDML files hold the complete carvone, capsaicin, and retinal structures and
captions. They use `show="no"` on skeletal carbons and narrower terminal double-bond lanes
to keep the bonds joined at the carbon vertices. Use Ferrum 26.12.0 to render the sidecars.
Keep the shipped SVG root, title, and description. For carvone and retinal, replace the
groups after `desc` with all the groups from the raw SVG, including the captions. For
capsaicin, replace the contents of its existing `translate(10 8) scale(0.95)` group.
Verify stereo assignments as described above.

```sh
mkdir -p _temp/lect12-rebuild
FERRUM="$HOME/nsh/RUST/ferrum-chemical-forge/build/bin/ferrum"
retinal=biochem/LECT12/djot/assets/lect12d-sensory_systems_3-sight/11_cis_retinal.cdml
"$FERRUM" validate "$retinal"
"$FERRUM" render "$retinal" --to svg -o _temp/lect12-rebuild/11_cis_retinal.raw.svg
```

Original raster sources remain beside the generated vector assets.
