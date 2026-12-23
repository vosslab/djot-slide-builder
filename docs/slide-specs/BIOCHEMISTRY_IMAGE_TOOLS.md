# Biochemistry image tools

Use the tool that matches the scientific object. Keep source structures and generation notes with
the delivered art so a figure can be checked and rebuilt. Command examples use Bash from the
slide-builder repository root. Companion repositories are under `$HOME/nsh`.

## Choose a tool

| Need | Tool | Best output |
| --- | --- | --- |
| Molecules, reactions, Fischer/Haworth projections | Ferrum Chemical Forge | CDML plus finished SVG |
| Protein from PDB/mmCIF coordinates | goodsell-oxillustrate-rs | WebP with scene JSON |
| A protein motion aid | protein-structure-animator | Animated WebP plus inputs and command |
| Enzymes, cells, membranes, and teaching schematics | svg-creative-tools | SVG recipe plus `.drawn.svg` |

## Ferrum chemistry and sugars

Ferrum draws explicit structures and reactions. Its `convert` command accepts SMILES and writes
CDML. `coords` lays out the structure and `render` creates SVG. The command below was exercised with
ethanol. Ferrum does not overwrite an existing output, so make a fresh scratch directory for each
run.

```sh
mkdir -p _temp
out="$(mktemp -d "$PWD/_temp/ferrum.XXXXXX")"
F="${FERRUM:-$HOME/nsh/RUST/ferrum-chemical-forge/build/bin/ferrum}"
# Build in the Ferrum repository with ./build.sh, or set FERRUM to its built binary.
printf 'CCO\n' > "$out/ethanol.smi"
"$F" convert "$out/ethanol.smi" --to cdml -o "$out/ethanol.cdml"
"$F" coords "$out/ethanol.cdml" -o "$out/ethanol.coords.cdml"
"$F" render "$out/ethanol.coords.cdml" -o "$out/ethanol.svg"
```

Before rendering a reaction, name the net transformation and check the atom balance. For example,
in phosphoglucose isomerase, glucose-6-phosphate and fructose-6-phosphate have the same formula.
In the open-chain forms, the carbonyl changes position from C1 to C2 through an isomerization.
For a static comparison, draw the net structures and reaction arrow, and show proton/water participants only when the chosen reaction convention calls
for them. If teaching oxygen fate, trace each oxygen from a stated reactant to product and mark
that path consistently. Color emphasis alone does not establish atom identity. Verify charges,
protonation, stereochemistry, and labels against a trusted source before using the scheme.

Sugar drawing support is bounded. Ferrum's `haworth` route is for two closed sugar rings connected
by a glycosidic bridge, not a general monosaccharide generator. The external
`data/sugar_codes.yaml` lists 106 codes, but it does not enumerate every stereoisomer. The Biology
Problems question-set script at
`~/nsh/PROBLEMS/biology-problems/problems/biochemistry-problems/carbs/make_all_carbs.sh`
uses sugarlib. PGML generation is separate. Check each output by hand: D/L, ring size, anomer,
every OH direction, charges, and the stated answer must agree.

For the water-properties quick question in LECT02, render its checked-in CDML directly; it is
already laid out, so do not run `coords`:

```sh
mkdir -p _temp/active_spring/recipe_checks
F="${FERRUM:-$HOME/nsh/RUST/ferrum-chemical-forge/build/bin/ferrum}"
"$F" render biochem/LECT02/djot/assets/lect02b-ch2-water/quick_question.cdml \
  -o _temp/active_spring/recipe_checks/quick_question.svg
rsvg-convert --width 900 --background-color white \
  --output _temp/active_spring/recipe_checks/quick_question.png \
  _temp/active_spring/recipe_checks/quick_question.svg
```

The glucose Fischer drawing in LECT08B is also a ready-to-use, composed SVG. Its exact-byte copies
are [`LECT02 solubility_glucose.drawn.svg`](../../biochem/LECT02/djot/assets/lect02b-ch2-water/solubility_glucose.drawn.svg)
and [`BIOL301 LECT02 solubility_glucose.drawn.svg`](../../biol301/LECT02/djot/assets/lect02c-ch03-water/solubility_glucose.drawn.svg).
All three files have SHA-256
`a920350072ec2ef56c9d8a3e61308cdb5c336692684e35a5f68843c7fea31336`. Keep the CDML source when
a chemically editable projection is needed.

Shipped examples include [Fischer D-fructose](../../biochem/LECT08/djot/assets/lect08b-carbs_1-monosaccharides/recovered_12.drawn.svg)
and [Haworth glucose](../../biochem/LECT08/djot/assets/lect08b-carbs_1-monosaccharides/recovered_06.drawn.svg).
Their CDML files are the editable structural sources. The `.drawn.svg` files are the composed
figures. These known-good projections are already arranged, so validate and render them without
running `coords`, which could change the projection layout. Preview each raw SVG with
`rsvg-convert`:

