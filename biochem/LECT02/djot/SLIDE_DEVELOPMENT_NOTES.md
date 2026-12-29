# Lecture 02 development notes

For Ferrum drawing and render commands, see the [biochemistry image tools guide](../../../docs/slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md) and the [image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md).

## `lect02b-ch2-water.djot`

Import record: `assets/lect02b-ch2-water/import_report.json`.

- Djot ordinal 20 (second reveal): `image_013.jpg` -> `water-dipole.drawn.svg`; makes partial
  charges, 104.5-degree geometry, and the negative-to-positive net dipole legible. Ordinal 28:
  `image_018.jpg` -> `water-bond-geometry.drawn.svg`; retains the measured covalent and hydrogen-bond
  distances.
- Kept the other water, cell, base-pair, bond-strength, and network figures, including
  both placements of image 014, because they preserve source-specific examples, measurements, and
  reveal progression. The listed replacements are the only water-deck art changes recorded here.
- The functional-group quick question uses `quick_question.drawn.svg`, with its editable
  `quick_question.cdml` source in this deck's asset folder. The glucose solubility question at
  slide 41 reuses `solubility_glucose.drawn.svg` so students can inspect the same molecule in the
  water-solubility context.

## `lect02c-ch2-pH.djot`

Import record: `assets/lect02c-ch2-pH/import_report.json`.

- Historical conversion record: ordinals 24 and 25 replaced `image_013.png` with
  `../ph_buffers/naoh-dissociation.drawn.svg`, preserving the equal-NaOH comparison and ion-count
  question. The live replacement is now `../ph_buffers/naoh-dissociation-servier.svg`.
  The `ph_buffers` recipe below regenerates the archived drawing with dark red oxygen
  (`#a83d3b`) behind the white O labels on the formula unit and hydroxide particles.
- Slides 29, 55, 56, and 69 replace `image_016.png` with `image_016.drawn.svg` for the acetic
  acid/acetate equilibrium. Slide 55 displays both answer choices together, without a click reveal;
  slide 56 provides the explanation. Slide 56 slot 2 and slide 60 slot 2 replace `image_026.png`
  with the structural `image_026.drawn.svg`. Slide 60 retains its native answer click. Other
  pH-deck figures remain as authored.

### Current Servier artwork

- Djot ordinals 10 and 66 replace the source ODP's `image_006.jpg` with
  `../ph_buffers/ph-comparison-servier.svg` for the basic, neutral, and acidic H+ and OH- counts.
  The custom diagram shows 2/7, 5/5, and 7/2 H+/OH- particles,
  respectively. Its beaker paths come from
  `../../../OTHER_REPOS/bioicons/static/icons/cc-by-3.0/Chemistry/Servier/beaker-empty.svg`,
  matched to source ODP slides 10 and 66 (2026) in the SVG metadata.
- Djot ordinals 24 and 25 use `../ph_buffers/naoh-dissociation-servier.svg` for the NaOH
  dissociation question and its answer reveal. It uses two beakers adapted from the same local
  Servier icon; the editable question asks for the pH of 0.1 M NaOH at 25 C.
- The live slide `@citation` blocks credit the beaker to Servier Medical Art via Bioicons under
  CC BY 3.0. Labels, particles, and explanatory text remain authored in Djot or the local SVG.

## `lect02d-ch2-buffers.djot`

Import record: `assets/lect02d-ch2-buffers/import_report.json` (source slide 27 is hidden).

- Historical conversion record: ordinal 5 replaced `image_006.png` with
  `../ph_buffers/buffer-mixing.drawn.svg`. The live replacement is now
  `../ph_buffers/buffer-mixing-servier.svg`. Ordinals 10 and 24: `image_010.png` ->
  `../ph_buffers/phosphate-dissociations.drawn.svg`; preserves all three phosphate dissociations and pKa values.
