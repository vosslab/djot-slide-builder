# Lecture 03 slide development notes

Use the [image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md) when updating slide artwork.

Slide references below are Djot ordinals: every `=== layout:` block counts, including hidden
slides. In `lect03b-ch3-amino_acid_ions.djot`, Djot ordinals 38-41 are visible slides 35-38. Each deck's import
report records source-slide mapping, original image slots, and review findings.

## `lect03b-ch3-amino_acid_ions.djot`

- Slides 4-7 and 27-30 replace imported `image_001.png`-`image_004.png` with
  `image_001.drawn.svg`-`image_004.drawn.svg`. These are four L-alanine protonation states; the
  Ferrum CDML sources are beside the SVGs. The structures preserve the source stereochemistry,
  explicit charges, and carboxylate resonance marks.
- Slide 25 and slide 32 both use
  `image_015.drawn.svg`; slides 38-41 use `image_016.drawn.svg`-`image_019.drawn.svg`. The corresponding
  imported rasters were `image_015.png`-`image_019.png`. These five drawings show histidine
  at neutral, pH 1, 4, 7, and 10. Their same-stem `.cdml` files are available for regeneration.
  The drawings preserve a shared ring orientation, explicit ring N-H atoms, and dotted
  imidazolium/carboxylate resonance arcs. No stereobonds are implied by the source.
- To revise
  these structures, open the shipped `.cdml` source in Ferrum and export SVG. Preserve
  the current matching `.drawn.svg` canvas dimensions and `viewBox` when
  replacing an export. For histidine, retain the hand-authored dotted resonance arc elements as well
  as the Ferrum export; they are not represented in the CDML. Do not rely on temporary scripts or
  generated files outside the repository.
- Import record: `assets/lect03b-ch3-amino_acid_ions/import_report.json`.

## `lect03c-protein_1-2.djot`

- Slide 72 replaces imported `image_059.png` with `fold_it_beta_alpha_beta.drawn.svg` and `image_060.png`
  with `greek_key_sheet.drawn.svg`. The first remains an unlabeled construction prompt. The second shows
  strand order 3&uarr;, 2&darr;, 1&uarr;, 4&darr; and the N-to-C path.
- Regenerate them from the maintained `protein_motifs` recipe. From the slide-builder root,
  use scratch output for all three figures. The first two belong to 03C and the last belongs to 03D.

  ```bash
  out="$PWD/_temp/protein_motifs"
  (cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.protein_motifs.build --output-dir "$out")
  cp "$out/fold_it_beta_alpha_beta.drawn.svg" biochem/LECT03/djot/assets/lect03c-protein_1-2/
  cp "$out/greek_key_sheet.drawn.svg" biochem/LECT03/djot/assets/lect03c-protein_1-2/
  cp "$out/supersecondary_motifs.drawn.svg" biochem/LECT03/djot/assets/lect03d-protein_3/
  ```

  Both have transparent backgrounds; captions stay in the slide text.
- Import record: `assets/lect03c-protein_1-2/import_report.json`.

## `lect03d-protein_3.djot`

- Slides 19-20 replace both references to imported `image_011.png` with `supersecondary_motifs.drawn.svg`. It
  compares parallel &beta;-&alpha;-&beta;, antiparallel &beta;-&beta;-&beta;, and antiparallel &alpha;-&alpha; motifs, with strand direction
  and continuous joins.
