# Lecture 05 development notes

For Ferrum commands and the SVG recipe source path, see the [biochemistry image tools guide](../../../docs/slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md) and the [image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md).


## `lect05b-enzymes.djot`

Import record: `assets/lect05b-enzymes/import_report.json`: 70 slides, no hidden slides. Djot ordinals 48 and 51: `image_016.jpg` ->
`lock_key.drawn.svg`; `image_020.jpg` -> `induced_fit.drawn.svg`. Shared substrate contour and
corresponding fitted pocket preserve the source's binding geometry; the open induced-fit pocket is
wider/flatter. Other images remain, including enzyme classification/reference imagery and examples
whose photographic or detailed chemical context is useful.

### Approved reaction redraws

- Slides 37-43 retain the reaction classification questions and the click reveals. The original
  PNGs and earlier CDML redraws (`image_006` through `image_012`) remain in the asset folder.
- Slide 41 uses [amino-transfer.drawn.svg](assets/lect05b-enzymes/amino-transfer.drawn.svg).
  The [EC 2.6.1.44 reaction](https://enzyme.expasy.org/EC/2.6.1.44) identifies the two-carbon
  product as glyoxylate. Formate would lose a carbon. Ferrum highlights the amino nitrogen
  in glycine and L-alanine. The [recipe](../chemistry/transferase.py) records the isomeric
  SMILES. Both sides have five carbons and net charge -1.
- Slide 28 uses a Ferrum loop for [enolase](https://enzyme.expasy.org/EC/4.2.1.11).
  Slide 27 asks for a prediction. Slide 39 retains the static comparison for classification.
  The [reaction](../chemistry/enolase.json) and [starting structure](../chemistry/2pg.cdml)
  use the [glycolysis catalog](../../../biol301/LECT11/chemistry/respiration.yaml) entries
  for (2R)-2-phosphoglycerate and PEP. The hashed C2-H wedge shows the starting configuration.
  Ferrum's `energetic` style shortens the orange bonds together, holds them intact,
  then releases H and OH. The carbon skeleton stays fixed as the C2-C3 bond doubles.
  The O-H pair moves as one fragment and the second H joins it at a 104.5-degree angle.
  Ferrum adds orange bursts at cleavage and a blue spiral as the new O-H bond
  forms. Reserve yellow for the C2-C3 bond and its carbons. The effects illustrate
  changes in bonding and convey no energy or kinetic data.
  Ferrum clears the substrate name at cleavage. The final hold names PEP and water
  under their structures. Keep the full reaction in the slide caption for print.
  The earlier heat-flow study remains in the prototype deck.

Use a Ferrum 26.12 build with `molecule_names` and bond accents. Check that the hashed wedge stays
visible during compression and the bursts clear before the final hold. Earlier
builds share the version number. Render from the slide repository root.

```bash
source source_me.sh && python3 -m biochem.LECT05.chemistry.transferase
ferrum="$HOME/nsh/RUST/ferrum-chemical-forge/build/bin/ferrum"
reaction=biochem/LECT05/chemistry/enolase.json
out=$(mktemp -d _temp/enolase.XXXXXX)
"$ferrum" reaction validate "$reaction"
"$ferrum" reaction animate "$reaction" -o "$out/enolase.animated.webp"
```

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
