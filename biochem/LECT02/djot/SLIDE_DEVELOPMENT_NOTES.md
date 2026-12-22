# Lecture 02 development notes

## `lect02b-ch2-water.djot`

Import record: [water import report](assets/lect02b-ch2-water/import_report.json).

- Djot ordinal 20 (second reveal): `image_013.jpg` -> `water-dipole.drawn.svg`; makes partial
  charges, 104.5-degree geometry, and the negative-to-positive net dipole legible. Ordinal 28:
  `image_018.jpg` -> `water-bond-geometry.drawn.svg`; retains the measured covalent and hydrogen-bond
  distances.
- Kept the other water, cell, base-pair, bond-strength, and network figures, including
  both placements of image 014, because they preserve source-specific examples, measurements, and
  reveal progression. All other art remains unchanged.

## `lect02c-ch2-pH.djot`

Import record: [pH import report](assets/lect02c-ch2-pH/import_report.json).

- Ordinals 24 and 25: `image_013.png` -> `../ph_buffers/naoh-dissociation.drawn.svg`; preserves the equal NaOH beaker
  comparison and ion-count question without revealing the pH answer.
- All other figures remain
  unchanged to retain the authored worked calculations and their reveal sequence.

## `lect02d-ch2-buffers.djot`

Import record: [buffer import report](assets/lect02d-ch2-buffers/import_report.json) (source slide 27 is hidden).

- Ordinal 5: `image_006.png` -> `../ph_buffers/buffer-mixing.drawn.svg`; makes reversible HA/A- buffering concrete
  with an atom- and charge-balanced schematic snapshot. Ordinals 10 and 24: `image_010.png` ->
  `../ph_buffers/phosphate-dissociations.drawn.svg`; preserves all three phosphate dissociations and pKa values.
- Kept other
  source figures and their repeated placements for continuity with the original buffer lesson and
  worked examples.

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
