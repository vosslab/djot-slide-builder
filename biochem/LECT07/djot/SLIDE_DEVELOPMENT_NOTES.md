# Lecture 07 development notes

Use the [image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md) when updating slide artwork.


## `lect07b-allostery.djot`

Import record: `assets/lect07b-allostery/import_report.json`: 44 slides, no hidden slides. Ordinal 12 slot 1: `image_004.png` ->
`committed_pathway.drawn.svg`; ordinal 17 slot 1: `image_005.png` -> `feedback_inhibition.drawn.svg`; ordinals 39 and
40 slot 1: `image_017.jpg` -> `sequential_binding.drawn.svg`; ordinal 40 slot 2: `image_018.jpg` ->
`sequential_states.drawn.svg`. Preserve A-F/e1-e5 pathway and F feedback to e1; sequential artwork retains
K1-K4 labels above transitions and S in occupied subunits. Remaining original examples, plots, and
mechanisms remain useful to their specific teaching points.

## `lect07c-hemoglobin.djot`

Import record: `assets/lect07c-hemoglobin/import_report.json`: 64 slides, no hidden slides. No image slots changed; original molecular and
quantitative figures remain for their specific structural and binding evidence.

## `lect07xd-irrev_inhib.djot`

Import record: `assets/lect07xd-irrev_inhib/import_report.json`: 25 slides, no hidden slides. Ordinals 6, 10, 16, and 23 slot 1:
`image_002.png`, `image_005.png`, `image_009.png`, and `image_017.png` respectively
-> same basenames with `.drawn.svg`. Renewed generic modification, ubiquitin chain, cAMP/PKA
state, and phosphorylation summary preserve the lecture's labels and mechanism. Detailed mechanism
art and review questions remain in place.

## `lect07xe-ligand_binding.djot`

Import record: `assets/lect07xe-ligand_binding/import_report.json`: 28 slides, no hidden slides.
`image_001.jpg` and its quantitative ligand-binding plot remain linked; affinity equations, plots,
and drug examples are retained as the deck's evidence and applications. Slide 23's reaction image
replacement is documented below.

## Recipes

Run from the slide-builder root; outputs go under `_temp/`.

```sh
out="$PWD/_temp/allostery"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.allostery.build --output-dir "$out")
```

```sh
out="$PWD/_temp/modification"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.modification.build --output-dir "$out")
```

## `lect07xe-ligand_binding.djot`

Deck slide 23 replaces `image_019.png` with the shared `image_019.drawn.svg`
Michaelis-Menten rate scheme E + S &#x21CC; ES &#x21CC; E + P. Both reversible arrow pairs
are drawn; k&#x208B;&#x2082; is omitted from the labels. Slides 20-21 retain their original
equation artwork as separate examples. See `../../../output/biochem_reactions.tsv`.
