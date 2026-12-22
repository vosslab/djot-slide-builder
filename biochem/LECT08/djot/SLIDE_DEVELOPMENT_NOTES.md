# Lecture 08 slide development notes

These notes preserve artwork provenance and authoring decisions for the four imported carbohydrate
decks. Slide numbers are Djot ordinals, counting hidden slides where present; the import reports
record each deck's original slide inventory.

## `lect08b-carbs_1-monosaccharides.djot`

- Import inventory: [import report](assets/lect08b-carbs_1-monosaccharides/import_report.json) records 106 slides and 56 unique media assets.
- Slides
  12–14, “Which structure is glucose?”, “Which structure is NOT glucose?”, and “They are ALL
  Glucose!!!”: the six answer choices remain in their authored positions: A=`image_004`,
  B=`image_003`, C=`image_005`, D=`image_008`, E=`image_007`,
  F=`image_006`. Retain this ordering because the question sequence relies on students
  comparing the same six structures across prompt, negative prompt, and answer reveal.
  `image_007.png` and `image_008.png` were replaced by the same-stem `image_007.drawn.svg` and
  `image_008.drawn.svg`; the other four source choices remain intact.
- `image_007.drawn.svg` is an
  open-chain D-glucose drawing. Its explicit aldehydic H and terminal alcohol H keep the
  carbonyl and primary alcohol unambiguous; four wedge/hash bonds preserve the assigned
  stereochemistry. `image_008.drawn.svg` is cyclic D-glucose with four assigned stereocenters and a
  wavy anomeric C1–OH bond, keeping the anomer unspecified in the question. The original raster
  files are retained as import evidence.
- Chemistry source: the artwork investigation checked the
  open-chain structure against [PubChem CID 107526](https://pubchem.ncbi.nlm.nih.gov/compound/aldehydo-D-glucose), formula `C6H12O6`, and centers C2 R,
  C3 S, C4 R, C5 R. Its input SMILES is `O=C[C@H](O)[C@@H](O)[C@H](O)[C@H](O)CO`. The cyclic input is
  [PubChem CID 5793](https://pubchem.ncbi.nlm.nih.gov/compound/5793), `C([C@@H]1[C@H]([C@@H]([C@H](C(O1)O)O)O)O)O`; formula `C6H12O6`, four assigned
  tetrahedral centers, one unassigned anomeric center. Ferrum accepts the wavy bond but not durable
  `stereoSemantics` / `stereoDepictions` records, so those records are omitted for
  `image_008.cdml`; the four fixed wedge/hash bonds and one wavy C1–OH remain.
- Regenerate from
  the maintained CDML with Ferrum available on `PATH`:

  ```sh
  mkdir -p _temp
  ferrum render biochem/LECT08/djot/assets/lect08b-carbs_1-monosaccharides/image_007.cdml --output _temp/image_007.raw.svg
  ferrum render biochem/LECT08/djot/assets/lect08b-carbs_1-monosaccharides/image_008.cdml --output _temp/image_008.raw.svg
  ```

  These commands create raw renders only. To reproduce a shipped placement, copy its
  `viewBox`, `width`, `height`, and default SVG namespace from the
  shipped SVG root onto the raw render; leave the shipped source untouched.

## `lect08c-carbs_2-monomer_exercises.djot`

- Import inventory: [import report](assets/lect08c-carbs_2-monomer_exercises/import_report.json).
- Slide 35, “Where Pyranose and Furanose Get Their Names”:
  the Pyran and Furan templates replace the original `image_035.jpg` and `image_036.jpg`
  with same-stem `image_035.drawn.svg` and `image_036.drawn.svg` in the left and right slots. These are
  the unsaturated parent rings that lend their names to the sugar forms. Pyran has six ring atoms,
  oxygen at the top, and double bonds at C2=C3 and C5=C6, leaving C4 opposite oxygen saturated;
  Furan has five ring atoms and two double bonds. The Pyran/Furan labels are included in the SVGs;
  the finalized SVG viewBoxes restore a tight crop without clipping and preserve each original
  aspect ratio.
- CDML sources `image_035.cdml` and `image_036.cdml` are available for regenerating the artwork.
  To reproduce 08C, restore the shipped SVG root attributes,
  remove the raw SVG top-level group containing `data-ferrum-document-operation="text"`, then copy the shipped
  `title`, `desc`, and `text` nodes. This preserves the
  labels without stacking duplicate text on Ferrum outlines.
- Regenerate from the maintained CDML using
  the external Ferrum toolkit:

  ```sh
  mkdir -p _temp
  ferrum render biochem/LECT08/djot/assets/lect08c-carbs_2-monomer_exercises/image_035.cdml --output _temp/image_035.raw.svg
  ferrum render biochem/LECT08/djot/assets/lect08c-carbs_2-monomer_exercises/image_036.cdml --output _temp/image_036.raw.svg
  ```

  Preserve the shipped SVG's `viewBox`, `width`, `height`, and
  default namespace when comparing or rebuilding a placement; raw output stays under
  `_temp/`.

## `lect08d-carbs_3-oligosaccharides.djot`

- Import inventory: [import report](assets/lect08d-carbs_3-oligosaccharides/import_report.json).
- Retain the imported sequence of disaccharide structures,
  reducing-sugar chemistry, glycan notation, glycoprotein examples, and ABO review. The examples
  give students a progression from glycosidic-bond naming to biological recognition, so later review
  questions can refer back to the same source figures and sequence. Preserve the source image
  placements and labels when updating this deck; there is no documented replacement artwork for this
  deck in the current artwork audit.

## `lect08e-carbs_4-polysaccharides.djot`

- Import inventory: [import report](assets/lect08e-carbs_4-polysaccharides/import_report.json).
- Slide 3: `image_001.png` → `homopolysaccharide-forms.drawn.svg`;
  `image_002.png` → `heteropolysaccharide-forms.drawn.svg`. Retain the category text below. The figures preserve
  eight-residue linear chains, eight-residue trunks plus three-residue branches, the source branch
  attachment at trunk residue 7, and dashed continuations. Alternating A/B residue cues make the
  heteropolymer distinction legible without color alone.
- Slides 4 and 7: `image_003.jpg` → the
  same `polysaccharide-types.drawn.svg` composite in both slots, for the initial comparison and its later reuse.
  Slide 16: `image_011.png` → `glycogen-ends-and-branches.drawn.svg`, distinguishing the 13 non-reducing ends, 12
  internal residues, one reducing end, and α(1→6) branches every 8–12 residues.
- The artwork audit
  compared `homopolysaccharide-forms.drawn.svg`, `heteropolysaccharide-forms.drawn.svg`, `polysaccharide-types.drawn.svg`, and `glycogen-ends-and-branches.drawn.svg`
  with the source assets. Regenerate recipe outputs into the slide repository's `_temp/`
  directory:

  ```sh
  mkdir -p _temp
  out="$PWD/_temp/polysaccharides"
  (cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.polysaccharides.build --output-dir "$out")
  ```

