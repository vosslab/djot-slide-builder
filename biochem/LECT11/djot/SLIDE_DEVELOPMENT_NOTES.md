# Lecture 11 development notes


## `lect11b-membranes.djot`

[Import report](assets/lect11b-membranes/import_report.json): 54 slides, no hidden slides. Djot ordinal 4 replaces two original slots,
`image_001.jpg` and `image_002.jpg`, with `lect11b-fatty-acid-micelle.drawn.svg` and `lect11b-phospholipid-bilayer.drawn.svg`. The
paired drawings clarify single-tail micelle versus two-leaflet bilayer packing while preserving the
slide comparison. Other membrane images remain for permeability, fluidity, motion, and cholesterol
examples.

## `lect11c-membrane_proteins.djot`

[Import report](assets/lect11c-membrane_proteins/import_report.json): 73 slides, no hidden slides. Ordinal 40 slot 1: `image_029.jpg` ->
`lect11c-transport-modes.drawn.svg`; ordinals 47-52 slot 1: `image_034.jpg`-`image_039.jpg` ->
`lect11c-na-k-pump-step-1.drawn.svg` through `lect11c-na-k-pump-step-6.drawn.svg`. The replacements retain transport notation and the
six-step Na+/K+ pump sequence with a continuous ion-binding pocket. Other structure, channel, and
transport evidence remains in place.

## Recipes

Run from the slide-builder root; outputs go under `_temp/`.

```sh
out="$PWD/_temp/lipid_packing"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.lipid_packing.recipe --output-dir "$out")
```

```sh
out="$PWD/_temp/transport_art"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.transport_art.build --output-dir "$out")
```
