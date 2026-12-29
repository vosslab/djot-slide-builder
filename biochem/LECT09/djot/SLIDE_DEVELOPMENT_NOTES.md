# Lecture 09 source and artwork notes

Use the [image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md) when updating slide artwork.

## `lect09b-nucleic_acids_1-nucleotides.djot`

- The three `image_011` placements use the same pair of free pentoses. The neutral figure asks
  students to locate the missing oxygen. The DNA and RNA figures outline the corresponding
  sugar. All three retain the magenta 2&#x2032; substituents from the source comparison.
- On slides 25 and 26, the left nucleotide figures share a 559-pixel width on the
  1280-pixel canvas. Read the keys from left to right: dAMP, dGMP, dTMP, dCMP for
  DNA and AMP, GMP, UMP, CMP for RNA. All eight are 5&#8242;-monophosphates. The
  separate example at upper right on slide 25 is deoxyguanosine 3&#8242;-monophosphate.
- Slides 29-30: `image_017.png` -> `nucleoside-vs-nucleotide.drawn.svg` (both placements). Slides 45-50:
  `image_033.png`-`image_038.png` -> matching `image_033.drawn.svg`-`image_038.drawn.svg`.
- In each recognition figure, `R` marks the sugar attachment at pyrimidine N1 or purine N9.
  The fifth answer is hypoxanthine, the base in inosine. The figures use answer-neutral descriptions.
  Each CDML graph has one bonded `R` query, represented by `*` in the verified SMILES below.
  Vertex counts include the query. The final SVGs use Ferrum's atom glyphs and bond geometry.

| 09B / 09B2 image | Quiz answer | Structure with attachment | Vertices / bonds |
| --- | --- | --- | --- |
| 033 / 005 | Thymine | `*n1cc(C)c(=O)[nH]c1=O` | 10 / 10 |
| 034 / 006 | Uracil | `*n1ccc(=O)[nH]c1=O` | 9 / 9 |
| 035 / 007 | Cytosine | `*n1ccc(N)nc1=O` | 9 / 9 |
| 036 / 008 | Adenine | `*n1cnc2c(N)ncnc21` | 11 / 12 |
| 037 / 009 | Hypoxanthine | `*n1cnc2c(=O)[nH]cnc21` | 11 / 12 |
| 038 / 010 | Guanine | `*n1cnc2c(=O)[nH]c(N)nc21` | 12 / 13 |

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

The `nucleic_schemes` recipe owns both nucleoside comparisons, the sugar-phosphate backbone, and
the RNA motifs. Run it from the slide-builder root. Output subdirectories match the lecture asset
directories.

```sh
mkdir -p _temp
out="$PWD/_temp/nucleic_schemes"
(cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.nucleic_schemes.build --output-dir "$out")
```

The adjacent `image_011.cdml` stores both complete pentose graphs, their stereochemistry, and
their Haworth geometry. Ferrum 26.12.0 exports their isomeric SMILES to the structures recorded
in `biol301/LECT04/chemistry/sugars.yaml`. Both are beta-D furanoses.

| Sugar | Source | Sugar code | Isomeric SMILES |
| --- | --- | --- | --- |
| Ribose | ChEBI 47002 | `ARRDM` | `OC[C@H]1O[C@@H](O)[C@H](O)[C@@H]1O` |
| 2-Deoxyribose | PubChem 439576 | `AdRDM` | `OC[C@H]1O[C@@H](O)C[C@@H]1O` |

From the repository root, use Ferrum 26.12.0 to render the complete pair into scratch.

```sh
pentoses=biochem/LECT09/djot/assets/lect09b-nucleic_acids_1-nucleotides
mkdir -p _temp
forge="$HOME/nsh/RUST/ferrum-chemical-forge/build/bin/ferrum"
"$forge" validate "$pentoses/image_011.cdml"
"$forge" render "$pentoses/image_011.cdml" --to svg -o - > _temp/image_011.raw.svg
```

For each `image_011*.drawn.svg`, replace the children of `pentose-molecules` with both top-level
molecule groups from the raw SVG. The group translates the native origin by `(-69, -14)` into
the shared `viewBox="-69 -14 1268 628"`. The three files keep the carbon numbers, captions,
credits, and highlight outlines in that frame at `1268pt` by `628pt`.

The paired 09B and 09B2 recognition CDML files store the same editable graph. Ferrum 26.12.0
validates the bonded query but refuses to draw its bond because the endpoint is not a renderable
atom or compact group. For these six files, change the single query tag to an atom tag only in
the stream sent to the renderer. Ferrum uses the `R` spelling to draw the substituent at the
stored coordinates and gives the attachment bond the same clearance as other bonds.

```sh
mkdir -p _temp
forge="$HOME/nsh/RUST/ferrum-chemical-forge/build/bin/ferrum"
src=biochem/LECT09/djot/assets/lect09b-nucleic_acids_1-nucleotides/image_033.cdml
"$forge" validate "$src"
sed -e 's/<query /<atom /' -e 's|</query>|</atom>|' "$src" \
  | "$forge" render - --to svg -o - > _temp/image_033.raw.svg
```

Copy the raw SVG's single outer `g` into both finished SVGs in place of their molecule group.
Keep each finished root, crop, title and description. Compare the two at their placed size and
check that all bonds stop clear of the atom glyphs. Thymine should show its 5-methyl group,
and guanine's amino group should read from the bond outward through nitrogen.

Stable import records are
`assets/lect09b-nucleic_acids_1-nucleotides/import_report.json`, `assets/lect09b2-nucleic_acids_1-mini-review/import_report.json`, `assets/lect09d-nucleic_acids_3-polymers/import_report.json`, and `assets/lect09e-nucleic_acids_4-rna_structure/import_report.json`.