```sh
F="${FERRUM:-$HOME/nsh/RUST/ferrum-chemical-forge/build/bin/ferrum}"
mkdir -p _temp
out="$(mktemp -d "$PWD/_temp/ferrum-projections.XXXXXX")"
base=biochem/LECT08/djot/assets/lect08b-carbs_1-monosaccharides
for id in recovered_12 recovered_06; do
  "$F" validate "$base/$id.cdml" --level structural
  "$F" render "$base/$id.cdml" -o "$out/$id.raw.svg"
  rsvg-convert -b white -o "$out/$id.png" "$out/$id.raw.svg"
done
```

`recovered_12` is D-fructose in Fischer form and `recovered_06` is D-glucose in Haworth form.
Raw Ferrum renders may need the delivered SVG canvas and text treatment restored. See the
[LECT08 development notes](../../biochem/LECT08/djot/SLIDE_DEVELOPMENT_NOTES.md).

## Protein structure images

`goodsell-oxillustrate-rs` renders PDB IDs or local PDB/mmCIF files. Build its CLI from that
repository with `cargo build --release --locked`. Its executable is normally
`$HOME/nsh/RUST/goodsell-oxillustrate-rs/target/release/illustrate`.
The PDB-ID route fetches coordinates from RCSB. Use a local coordinate file for offline work.
Choose the biological assembly and inspect chain IDs, ligands, crop, and scene colors before
adopting a render. For example, this renders hemoglobin 2HHB assembly 1 with the lecture's scene:

```sh
mkdir -p _temp
out="$(mktemp -d "$PWD/_temp/2hhb.XXXXXX")"
illustrate="$HOME/nsh/RUST/goodsell-oxillustrate-rs/target/release/illustrate"
scene=biochem/LECT03/djot/assets/lect03e-protein_4-fold/hemoglobin_2hhb.json
"$illustrate" --pdb 2hhb --assembly 1 --scene "$scene" --output "$out/hemoglobin.webp"
```

For offline work, put the coordinate file at `_temp/2HHB.cif`. Keep the same `out`, `illustrate`,
and `scene` definitions, and replace only the final command with:

```sh
"$illustrate" "$PWD/_temp/2HHB.cif" --assembly 1 --scene "$scene" --output "$out/hemoglobin.webp"
```

The lecture scene colors alpha and beta chains separately and highlights hemes. See the
[LECT03 development notes](../../biochem/LECT03/djot/SLIDE_DEVELOPMENT_NOTES.md) for the local
mmCIF alternative and canvas handling. Keep the coordinate source (or its PDB ID and URL),
assembly, scene JSON, and command as provenance.

## Protein motion aids

The `protein-structure-animator` example uses deposited GroEL 1OEL assembly 1 to show a rigid
viewpoint turn of its two heptameric rings. It does not show a conformational change, GroES, ATP,
or a folding cycle. From the slide-builder root, the documented command is:

```sh
(cd "$HOME/nsh/protein-structure-animator" || exit 1
 test -s output/inputs/1oel_assembly1.cif || bash examples/download_inputs.sh || exit 1
 source source_me.sh && python3 -m examples.groel_rotation.biochem \
   --illustrate ../RUST/goodsell-oxillustrate-rs/target/release/illustrate)
```

Downloading the input requires network access if the file is absent.
This writes 500 unique 640 × 640 frames at 25 fps (40 ms each) for a 20-second turn, preserving
the native coordinates. FFmpeg must include `libwebp_anim`; the recipe encodes a lossy animation
with quality 82 and an infinite loop. It writes frames and
`output/biochem_groel/animation.webp`. Copy the reviewed animation to the lecture asset path in
the [LECT03 notes](../../biochem/LECT03/djot/SLIDE_DEVELOPMENT_NOTES.md). In the current course
copy, the animation is 22,911,008 bytes (21.85 MiB), down from 76,006,976 bytes. The original PNG
frames remain available in the generator output. This optional viewing aid is for slide 27 and is
not embedded in the Djot slide. Review it at presentation size and label what it does and does not
represent.

## Biology teaching diagrams

Use `svg-creative-tools` for conceptual figures such as enzyme fit, cells, or membranes. Its
components and complete recipes live in `$HOME/nsh/svg-creative-tools`. From this repository root,
the shipped Lecture 05 enzyme-fit recipe can be regenerated and previewed with:

```sh
mkdir -p _temp
out="$(mktemp -d "$PWD/_temp/enzyme-fit.XXXXXX")"
(cd "$HOME/nsh/svg-creative-tools" && source source_me.sh && \
  python3 -B -m illustrations.biochem.enzyme_fit.build --output-dir "$out")
rsvg-convert --width 1200 --background-color white \
  --output "$out/lock_key.png" "$out/lock_key.drawn.svg"
```

The recipe emits lock-key and induced-fit SVGs. Inspect geometry, labels, crop, and white fills at
the intended display size. See the [LECT05 notes](../../biochem/LECT05/djot/SLIDE_DEVELOPMENT_NOTES.md)
and the [raster image guide](RASTER_IMAGE_GUIDE.md) for asset handling.

## Classroom activity figures

These compact recipes produce the worksheets and answer choices used in classroom activities.
Run them from this repository root so the output stays in the slide-builder's review area:

