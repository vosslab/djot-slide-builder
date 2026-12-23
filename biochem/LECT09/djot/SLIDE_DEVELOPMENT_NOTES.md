# Lecture 09 source and artwork notes

Use the [image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md) when updating slide artwork.

## `lect09b-nucleic_acids_1-nucleotides.djot`

- 09B includes a neutral `image_011` and DNA and RNA highlight variants paired with 09B2. CDML
  renders may need cropping and label finishing, and some shipped figures include separately
  finished labels or geometry. Keep the original images.
- Slides 29-30: `image_017.png` -> `nucleoside-vs-nucleotide.drawn.svg` (both placements). Slides 45-50:
  `image_033.png`-`image_038.png` -> matching `image_033.drawn.svg`-`image_038.drawn.svg`.
- The
  six recognition answers stay Thymine, Uracil, Cytosine, Adenine, Hypoxanthine (the base moiety in
  inosine), Guanine. Hypoxanthine is an explicit answer, and guanine is last. The quiz images show
  only each structure and its `R` attachment label; generic alt text remains. The
  inosine sugar is omitted in this base-recognition exercise.
- Recognition structures use Ferrum
  CDML/SVG sidecars. A temporary leading carbon in each SMILES marks the glycosidic attachment and
  is replaced by an `R` query. Since Ferrum SVG rendering omits query vertices and
  incident bonds, CDML polyline/text records restore the connected N-R stroke and label.
  Atom/bond totals including the query and attachment are thymine 9/10, uracil 8/9, cytosine 8/9,
  adenine 10/12, hypoxanthine 10/12, guanine 11/13.

## `lect09b2-nucleic_acids_1-mini-review.djot`

- Pair the accepted `image_011` DNA and RNA highlight variants from 09B with 09B2 where the matching source figure occurs. Preserve the original image files.
- Slide 5: `image_004.png` -> `nucleoside-vs-nucleotide.drawn.svg`. Slides 7-12:
  `image_005.png`-`image_010.png` -> matching `image_005.drawn.svg`-`image_010.drawn.svg`; order
  and answer wording match 09B, including qualified hypoxanthine fifth and guanine last.

## `lect09d-nucleic_acids_3-polymers.djot`

- Slide 7: `image_005.jpg` -> `sugar-phosphate-backbone.drawn.svg`. Slides 10 and 54 both intentionally reuse
  source `image_008.jpg` and the same `sugar-phosphate-backbone.drawn.svg`. Slide 54's source block is image-only
  and retains generic alt text "Slide image 49." The schematic shows an abstract repeat with five
  bases, sugars, and phosphate symbols, three `Base_i` labels, continuation marks, and a
  5&#x2032;->3&#x2032; arrow.

## `lect09e-nucleic_acids_4-rna_structure.djot`

- Slide 11: `image_006.png` -> `rna-secondary-motifs.drawn.svg`. Motif order and source 5&#x2032;/3&#x2032; orientation are
  preserved; rung counts are 6/5/6/4/6 (two rungs per multibranch stem). Loop contours do not imply
  unspecified nucleotide counts.

## Reproduction

The broader image decisions are recorded in `../../../output/biochem_carb_projections.tsv`.

Run recipe builds from the slide-builder root; they write under `_temp/`:

```sh
mkdir -p _temp
out="$PWD/_temp/nucleic_schemes"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.nucleic_schemes.build --output-dir "$out")
```

An individual figure's adjacent CDML sidecar can produce a raw Ferrum render under `_temp/`.
Shipped SVGs may include separately finished labels, geometry, or crop settings:

```sh
mkdir -p _temp
ferrum render biochem/LECT09/djot/assets/lect09b-nucleic_acids_1-nucleotides/image_033.cdml --output _temp/image_033.raw.svg
```

The shipped `image_033.drawn.svg` crop is `viewBox="211.74803 240.53993 194.31496 130.04456" width="900" height="602.322"`; preserve those values and its default
SVG namespace when reproducing the placement. Other figure crops are in their shipped SVG roots. 09B
and 09B2 contain matching recognition assets in the same order. Stable import records:
`assets/lect09b-nucleic_acids_1-nucleotides/import_report.json`, `assets/lect09b2-nucleic_acids_1-mini-review/import_report.json`, `assets/lect09d-nucleic_acids_3-polymers/import_report.json`, and `assets/lect09e-nucleic_acids_4-rna_structure/import_report.json`.
