# Lecture 05 development notes


## `lect05b-enzymes.djot`

[Import report](assets/lect05b-enzymes/import_report.json): 70 slides, no hidden slides. Djot ordinals 48 and 51: `image_016.jpg` ->
`lock_key.drawn.svg`; `image_020.jpg` -> `induced_fit.drawn.svg`. Shared substrate contour and
corresponding fitted pocket preserve the source's binding geometry; the open induced-fit pocket is
wider/flatter. Other images remain, including enzyme classification/reference imagery and examples
whose photographic or detailed chemical context is useful.

## `lect05c-thermo.djot`

[Import report](assets/lect05c-thermo/import_report.json): 66 slides, no hidden slides. No image slots changed. Existing
reaction/free-energy plots, equations, and worked questions remain because their distinct data,
annotations, and instructional sequences are retained directly.

## `lect05d-kinetics_intro.djot`

[Import report](assets/lect05d-kinetics_intro/import_report.json): 15 slides, no hidden slides. Ordinal 8 slot 2 and ordinal 14 slot 2:
`image_004.png` -> `energy_profile.drawn.svg`; ordinal 12 slot 1: `image_007.png` ->
`progress_vs_time.drawn.svg`. The first diagram shows catalysis lowering activation energy without changing
reaction delta-G; the second shows faster product formation toward the shared equilibrium.
`image_008.jpg` remains as the quantitative rate table; other source diagrams remain where their
distinct context is useful.

## Recipes

Run from the slide-builder root; outputs go under `_temp/`.

```sh
out="$PWD/_temp/enzyme_fit"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.enzyme_fit.build --output-dir "$out")
```

```sh
out="$PWD/_temp/energetics"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.energetics.build --output-dir "$out")
```
