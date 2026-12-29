# LECT06 slide development notes

For SVG recipe commands and source paths, see the [biochemistry image tools guide](../../../docs/slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md) and the [image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md).

Ordinals count every `=== layout:` block, including hidden slides. Import records are listed
per deck. The imported announcement deck is intentionally omitted.

## `lect06b-mm_kinetics.djot`

Import record: `assets/lect06b-mm_kinetics/import_report.json`. Slides 1-54: kinetic constants, substrate preference, turnover, specificity and
Lineweaver-Burk analysis. Keep the acetaldehyde-dehydrogenase examples (20-21), substrate-preference
data (34), car analogy (35), and the practice/summary sequence (48-54); none is interchangeable with
the catalytic-cycle artwork used in neighboring decks. The rate and alcohol-dehydrogenase schemes
are replaced with same-stem drawn SVGs at slides 4 (`image_001`), 14 (`image_001`), 18
(`image_006`), 20 (`image_009` and `image_010`), and 24 (`image_001`). The source rasters remain
available as import evidence. See `../../../output/biochem_reactions.tsv`.
The initial-rate figure uses E + S &#x21CC; ES &#x2192; E + P with rates k&#x2081;, k&#x208B;&#x2081;,
and k&#x2082;. The same reduced scheme serves the equation and advanced kinetics derivations.

The enzyme-concentration question presents three candidate plots in
`assets/kinetics_choices/three_plots.drawn.svg`; the reveal identifies the plot with a shared
`-1/K_M` x-intercept. The later Lineweaver-Burk example gives substrate and initial-velocity data,
their reciprocals, and the corresponding rate and reciprocal plots. The plotted data assets are at
`assets/lect06b-mm_kinetics/enzyme_concentration_rate.png` and
`assets/lect06b-mm_kinetics/enzyme_concentration_reciprocal.png`; these support the progression
from rate versus substrate concentration to reciprocal-data fitting.

## `lect06c-mm_equation.djot`

`assets/lect06c-mm_equation/import_report.json`. Slide 26, "E+S -> ES -> EP -> E+P": replace source `image_017.png` with
`assets/lect06c-mm_equation/enzyme_catalytic_cycle.drawn.svg`, retaining all four labeled states, arrows and pocket changes.
The schematic shows one joined substrate in E+S and ES and two product pieces in EP and E+P.
Slide 28 repeats that same replacement and reveals the native red `x EP` cue in the same click; it explicitly marks EP omitted from the rate model while the complete cycle
remains visible. Keep the repeated cycle because the second placement teaches a different point.
Source mapping: both placements were `image_017.png` (census IDs 626 and 627); the original raster
remains in the asset folder. Slides 5 and 6 use `image_001.drawn.svg` for A -> P and its first-order
rate equation; slide 7 uses `image_004.drawn.svg` and `image_005.drawn.svg` for the second-order
rate schemes. Slide 9 replaces `image_008.png` and `image_009.png` with their same-stem drawn SVGs;
its red click crosses out the oversimplified E + S -> E + P proposal. The rate-constant equation
`image_019.png` also remains in the asset folder, while slides 31 and 33 display
`image_019.drawn.svg` in its place. Slide 33's red click crosses out the reverse product step
`k~-2~`.
The kinetic equations are authored as Djot math in the slide source; the
reaction schemes are maintained as `image_018.drawn.svg`-`image_020.drawn.svg`
in the deck's assets. The red `x EP` is a native Djot `=> appear` cue on the
second cycle placement, paired with the speaker's omission explanation.

Run the recipe from the slide-builder root. It writes the four-stage catalytic cycle and two
catalytic-strategy figures under `_temp/`.

```sh
out="$PWD/_temp/catalytic_cycle"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.catalytic_cycle.build --output-dir "$out")
```

The cycle output is `$out/lect06c-mm_equation/enzyme_catalytic_cycle.drawn.svg`. Its ES and EP
pocket floors follow the bound pieces. The other two outputs are under
`$out/lect06c-catalytic_strategies/`.

## `lect06c-catalytic_strategies.djot`

