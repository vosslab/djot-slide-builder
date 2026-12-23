# Lecture 05 development notes

For Ferrum commands and the SVG recipe source path, see the [biochemistry image tools guide](../../../docs/slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md) and the [image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md).


## `lect05b-enzymes.djot`

Import record: `assets/lect05b-enzymes/import_report.json`: 70 slides, no hidden slides. Djot ordinals 48 and 51: `image_016.jpg` ->
`lock_key.drawn.svg`; `image_020.jpg` -> `induced_fit.drawn.svg`. Shared substrate contour and
corresponding fitted pocket preserve the source's binding geometry; the open induced-fit pocket is
wider/flatter. Other images remain, including enzyme classification/reference imagery and examples
whose photographic or detailed chemical context is useful.

### Approved reaction redraws

- Slides 37-43 replace reaction figures with Ferrum CDML redraws and companion graphs
  (`image_006` through `image_012`); the original PNGs and editable CDML files remain alongside
  the SVGs. The native multiple-choice question and answer states are retained. Slide 41's speaker
  notes record that the original labels glycine, pyruvate, formate, and alanine conflict with the
  apparent two-carbon lower-left product if R1 = H. The redraw uses generic R1/R2 labels and does
  not resolve that source ambiguity. See `../../../output/biochem_reactions.tsv`.
- The enolase motion study is a separate prototype; it is not a production slide animation.

## `lect05c-thermo.djot`

Import record: `assets/lect05c-thermo/import_report.json`: 66 slides, no hidden slides. Slides 45-53 use Ferrum CDML redraws with companion graphs for the G1P/G6P and DHAP/GAP
reaction figures; original PNGs and CDML files remain. On slide 49, the displayed calculation
`-2.47 ln(19)` is approximately -7.27 kJ; the source slide reports -7.2 kJ. The G1P to G6P
reaction is treated as a net conversion, so the equilibrium ratio is [G6P]/[G1P] = 19. Other
reaction/free-energy plots, equations, and worked questions remain because their distinct data,
annotations, and instructional sequences are retained directly.

Physical slides 28 and 29 use `exergonic.drawn.svg` and `endergonic.drawn.svg` for free-energy
sign predictions. Their original `image_011.jpg` and `image_012.jpg` files remain. The figures use
the existing `svg-creative-tools` energetics recipe. Slide 34 keeps the reaction scheme in
`image_013.png`, removes its repeated equation, and prompts students to predict how product
accumulation changes Q.

### Current Servier artwork

- Source slide 16, "2nd Law of Thermodynamics," combines the imported `image_006.png` and
  `image_007.png` into `dye-mixing-servier.svg`. It shows the same 32 red dye dots in the initial
  concentrated state and the dispersed state, with water beakers and a pipette. The vessel and
  pipette are adapted from local
  `../../../OTHER_REPOS/bioicons/static/icons/cc-by-3.0/Chemistry/Servier/beaker-empty.svg`
  and
  `../../../OTHER_REPOS/bioicons/static/icons/cc-by-3.0/Chemistry/Servier/pipette-plastic.svg`
  Servier icons. Original composition and particles are by Neil Voss.
- The editable slide `@citation` block credits the beaker and pipette to Servier Medical Art via
  Bioicons under CC BY 3.0. The SVG metadata records source slide 16 and these adaptations.
- For normalized visual comparison, render both local icons and the live composite at 900 px on
  white with `rsvg-convert --width 900 --background-color white`.

## `lect05d-kinetics_intro.djot`

Import record: `assets/lect05d-kinetics_intro/import_report.json`: 15 slides, no hidden slides. Ordinal 8 slot 2 and ordinal 14 slot 2:
`image_004.png` -> `energy_profile.drawn.svg`; ordinal 12 slot 1: `image_007.png` ->
`progress_vs_time.drawn.svg`. The first diagram shows catalysis lowering activation energy without changing
reaction delta-G; the second shows faster product formation toward the shared equilibrium.
`image_008.jpg` remains as the quantitative rate table; other source diagrams remain where their
distinct context is useful.

The rate-versus-equilibrium comparison uses `progress_vs_time.drawn.svg`: enzyme increases the
early product-formation rate while both curves reach the same equilibrium concentration. The
paired concentration-data activity is in [`kinetics_activity.md`](../kinetics_activity.md); its
simulated G6P/G1P rows contrast early rates with the shared late composition and equilibrium ratio.

## Recipes

Run from the slide-builder root; outputs go under `_temp/`.

```sh
out="$PWD/_temp/enzyme_fit"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.enzyme_fit.build --output-dir "$out")
```

```sh
out="$PWD/_temp/energetics"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.energetics.delta_g --output-dir "$out")
```