- Ordinals 10 and 24 also retain `image_009.png`. Its K<sub>a</sub> values of
  7.25 &times; 10<sup>&minus;3</sup> M, 1.38 &times; 10<sup>&minus;7</sup> M, and
  3.98 &times; 10<sup>&minus;13</sup> M give pK<sub>a</sub> values of 2.14, 6.86, and 12.40,
  consistent with `image_012.jpg` on the quiz slide. The course diagram and `image_010.png`
  give 2.12, 7.21, and 12.67. Both sets identify the same most abundant species at pH 7.4,
  H<sub>2</sub>PO<sub>4</sub><sup>&minus;</sup> and HPO<sub>4</sub><sup>2&minus;</sup> (answer B).
- The listed redraws replace the source figures at these placements; other source figures and
  repeated placements remain for continuity with the buffer lesson and worked examples.
- The buffer table compares pK~a~, effective range, temperature coefficient, and molecular mass
  for common buffers at 25 °C; the speaker notes clarify how to interpret those columns and compare
  HEPES with Tris.

### Current Servier artwork

- Djot ordinal 5 replaces source `image_006.png` with `../ph_buffers/buffer-mixing-servier.svg` for
  the HA/A- buffer mixture. The beaker paths come from
  `../../../OTHER_REPOS/bioicons/static/icons/cc-by-3.0/Chemistry/Servier/beaker-empty.svg`;
  the local composition adds the solutions, particles, arrows, and labels.
- The slide's editable `@citation` block credits the adapted beaker to Servier Medical Art via
  Bioicons under CC BY 3.0. The earlier `buffer-mixing.drawn.svg` record above describes the prior
  replacement and is not the live figure.
- For normalized visual comparison, render the local icon and live composite at 900 px on white
  with `rsvg-convert --width 900 --background-color white`.

## `lect02e-ch3-amino_acids.djot`

Slide 46 replaces `image_045.png` and `image_046.png` with L-methionine and L-cysteine
at the same bond scale. Gold marks the sulfur in each. On slides 51-55, the same three
structures replace `image_048.png` through `image_050.png` in their original positions.
Gold marks the side-chain NH2, OH or negatively charged oxygen. The common NH3+ and COO-
backbone isolates the side-chain comparison. The aspartic acid and aspartate examples differ
by one proton. The original PNGs remain with the deck.

The [Ferrum 26.12 recipe](../chemistry/amino.py) contains the isomeric SMILES. Check the
L configurations against [MET](https://www.rcsb.org/ligand/MET),
[CYS](https://www.rcsb.org/ligand/CYS), [ASN](https://www.rcsb.org/ligand/ASN) and
[ASP](https://www.rcsb.org/ligand/ASP). L-cysteine has the R configuration.
Rebuild from the slide repository root with
`source source_me.sh && python3 -m biochem.LECT02.chemistry.amino`.

## Earlier reaction redraw records

These entries record reaction conversions; they do not describe the current Servier illustrations
above.

- `lect02c-ch2-pH.djot`: source slides 29, 56, and 69, slot 1, and slide 55, slot 2, use the
  acetic acid/acetate equilibrium redraw. Slides 56 and 60, slot 2, use the structural redraw. Original PNGs remain in
  `assets/lect02c-ch2-pH/`. Slide 55 shows both answer choices at once; slide 60 keeps its native
  answer click.
- `lect02d-ch2-buffers.djot`: slide 4 redraws hydroxide conversion of acetic acid to acetate;
  slides 16 and hidden 27 use the carbon dioxide/carbonic acid and carbonic acid/bicarbonate
  redraws. Original PNGs remain in `assets/lect02d-ch2-buffers/`. Hidden slide 27 retains a native
  `appear` answer reveal; the answer is 0.8 mM CO2 (the source marked it X).

Reaction placement provenance: `../../../output/biochem_reactions.tsv`.

## Recipes

Run from the slide-builder root; outputs go under `_temp/`.

```sh
out="$PWD/_temp/water_bonds"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.water_bonds.build --output-dir "$out")
```

```sh
out="$PWD/_temp/ph_buffers"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.ph_buffers.build --output-dir "$out")
```