`assets/lect06c-catalytic_strategies/import_report.json`. Slide 7, "Induced Fit: Strain or Distortion": replace `image_003.png` with
`assets/lect06c-catalytic_strategies/induced_fit_strain.drawn.svg`; keep three enzyme views, straight substrate, bent transition-state substrate,
separated products, plus sign and labels. Slide 8, "Proximity and Orientation Effects": replace
`image_004.png` with `assets/lect06c-catalytic_strategies/proximity_orientation.drawn.svg`; keep separated A/B reactants, enzyme, direction,
product, concentration analogy, and the tab/notch that specifies aligned orientation. The editable
captions and image descriptions identify both catalytic-strategy figures as schematics. Preserve the
nucleophilic attack and electron-pair movement examples (18-20) and the four strategy sequence (16,
26, 30, 34): they teach distinct chemical mechanisms.

The `catalytic_cycle` recipe above also writes both figures to `$out/lect06c-catalytic_strategies/`. Copy those two
SVGs into `assets/lect06c-catalytic_strategies/`. The bent transition state follows the
reshaped cleft. The proximity figure aligns both tiles in the cleft with their tab and notch
in contact.

## `lect06d-modulation_of_enzyme_activity.djot`

`assets/lect06d-modulation_of_enzyme_activity/import_report.json`. Slide 9, "Molecular Aspects of pH Dependence," keeps the source diagram and
explanatory detail. Slide 14 retains the original egg/milk comparison (`image_009.png`): fried
egg represents permanent denaturation, warmed milk reversible denaturation. Keep that contrast and
the pH-versus-temperature comparisons (5-13, 20); they distinguish causes and reversibility. No art
replacement.

## `lect06e-inhbitors.djot`

`assets/lect06e-inhbitors/import_report.json`. Djot ordinals 5-8 replace `image_002.jpg` -> `substrate.drawn.svg`,
`image_003.jpg` -> `competitive.drawn.svg`, `image_004.jpg` -> `uncompetitive.drawn.svg`, and
`image_005.jpg` -> `noncompetitive.drawn.svg`, all in `assets/lect06e-inhbitors/inhibitor_art/`. Bound-state repeats map
ordinal 9 `image_007.jpg` -> `competitive.drawn.svg`; ordinal 11 `image_010.jpg` ->
`uncompetitive.drawn.svg`; ordinal 13 `image_012.jpg` -> `noncompetitive.drawn.svg`; and ordinals 22-24
repeat those same three mappings in order. The teal substrate and magenta competitive inhibitor
share the same active-site contact. The blue uncompetitive inhibitor contacts the substrate and the
ES-specific shoulder. The orange noncompetitive inhibitor fits its side pocket. The shallow gap
at the altered floor leaves the bound substrate seated against both flanks. Keep the reversible inhibition
comparison, Lineweaver-Burk plot (16), clinical methanol
example (20), and practice sequence (26): their order moves from model to kinetics and application.

