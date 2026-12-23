# Lecture 02 development notes

For Ferrum drawing and render commands, see the [biochemistry image tools guide](../../../docs/slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md).

## `lect02b-ch2-water.djot`

Import record: [water import report](assets/lect02b-ch2-water/import_report.json).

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

Import record: [pH import report](assets/lect02c-ch2-pH/import_report.json).

- Ordinals 24 and 25: `image_013.png` -> `../ph_buffers/naoh-dissociation.drawn.svg`; preserves the equal NaOH beaker
  comparison and ion-count question without revealing the pH answer.
- Slides 29, 55, 56, and 69 replace `image_016.png` with `image_016.drawn.svg` for the acetic
  acid/acetate equilibrium. Slide 55 displays both answer choices together, without a click reveal;
  slide 56 provides the explanation. Slide 56 slot 2 and slide 60 slot 2 replace `image_026.png`
  with the structural `image_026.drawn.svg`. Slide 60 retains its native answer click. Other
  pH-deck figures remain as authored.

## `lect02d-ch2-buffers.djot`

Import record: [buffer import report](assets/lect02d-ch2-buffers/import_report.json) (source slide 27 is hidden).

- Ordinal 5: `image_006.png` -> `../ph_buffers/buffer-mixing.drawn.svg`; makes reversible HA/A- buffering concrete
  with an atom- and charge-balanced schematic snapshot. Ordinals 10 and 24: `image_010.png` ->
  `../ph_buffers/phosphate-dissociations.drawn.svg`; preserves all three phosphate dissociations and pKa values.
- The listed redraws replace the source figures at these placements; other source figures and
  repeated placements remain for continuity with the buffer lesson and worked examples.
- The buffer table compares pK~a~, effective range, temperature coefficient, and molecular mass
  for common buffers at 25 °C; the speaker notes clarify how to interpret those columns and compare
  HEPES with Tris. The earlier buffer-mixing schematic supplies a particle-level example for the
  acid-base pair concept.

## Approved reaction redraws

- `lect02c-ch2-pH.djot`: source slides 29, 56, and 69, slot 1, and slide 55, slot 2, use the
  acetic acid/acetate equilibrium redraw. Slides 56 and 60, slot 2, use the structural redraw. Original PNGs remain in
  `assets/lect02c-ch2-pH/`. Slide 55 shows both answer choices at once; slide 60 keeps its native
  answer click.
- `lect02d-ch2-buffers.djot`: slide 4 redraws hydroxide conversion of acetic acid to acetate;
  slides 16 and hidden 27 use the carbon dioxide/carbonic acid and carbonic acid/bicarbonate
  redraws. Original PNGs remain in `assets/lect02d-ch2-buffers/`. Hidden slide 27 retains a native
  `appear` answer reveal; the answer is 0.8 mM CO2 (the source marked it X).

Reaction placement provenance: [reaction placement map](../../../output/biochem_reactions.tsv).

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