- Slide 25 replaces imported `image_014.jpg` with `calmodulin_1cll.webp`.
  This is an identified 1CLL example, not a claim that 1CLL was the source of the unlabeled
  original. RCSB identifies 1CLL as calcium-loaded human calmodulin; this render shows its two lobes
  and four calcium ions, some partly occluded. Sources: [RCSB 1CLL](https://www.rcsb.org/structure/1CLL) and [domain assignment reference](https://pmc.ncbi.nlm.nih.gov/articles/PMC5503752/).
- Render the replacement from the repository root with the checked-in scene:

  ```bash
  ~/nsh/RUST/goodsell-oxillustrate-rs/target/release/illustrate \
    --pdb 1cll --assembly 1 \
    --scene biochem/LECT03/djot/assets/lect03d-protein_3/calmodulin_1cll.json \
    --output biochem/LECT03/djot/assets/lect03d-protein_3/calmodulin_1cll.webp
  ```
- Import record: `assets/lect03d-protein_3/import_report.json`.

## `lect03e-protein_4-fold.djot`

- Slide 3 replaces imported `image_001.jpg` with `image_001.webp`, a transparent Goodsell
  render of hemoglobin PDB 2HHB biological assembly 1. Chain-specific blue &alpha; and gold &beta; shades
  distinguish the four subunits; hemes are burgundy. Reproduce from the repository root:

  ```bash
  ~/nsh/RUST/goodsell-oxillustrate-rs/target/release/illustrate \
    --pdb 2hhb --scene biochem/LECT03/djot/assets/lect03e-protein_4-fold/hemoglobin_2hhb.json \
    --assembly 1 --output biochem/LECT03/djot/assets/lect03e-protein_4-fold/image_001.webp
  ```

- Slide 4 replaces imported `image_002.png` with `image_002.webp`. This is a selected 6CT0
  human PDC E2 inner-core example, assembly 1 (homo 60-mer), viewed along a twofold axis; it is not
  asserted to match the original raster. Download the assembly and render it from the repository
  root:

  ```bash
  mkdir -p _temp
  curl -fsSL https://files.rcsb.org/download/6CT0-assembly1.cif -o _temp/6ct0-assembly1.cif
  ~/nsh/RUST/goodsell-oxillustrate-rs/target/release/illustrate \
    _temp/6ct0-assembly1.cif \
    --scene biochem/LECT03/djot/assets/lect03e-protein_4-fold/image_002.json \
    --output _temp/e2_core_raw.webp --metadata _temp/e2_core_render_metadata.json
  ```

  The renderer trims transparent margins. Restore its crop onto the scene canvas with:

  ```bash
  source source_me.sh && python3 - <<'PY'
  import json
  from pathlib import Path
  from PIL import Image

  m = json.loads(Path("_temp/e2_core_render_metadata.json").read_text())
  canvas = Image.new("RGBA", tuple(m["canvas"]))
  canvas.alpha_composite(
      Image.open("_temp/e2_core_raw.webp").convert("RGBA"),
      tuple(m["crop_origin"]),
  )
  canvas.save("_temp/e2_core.webp", "WEBP", lossless=True)
  PY
  cp _temp/e2_core.webp biochem/LECT03/djot/assets/lect03e-protein_4-fold/image_002.webp
  ```

  The crop output is `_temp/e2_core.webp`; copy it to
  `biochem/LECT03/djot/assets/lect03e-protein_4-fold/image_002.webp`. The delivered canvas is
  1800 x 1220 px to preserve the original scene framing without scaling or changing the
  transparent padding. The downloaded CIF and intermediate files belong in `_temp/`.
- The [GroEL rotation aid](assets/lect03e-protein_4-fold/groel_rotation.animated.webp) is an optional viewing aid for slide 27; the Djot slide does not embed it. Its 500 unique 640 x 640 frames (40 ms each) show deposited 1OEL assembly 1 as two heptameric rings during a slow 20-second rigid viewpoint turn, preserving native coordinates. It shows no conformational change, GroES, ATP, or folding cycle. The course copy is 22,911,008 bytes (21.85 MiB), down from 76,006,976 bytes with lossy WebP encoding; the original PNG frames remain in the generator output. Reproduce it from `~/nsh/protein-structure-animator`:

  ```bash
  bash examples/download_inputs.sh
  source source_me.sh && python3 -B -m examples.groel_rotation.biochem \
    --illustrate ../RUST/goodsell-oxillustrate-rs/target/release/illustrate
  ```

  The command writes PNG frames and `output/biochem_groel/animation.webp`; copy that file to the asset path above.
- Import record: `assets/lect03e-protein_4-fold/import_report.json`.
