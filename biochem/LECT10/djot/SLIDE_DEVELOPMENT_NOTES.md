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

The `lipid_classes` recipe owns the fatty-acid packing, glycerophospholipid component, and shorthand
figures, including the padded shorthand viewport. Run it from the slide-builder root.

```sh
mkdir -p _temp
out="$PWD/_temp/lipid_classes"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.lipid_classes.build --output-dir "$out")
```

The editable `.drawn.svg` files own the final crops and the three live C18 row labels. The adjacent
CDML stores the exact chemistry and atom coordinates. To update the fatty-acid structures, copy the
relevant CDML to `_temp/` and use a Ferrum build with the `--skeletal` option.

```sh
mkdir -p _temp
cp biochem/LECT10/djot/assets/lect10b-lipids_1-fatty_acids/butyric_acid.cdml _temp/butyric_acid.cdml
# Remove the individual font elements under carbon atoms in the scratch sidecar.
ferrum render _temp/butyric_acid.cdml --skeletal --output _temp/butyric_acid.raw.svg
```

Use the same skeletal settings for the two butyrate exports. For the C18 comparison, also set
the scratch CDML `standard` element's `line_width` to `2.45px`, set oxygen font size to `22`,
and remove the old standalone text records before rendering. In a copy of the finished SVG,
replace the molecular geometry with the scratch export and retain the live row labels and
accessible description. Compare both lecture copies together. Glycerol uses its regular Ferrum
export and retains its authored carbon numbering and red OH labels.

Keep the shipped root `viewBox`, `width`, `height`, and default SVG namespace when incorporating
exported geometry. For `butyric_acid.drawn.svg`, the crop is
`viewBox="216.159 249.256 163.701 87.798" width="163.701" height="87.798"`. Preserve the
terminal OH for the acid and the negative charge for each carboxylate.

Stable import records: `assets/lect10b-lipids_1-fatty_acids/import_report.json` and `assets/lect10c-lipids_2-phospholipids/import_report.json`.