```sh
mkdir -p _temp/active_spring/recipe_checks
out="$PWD/_temp/active_spring/recipe_checks"
tools="$HOME/nsh/svg-creative-tools"
(cd "$tools" && source source_me.sh && \
  python3 -B -m illustrations.biochem.gel_worksheet.recipe --output-dir "$out/gel")
(cd "$tools" && source source_me.sh && \
  python3 -B -m illustrations.biochem.gel_worksheet.six_proteins --output-dir "$out/six_proteins")
(cd "$tools" && source source_me.sh && \
  python3 -B -m illustrations.biochem.kinetics_choices.recipe --output-dir "$out/kinetics")
```

The gel worksheet writes `blank.drawn.svg`, `solution.drawn.svg`, and `identify.drawn.svg`;
the staged six-protein worksheet writes `six_15.drawn.svg` through `six_26.drawn.svg`; and the
kinetics choices write `three_plots.drawn.svg`. Preview a selected state with:

```sh
rsvg-convert --width 900 --background-color white \
  --output _temp/active_spring/recipe_checks/six_15.png \
  _temp/active_spring/recipe_checks/six_proteins/six_15.drawn.svg
```

The gel figures map each protein's pI to the horizontal pH scale and molecular mass to the
vertical logarithmic scale. Stage the clues first, then reveal the scale and protein identities;
this lets students predict each spot from pI and mass before seeing the answer. The kinetics
figures present three Lineweaver–Burk choices for students to interpret. The SVG artwork is
generated from Python recipes; the surrounding slide text and the exported ODP remain editable.

## Place and review artwork

Embed an accepted vector with a relative Djot path and useful alt text, for example in
`lect05b-enzymes.djot`:

```djot
![Enzyme binding](assets/lect05b-enzymes/lock_key.drawn.svg)
```

Use `.drawn.svg` for vector-only artwork and
`.image.svg` when the SVG embeds raster artwork. Keep the editable source (CDML, drawing recipe,
scene, or coordinate file) and provenance beside the asset or in the lecture development notes.
An image can be static while slide text remains editable. Only the ODP itself must be editable.

Check scientific evidence and the final crop at classroom size. Build the ODP and its PDF, then
inspect both, including a static PDF view of any animated asset. Keep generated previews and
intermediates in `_temp/`; do not promote scratch renders as finished artwork. Follow the
[slide authoring guide](AUTHORING_GUIDE.md), [raster image guide](RASTER_IMAGE_GUIDE.md), and
[slide conversion checklist](../SLIDE_CONVERSION_CHECKLIST.md) for placement and output review.

For reaction motion examples, see the standalone
[hemiacetal and enolase prototype](../../prototype/biochem_reaction_motion.djot), its
[offline HTML trial](../../output/biochem_reaction_motion.html), and the
[animated WebP folder](../../output/biochem_animated_webp/). These are optional classroom trials.
The optional 11-second standalone [G6P equilibrium animation](../../prototype/assets/biochem_reaction_motion/g6p_equilibrium.animated.webp)
is published for 05C Sample Question 2. It plots G6P formation from 0.20 M G1P, keeping the total
G1P plus G6P at 0.20 M. The slide's equilibrium values, 0.19 M G6P and 0.01 M G1P, give a
19:1 ratio. The curves with and without enzyme use illustrative rates to show different
approaches to the same equilibrium. They are not measured kinetics, and the animation is not
automatically included in classroom slides.

A still with simultaneous highlights on the preceding slide lets students compare starting and
ending structures without motion. Use animation when motion helps students see the net change or
compare energetics, such as reaction rate versus ΔG at fixed conditions. For animation, keep the
substrate in place, switch the changed bonds together, and leave out the reaction arrow. Keep all
bonds dark and complete. This shows a schematic net change; the timing does not establish a
mechanism. For hemiacetal formation, trace the oxygens once to establish their identities, then
compare the still and the net product. For enolase, emphasize that product PEP retains phosphate
and ATP forms separately. Do not imply a literal proton path. If a still communicates the result
clearly, use the still.

The reaction-motion recipe uses Pillow and `rsvg-convert` to write `hemiacetal.animated.webp` and
`enolase.animated.webp`, each 9 seconds long. The equilibrium recipe writes
`g6p_equilibrium.animated.webp`. From the slide-builder root, generate all three into a review
folder with:

```bash
mkdir -p _temp
out="$(mktemp -d "$PWD/_temp/reaction-motion.XXXXXX")"
(cd "$HOME/nsh/svg-creative-tools" && source source_me.sh && \
  python3 -B -m illustrations.biochem.reaction_motion.build --output-dir "$out" && \
  python3 -B -m illustrations.biochem.energetics.equilibrium --output-dir "$out")
```

The commands produce three WebPs and no contact sheets. When Djot names `hemiacetal.animated.gif`
and that GIF is absent, the builder encodes its matching
`hemiacetal.animated.webp` into the ODP as GIF. A direct WebP link embeds the WebP. PDF displays
the opening frame as a static image. See [USAGE.md](../USAGE.md) for export-only SVG-to-WebP
conversion at 128 KiB, or 12 KiB for SVGs with linear or radial gradients, and the 1 MiB PDF size
goal.
