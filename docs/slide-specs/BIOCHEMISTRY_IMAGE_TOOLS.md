# Biochemistry image tools

Use the tool that matches the scientific object. Keep source structures and generation notes with
the delivered art so a figure can be checked and rebuilt. Command examples use Bash from the
slide-builder repository root. Companion repositories are under `$HOME/nsh`.

## Choose a tool

For figure replacement and source matching, see
[IMAGE_REPLACEMENT_CHECKLIST.md](IMAGE_REPLACEMENT_CHECKLIST.md).
Apply the [scientific illustration standard](SCIENTIFIC_ILLUSTRATION_STANDARD.md) to the
generated or placed artwork.

| Need | Tool | Best output |
| --- | --- | --- |
| Explicit 2D structures and reactions | Ferrum Chemical Forge Rust CLI | SVG from verified isomeric SMILES and the required projection |
| Protein from PDB/mmCIF coordinates | goodsell-oxillustrate-rs | Editable SVG or WebP with scene JSON |
| A protein motion aid | protein-structure-animator | Animated WebP plus inputs and command |
| Enzymes, cells, membranes, and teaching schematics | svg-creative-tools | SVG recipe plus `.drawn.svg` |
| A fixed BPQ item with its prompt, data, choices, figure, and key | `~/nsh/PROBLEMS/biology-problems/problems/biochemistry-problems/electrophoresis/` | One preserved question variant, such as LECT04C |
| Servier biology icons | `OTHER_REPOS/bioicons/static/icons/cc-by-3.0/` | Normalize locally and credit the source, such as LECT04E |

Use plain `.svg` for licensed third-party artwork adapted locally, `.drawn.svg` for original
vector artwork, and standalone WebP for original or instructor-owned raster artwork. Keep
third-party raster photos or plots local in their original PNG or JPEG format.

## Ferrum chemistry and sugars