On slide 20, alcohol dehydrogenase oxidizes methanol to formaldehyde, which is then
metabolized to formate. Ethanol competes with methanol for the enzyme. The Ferrum
drawing shows both carbon-hydrogen bonds and the carbon-oxygen double bond.
[image_019.drawn.svg](assets/lect06e-inhbitors/image_019.drawn.svg),
[formaldehyde.cdml](../chemistry/formaldehyde.cdml),
[Formate metabolism in health and disease](https://pmc.ncbi.nlm.nih.gov/articles/PMC7056922/)

From the slide-builder root, render the native molecule with Ferrum 26.12.0.

```sh
mkdir -p _temp && ~/nsh/RUST/ferrum-chemical-forge/build/bin/ferrum render biochem/LECT06/chemistry/formaldehyde.cdml -o _temp/formaldehyde-native.svg
```

Regenerate the inhibitor figures from the slide-builder root. This recipe writes four flat SVG files into the output
directory:

```sh
out="$PWD/_temp/inhibitor_art"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.inhibitor_art.build --output-dir "$out")
```

Copy the required outputs from `$out/` into `biochem/LECT06/djot/assets/lect06e-inhbitors/inhibitor_art/`. Keep transparent
figure-only canvases, labels and leaders, and the four ligand placements described above.

## `lect06f-chymotrypsin-mini.djot`

`assets/lect06f-chymotrypsin-mini/import_report.json`. Slide 23, "Serine Proteases," replaces original `image_011.png` with
`assets/lect06f-chymotrypsin/serine_proteases.webp`. Keep the vertical trypsin/chymotrypsin/elastase order and highlighted
His57/Asp102/Ser195 triads. The mini deck retains the compact model-enzyme, substrate-specificity
and active-site strategy sequence (3-21), ending with this comparative structure view.

The supplied aligned CIF and scene JSON are sufficient to render the figure. The original coordinates came from [RCSB 2PTN](https://www.rcsb.org/structure/2PTN), [RCSB 4CHA](https://www.rcsb.org/structure/4CHA),
[RCSB 1QNJ](https://www.rcsb.org/structure/1QNJ); download mmCIF from [RCSB coordinate files](https://files.rcsb.org/download/). Assemble author chains 2PTN A, 4CHA
A+B+C (one mature enzyme), and 1QNJ A; select His57/Asp102/Ser195 and align triad C-alpha
coordinates to 4CHA. Use the resulting CIF and scene JSON with `/Users/vosslab/nsh/RUST/goodsell-oxillustrate-rs/target/release/illustrate biochem/LECT06/djot/assets/lect06f-chymotrypsin/serine_proteases_aligned.cif --scene biochem/LECT06/djot/assets/lect06f-chymotrypsin/serine_proteases.scene.json --output biochem/LECT06/djot/assets/lect06f-chymotrypsin/serine_proteases.webp`. Source mappings,
residue label IDs, fit, camera, palette and scene values are recorded in the delivered CIF/scene and
linked RCSB records; original low-resolution PNG is retained.

## `lect06f-chymotrypsin.djot`

`assets/lect06f-chymotrypsin/import_report.json`. Slide 56, "Serine Proteases," replaces original `image_029.png` with the
same `assets/lect06f-chymotrypsin/serine_proteases.webp`. Keep the ordered three-enzyme comparison and marked catalytic triad atoms;
the full deck's preceding mapping, assay, acylation/deacylation sequence and mechanism walk-through
(20-54) provide the explanation that the mini version omits. Reuse one image so both versions teach
from the same structural rendering.

Use the same source links, chain mapping and renderer command under `lect06f-chymotrypsin-mini.djot`; its
delivered `serine_proteases_aligned.cif` and `serine_proteases.scene.json` are the reproducible inputs. Source image
`image_029.png` remains in the asset directory.

### Current Servier artwork

- Source slide 27, "Chymotrypsin Activity Assay," adds `assay-readout-servier.svg` beside the
  original ester-hydrolysis figure, `image_012.png`. The reaction figure remains in the bottom
  panel; the new cuvette and spectrophotometer are a separate assay readout visual.
- The icons are local
  `../../../OTHER_REPOS/bioicons/static/icons/cc-by-3.0/Lab_apparatus/Servier/cuvette-filled.svg`
  and
  `../../../OTHER_REPOS/bioicons/static/icons/cc-by-3.0/Lab_apparatus/Servier/spectrophotometer.svg`
  from Servier Medical Art via Bioicons. The cuvette is colored to depict yellow p-nitrophenolate.
- The slide's editable `@citation` block credits both adapted instruments to Servier Medical Art
  via Bioicons under CC BY 3.0. The source-slide match and icon filenames are also in the SVG
  metadata.
- For normalized visual comparison, render both local icons and the live composite at 900 px on
  white with `rsvg-convert --width 900 --background-color white`.

## `lect06xxx-advanced_kinetics.djot`
Slides 50-51 use the same symbolic E/X/E protonation redraw; original `image_057.jpg` is preserved and rates are unchanged.


`assets/lect06xxx-advanced_kinetics/import_report.json`. Slides 1-108 keep the extended kinetics sequence: unimolecular
reaction/equilibrium (8-24), Michaelis-Menten and inhibition (26-74), then ligand
binding/cooperativity (76-107). Keep the derivation examples and sequential/concerted model
comparison; this is the broad reference deck, not a duplicate to trim. Its original
`image_017`-`image_019` raster files are retained as source evidence; the live equations on
slides 20-21 are Djot math, including the corrected equilibrium offset below. These equations
are distinct from the catalytic-cycle artwork used in 06C.

Slides 20-21 typeset the N(t) equations in Djot math. The equilibrium offset is
`[P]/(1 + K_fold)`: here `K_fold = [D]/[N]` and `[P] = [N] + [D]`, so
`[N] = [P]/(1 + K_fold)`. `f_fold` in the earlier equation is the fraction
unfolded, `[D]/([N]+[D])`. The slide images are retained as source evidence;
the corrected equation is live text, not a redraw dependency.