Use verified isomeric SMILES (IsoSMILES) for explicit 2D chemistry, including structures placed
inside published textbook figures. Generate the requested projection with a qualified CLI route
and preserve the generated atom-and-bond geometry when composing each figure. Keep the source
IsoSMILES, Ferrum version, and command so authors can regenerate the structure. Follow the
[chemistry requirements](SCIENTIFIC_ILLUSTRATION_STANDARD.md#generate-explicit-2d-chemistry)
for checking the molecule and projection.

The default executable is `$HOME/nsh/RUST/ferrum-chemical-forge/build/bin/ferrum`. Ferrum preserves
existing output files, so use a fresh scratch directory for each run.

To build Ferrum for new chemistry work, follow that repository's `docs/INSTALL.md`, run
`./build.sh` from its root, and verify `build/bin/ferrum --version`. In direct CLI examples,
`FERRUM` is the shell variable for the executable path.

For ordinary 2D structures, use the [BIOL 301 Ferrum helper](../../biol301/chemistry/ferrum.py).
It places the verified IsoSMILES with Ferrum's native Rust insertion API, checks the native atom
order, and uses the Rust CLI to validate and render the document. Inspect the final SVG for all
expected bonds, including bonds to carbons shown without labels. The helper locates
`build/bin/ferrum` and the matching `ferrum_chem` Python module under
`$HOME/nsh/RUST/ferrum-chemical-forge`. Set `FERRUM_ROOT` to use a different Ferrum
repository root.
Keep lecture recipes and compound catalogs in the owning lecture's `chemistry/` folder. Shared
rendering and composition use the [BIOL 301 chemistry guide](../../biol301/chemistry/README.md).

Use `ferrum haworth --sugar-code ARLRDM --ring pyranose --anomer alpha` for
alpha-D-glucopyranose. Record the three inputs alongside the verified IsoSMILES.
For linked sugars, pass the complete configured IsoSMILES to `haworth`. The command's
`--cdml` option retains editable projection and stereo records. Compare the exported
SMILES and V2000 structures with the source. Use `fischer` for open chains and
`chair` for pyranose chair views. Inspect each projection before placing it.
[Sugar catalog](../../biol301/LECT04/chemistry/sugars.yaml)
[Glucose projection conventions](SCIENTIFIC_ILLUSTRATION_STANDARD.md#generate-explicit-2d-chemistry)

The earlier Ferrum snapshot documented clipping, overlapping labels, and lost stereochemistry
in the generic `convert`, `coords`, and `render` workflow. Use the handoff reproduction cases
when checking those routes on a current build.
[Ferrum 26.12 snapshot](../active_plans/audits/ferrum_26_12_handoff.md)

Before rendering a reaction, name the net transformation and check the atom balance. For example,
in phosphoglucose isomerase, glucose-6-phosphate and fructose-6-phosphate have the same formula.
In the open-chain forms, the carbonyl changes position from C1 to C2 through an isomerization.
For a static comparison, draw the net structures and reaction arrow, and show proton/water participants only when the chosen reaction convention calls
for them. If teaching oxygen fate, trace each oxygen from a stated reactant to product and mark
that path consistently. Color emphasis alone does not establish atom identity. Verify charges,
protonation, stereochemistry, and labels against a trusted source before using the scheme.

Biology Problems uses `~/nsh/PROBLEMS/biology-problems/data/sugar_codes.yml` through `sugarlib`
when an item needs a code-selected sugar. The codes are question-library input, not a complete
stereoisomer catalog. `carbs/make_all_carbs.sh` runs that repository's scripts to create Blackboard
question sets. Those outputs use the Blackboard format. The separate `.pgml` sources own their
WebWork prompt and answer logic. Ferrum also contains `data/sugar_codes.yaml`, but its current CLI
source does not consume that file for exercise generation. Use Ferrum for supported drawing and document work, and
check each drawn or generated answer by hand for D/L, ring size, anomer, every OH direction,
charges, and agreement with the stated key.

Recovered lecture figures include arranged CDML sources for
[Fischer D-fructose](../../biochem/LECT08/djot/assets/lect08b-carbs_1-monosaccharides/recovered_12.drawn.svg)
and [Haworth glucose](../../biochem/LECT08/djot/assets/lect08b-carbs_1-monosaccharides/recovered_06.drawn.svg).
The recovery history is in the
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

### BIOL 301 sodium-potassium pump

Use the [8D3W scene](../../biol301/LECT09/djot/assets/lect09c-membranes_2/pump-8d3w.json)
to reproduce the cytoplasm-open pump projection. Save [8D3W.cif](https://files.rcsb.org/download/8D3W.cif)
as `_temp/8D3W.cif` before running this offline example. The scene selects assembly 1, model 1.

```bash
test -s _temp/8D3W.cif || { printf 'Place 8D3W.cif in _temp/ first.\n' >&2; exit 1; }
out="$(mktemp -d "$PWD/_temp/8d3w.XXXXXX")"
scene=biol301/LECT09/djot/assets/lect09c-membranes_2/pump-8d3w.json
illustrate="$HOME/nsh/RUST/goodsell-oxillustrate-rs/target/release/illustrate"
"$illustrate" _temp/8D3W.cif --style vector --lighting flat --outlines depth \
  --keep-hidden --scene "$scene" --metadata "$out/8D3W.json" --output "$out/8D3W.svg"
```

The original recipe uses `illustrate 26.12.0`. The vector style retains the editable disks, including
covered disks with `--keep-hidden`. The `goodsell` style produces raster output. The scene
registers the membrane helices to 8D3U so the states share a view and scale. Combine colored
disks by subunit and &alpha;3 lobe, close small gaps, and smooth the edges into editable curves.
Draw the access route, ions, and ATP chemistry as separate schematic layers. Compare with the
[finished Step 1](../../biol301/LECT09/djot/assets/lect09c-membranes_2/sodium-potassium-cutaway-01.drawn.svg)
and the [structure paper](https://doi.org/10.1038/s41467-022-32990-x).
`output/biol301_artwork/pump-sources.zip` includes `simplify.py` and the raw files to regenerate
the five bases offline with OpenCV and NumPy and tune the smoothing parameters.

The six human Goodsell-derived drawings keep the membrane in the same place as the pump changes
shape. Sites I and II bind Na+ in one shape and K+ in another. Site III binds only Na+ in this
cycle. Ions are not explicit in these five human structures. The
09C:18 `pump-binding-sites.drawn.svg` compares modeled ion centers from 3WGU (pig) and 2ZXE
(shark). Use the paired view to ask students to infer the one net positive charge moved out per ATP
and connect the cycle to the electrochemical gradient. The cutaways, ions, and arrows are schematic.

### BIOL 301 kinase and proteasome

The [PKA close-up](../../biol301/LECT25/djot/assets/lect25b-post-translation/pka-substrate.drawn.svg)
uses 3X2W because the active site holds ATP and a substrate peptide. The earlier 1ATP model
contains a peptide inhibitor. Measure the 3D separation for both Ser21 conformations and keep both
results. For conformer B, project the hydroxyl oxygen and ATP's terminal phosphorus at their modeled
centers. Simplify the surrounding contours. The dashed line marks the measured 3.27 Å gap between
those atoms.

In the [6MSK proteasome cutaway](../../biol301/LECT25/djot/assets/lect25b-post-translation/proteasome-open-gate.drawn.svg),
the solid trace follows the modeled substrate. A dashed arrow extends the inferred route into the
core. Explain each cue with its figure. The archive `output/biol301_structure_studies/protein-structures.zip`
contains both recipes in `sources/pka/compose.py` and `sources/proteasome/simplify.py`.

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
This writes 500 unique 640 x 640 frames at 25 fps (40 ms each) for a 20-second turn, preserving
the native coordinates. FFmpeg must include `libwebp_anim`. The recipe encodes a lossy animation
with quality 82 and an infinite loop. It writes frames and
`output/biochem_groel/animation.webp`. Copy the reviewed animation to the lecture asset path in
the [LECT03 notes](../../biochem/LECT03/djot/SLIDE_DEVELOPMENT_NOTES.md). In the current course
copy, the animation is 22,911,008 bytes (21.85 MiB), down from 76,006,976 bytes. The original PNG
frames remain available in the generator output. This optional viewing aid is for slide 27 and is
not embedded in the Djot slide. Review it at presentation size and label what it does and does not
represent.

## Biology teaching diagrams

Use `svg-creative-tools` for original conceptual figures such as enzyme fit, cells, or membranes.
For example, the Lecture 05 lock-key and induced-fit drawings are original vector teaching figures
with a source recipe. The Lecture 04 Servier beaker figures are local adaptations of licensed icons
and keep their visible credit. Components and complete recipes live in
`$HOME/nsh/svg-creative-tools`. From this repository root, regenerate and preview the enzyme-fit
example with:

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

The gel worksheet writes `blank.drawn.svg`, `solution.drawn.svg`, and `identify.drawn.svg`.
The staged six-protein worksheet writes `six_15.drawn.svg` through `six_26.drawn.svg`.
Kinetics choices write `three_plots.drawn.svg`. Preview a selected state with:

```sh
rsvg-convert --width 900 --background-color white \
  --output _temp/active_spring/recipe_checks/six_15.png \
  _temp/active_spring/recipe_checks/six_proteins/six_15.drawn.svg
```

The gel figures map each protein's pI to the horizontal pH scale and molecular mass to the
vertical logarithmic scale. Stage the clues first, then reveal the scale and protein identities.
This lets students predict each spot from pI and mass before seeing the answer. The kinetics
figures present three Lineweaver-Burk choices for students to interpret. The SVG artwork is
generated from Python recipes. The surrounding slide text and the exported ODP remain editable.

For BPQ-derived work, locate the matching source question before reusing its art. In Lecture 04,
C98 asks which spot is GFP, while the B/D/E error-correction activity in
[`biochem/LECT04/gel_activity.md`](../../biochem/LECT04/gel_activity.md) reuses the same fixed
16-by-16 grid with a different prompt. That file includes both student and instructor sections.
Keep each prompt, data table, labels, figure, and key together. The close 28 and 26.5 kDa values
share a mass row, so use the actual grid binning when checking D and E. The separate
[student-safe practice source](../../prototype/bpq_gel_practice.djot) includes the GFP question but
keeps solutions off its pages. Compare its content with the instructor-reveal slides in
[`lect04c-electrophoresis.djot`](../../biochem/LECT04/djot/lect04c-electrophoresis.djot) before
reusing either version. Do not recompute a smoother position from raw masses.

Lecture 04 C38 is a separate example. It fixes seed 9 for the Kaleidoscope ladder item and records
CRC16 `3316_b16b` in the SVG metadata. Keep its ladder reference, unknown band, question values,
answer, and seed together. When a BPQ script produces a different randomized variant, update all
of those parts as one item. Reuse the exact source and variant when they fit the lesson. Redraw only
when the needed projection, labels, or classroom size require a change, then compare the image and
key against the BPQ source again.

For the six-spot activity, students first write individual labels for B, D, and E, then compare
their pI and mass reasoning with a peer and revise. Keep the student sheet answer-free. Put the key
and misconception feedback in the instructor-only notes section of
[`biochem/LECT04/gel_activity.md`](../../biochem/LECT04/gel_activity.md). For either source-derived
figure, inspect the polarity and scale before placement. Here higher pI is to the right, larger
molecular mass is higher, and close masses may share a discrete row.

## Place and review artwork

### Static artwork

Embed an accepted vector with a relative Djot path and useful alt text, for example in
`lect05b-enzymes.djot`:

```djot
![Enzyme binding](assets/lect05b-enzymes/lock_key.drawn.svg)
```

Place raster artwork as a separate image. Keep the editable source (IsoSMILES and generation
command, drawing recipe, scene, or coordinate file) and provenance beside the asset or in the
lecture development notes.
Use the tool's natural output for images. In ODP, keep authored slide text editable above
transparent objects and slide objects movable; labels integral to a figure can remain in its image.

Review the scientific evidence and the final placement at classroom size using the
[illustration rubric](SCIENTIFIC_ILLUSTRATION_STANDARD.md#review-at-slide-size). Rebuild affected
decks with repository scripts and inspect the available ODP and PDF outputs, including a static
view of any animated asset. Run LibreOffice-capable commands with required escalation. For hidden
slides or when fresh PDFs are unavailable, use Pillow and `rsvg-convert` to compose proofs in
`_temp/` from the compiled slide's canvas, palette, picture rectangles, and adjacent text.
Include each distinct placement context and record any unverified export checks. Have independent
reviewers check the scientific evidence and visual quality in those proofs.
[Slide-size proof and review procedure](../active_plans/active/biol301_scientific_illustration_plan.md#verification-and-completion)

### Reaction motion trials

For reaction motion examples, see the standalone
[hemiacetal and enolase prototype](../../prototype/biochem_reaction_motion.djot), its
offline HTML trial at `../../output/biochem_reaction_motion.html` and the animated WebP folder at
`../../output/biochem_animated_webp/`. These are optional classroom trials. A preceding still with
both structures and changed bonds highlighted gives students time to predict and compare the net
change before watching motion. Use animation when motion clarifies bond changes or the approach to
equilibrium.

The optional 11-second standalone [G6P equilibrium animation](../../prototype/assets/biochem_reaction_motion/g6p_equilibrium.animated.webp)
is published for 05C Sample Question 2. It plots G6P formation from 0.20 M G1P, keeping the total
G1P plus G6P at 0.20 M. The slide's equilibrium values, 0.19 M G6P and 0.01 M G1P, give a
19:1 ratio. The curves with and without enzyme use illustrative rates to show different
approaches to the same equilibrium. They are not measured kinetics, and the animation is not
automatically included in classroom slides.

Keep the substrate in place, switch changed bonds together, and leave out the reaction arrow. Keep
all bonds dark and complete. A snap and recoil can mark the net change. For hemiacetal formation,
trace the oxygens once to establish their identities. Show proton motion schematically. A lightning
bolt signals net heat exchange for its stated conditions. It is separate from &Delta;G and individual
bond changes. It shows no electricity or electron transfer and does not establish a reaction
mechanism. Use only a heat direction supported for the reaction and conditions being shown. If a still
communicates the result clearly, use the still.

For hemiacetal formation, the warm outward burst marks net heat release for liquid acetaldehyde
plus methanol below 15 C. For enolase, the teal inward pulse marks net heat uptake for forward
2-phosphoglycerate to PEP plus water at 25 C and pH 7. PEP retains phosphate and has higher
phosphoryl transfer potential. Pyruvate kinase uses PEP in the next step to form ATP from ADP. At
fixed temperature and composition, enolase speeds the approach to equilibrium without changing
&Delta;G or the equilibrium position.

### Reaction heat references

The liquid acetaldehyde plus methanol study, for temperatures below 15 degrees C, reports a
reaction enthalpy of -31.8 kJ/mol ([Applied Energy](https://doi.org/10.1016/j.apenergy.2018.04.035)).
Greinert et al. report a van 't Hoff estimate of +27 +/- 10 kJ/mol standard transformed enthalpy
for the forward reaction in Eq. 2 at 25 C and pH 7
([BBA - Proteins and Proteomics](https://doi.org/10.1016/j.bbapap.2020.140365)). Behrman and
Gopalan discuss PEP's phosphoryl transfer potential and ATP formation from ADP in the subsequent
step ([Biochemistry and Molecular Biology Education](https://doi.org/10.1002/bmb.20215)).

### Generate animation trials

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
