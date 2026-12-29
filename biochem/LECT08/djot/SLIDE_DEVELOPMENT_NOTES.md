# Lecture 08 slide development notes

Use the [image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md) when updating slide artwork.

These notes preserve artwork provenance and authoring decisions for the four imported carbohydrate
decks. Slide numbers are Djot ordinals, counting hidden slides where present; the import reports
record each deck's original slide inventory.

Use Ferrum 26.12.0 on `PATH` for the regeneration commands.
[Ferrum setup](../../../docs/slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md#ferrum-chemistry-and-sugars)

## `lect08b-carbs_1-monosaccharides.djot`

- Import inventory: `assets/lect08b-carbs_1-monosaccharides/import_report.json` records 106 slides and 56 unique media assets.
- Archived 08B recovery restored 33 slides and 39 media placements, including the 11-frame GIF. `recovered_05`-`recovered_08` show Haworth projections of L- and D-glucose and L- and D-idose; `recovered_12` is the Fischer projection of D-fructose.
- The four recovered Haworth CDML files each encode one bonded H at C1 through C5, two
  hydrogens on C6, and one on each hydroxyl oxygen. Counting the explicit H atoms and the
  atom-level hydrogen counts gives `C6H12O6`. The archive shows &alpha;-L-glucose,
  &alpha;-D-glucose, &beta;-L-idose and &beta;-D-idose in that order. Preserve the five OH
  boxes on each glucose hint from archived slide 71, including the terminal OH in
  CH&#x2082;OH. The CDML uses hidden ring carbons and a stronger front edge. Render with
  `ferrum render FILE.cdml --to svg -o -` and replace the molecule and the following four
  OH/HO annotation groups in the plain and hint SVGs. Keep the live terminal CH&#x2082;OH
  label and the hint overlays in the placed SVG.
- Slides 12-14 retain six choices in authored positions A=`image_004`, B=`image_003`, C=`image_005`, D=`image_008`, E=`image_007`, F=`image_006`. F is the Fischer projection. Same-stem drawn SVGs replace `image_006.png`, `image_007.png`, and `image_008.png`; A, B, and C remain original.
- Option F shows open-chain D-glucose (ChEBI:42758, `ARLRDM`,
  `O=C[C@H](O)[C@@H](O)[C@H](O)[C@H](O)CO`). Its angled aldehyde and four hydroxyls
  follow the imported projection. On slide 30, `image_021` is D-xylose (`ARLDM`) and
  `image_022` is D-xylulose (`MKLDM`). On slide 31, `image_023` through `image_025` are
  the meso (`MRKRM`), D (`MLKDM`), and L (`MRKLM`) 3-ketopentoses. These three originals
  label both stereocenters with C.
- The six same-stem CDML files retain bonded terminal CH<sub>2</sub>OH groups and explicit
  tetrahedral assignments. Render with Ferrum 26.12.0 using
  `ferrum render FILE.cdml --to svg -o -` and replace the contents of the single molecular
  group in the placed SVG. Its transform, viewport, accessible text, metadata, and slide 31
  captions preserve the original placements. `ferrum convert FILE.cdml --to smiles -o -`
  exports each configured molecule directly.
- `image_010.cdml` contains the complete D-glucose graph in both projections. The wedge view
  shows C2-C5, with both terminal hashes broad at the chiral carbon. In both views the C3 bond
  meets the O of HO. `image_035.cdml` contains D-glyceraldehyde (`ADM`, `O=C[C@H](O)CO`) and
  L-glyceraldehyde (`ALM`, `O=C[C@@H](O)CO`). Each terminal alcohol keeps its C-O bond in the
  editable graph and displays as CH<sub>2</sub>OH.
- `image_010` and `image_035` use explicit aldehyde C=O and C-H bonds in both views.
  Render the maintained CDML with `ferrum render FILE.cdml --to svg -o -`. Copy the children of
  each top-level molecular group, in order, into its corresponding shipped group at `scale(3)`.
  Keep the captions and viewport. In `image_010`, the green terminal atoms show CHO above C2
  and CH<sub>2</sub>OH below C5 on both 08B slide 15 and 08C slide 29.
- In the four-panel glucose/idose comparison, `image_037` through `image_040` show
  D-glucose (`ARLRDM`), L-glucose (`ALRLLM`), L-idose (`ARLRLM`), and D-idose
  (`ALRLDM`). Each same-stem CDML specifies the four stereocenters, an aldehyde with O1 and H1
  bonded to C1, and a condensed C6 hydroxymethyl group. Render each CDML as above and copy the
  entire sequence of molecular records into its `fischer-projection` group at `scale(2)`.
  The aldehyde's three bond directions at C1 are 120 degrees apart. Slides 41 and 42 use the
  same four figures. Each SVG identifies its original slide image, PubChem CID and isomeric SMILES.
- Ferrum 26.12.0 supports `condensed="hydroxymethyl"` on the terminal alcohol's C-O single
  bond. A formyl compact group gives `unsupported compact-group catalog key: formyl`.
  To reproduce the separate bond limitation, set `condensed="formyl"` on C1-O1 (type
  `n2`) in a scratch copy of `image_037.cdml` and run `ferrum validate FILE.cdml`, then
  `ferrum render FILE.cdml --to svg -o -`. Validation passes and rendering reports that
  the molecule roots do not match the authoritative document projection. The five maintained
  figures show the full aldehyde directly from the editable CDML, including both C=O strokes
  and the C-H bond. `ferrum convert FILE.cdml --to sdf_v2000` exports the configured molecules.
- The accepted 08B artwork set is `image_006`, `image_010`, `image_016`, `image_018`, `image_020`-`image_026`, `image_029`-`image_040`, and `image_045`-`image_048`. Slide 35 uses the `image_029`-`image_034` hint variants, while the D/L choices `image_047` and `image_048` use the same unnumbered convention as A, B, C and F. Worksheet slides 94-98 and 100-105 use CDML `worksheet_94.cdml` and `worksheet_100.cdml` respectively. The corrected prompts specify &beta;-pyranose and an aldopentose with `(CHOH)4`.
- In `worksheet_97.drawn.svg` and `worksheet_103.drawn.svg`, the numbered Haworth prompts sit
  outside the answer boxes. Each asks where C6 lies relative to C5. Worksheet 103 also asks where
  C1 lies relative to C2. When refreshing the molecular drawing, replace the `ferrum-worksheet`
  group and preserve the `exocyclic-carbon-prompts` group and empty response fields.
- 08B `image_020.jpg` bears the credit Copyright © 2008 Pearson Education, Inc., publishing as
  Pearson Benjamin Cummings.
- The six 08B ketose quiz options on slides 34-36 have the following native Haworth inputs.
  The SVG metadata records the cyclic isomeric SMILES. The D/L exercise uses
  `image_048.drawn.svg` for its separate option E, &beta;-L-arabinofuranose.

  | Option and stem | Sugar | Code | Ring | Anomer |
  | --- | --- | --- | --- | --- |
  | A, `image_029` | D-idose | `ALRLDM` | pyranose | `beta` |
  | B, `image_030` | D-psicose | `MKRRDM` | furanose | `alpha` |
  | C, `image_031` | D-sorbose | `MKRLDM` | furanose | `beta` |
  | D, `image_032` | D-arabinose | `ALRDM` | pyranose | `beta` |
  | E, `image_033` | D-tagatose | `MKLLDM` | pyranose | `beta` |
  | F, `image_034` | D-altrose | `ALRRDM` | pyranose | `beta` |

  To recreate a sidecar, run `ferrum haworth --sugar-code CODE --ring RING --anomer ANOMER --cdml`
  with Ferrum 26.12.0. Set ring oxygen `a0` to black as in the maintained CDML files.
  Run `ferrum render FILE.cdml --to svg -o -` and replace the intact molecular group in both
  the plain and hint SVGs. Keep their placement transforms and separate hints. For option E,
  also used in the 08C recap, the cyclic IsoSMILES is `OC[C@@]1(O)OC[C@@H](O)[C@H](O)[C@@H]1O`.
  The C2, C3 and C4 hydroxyls point up, the C5 hydroxyl points down, and the hint boxes the
  C1 CH&#x2082;OH below C2. The same-stem PNGs preserve the original quiz figures.
- D/L choices D and E use `image_047.cdml` and `image_048.cdml`. Their catalog
  projections are &alpha;-L-idopyranose (`ARLRLM`, pyranose, alpha) and &beta;-L-arabinofuranose
  (`ARLLM`, furanose, beta). Both show implicit ring-carbon hydrogens. The C6 branch
  in D points down from C5. In E the C5 branch points down and slightly left from C4.
  The six quiz choices use a common scale for each ring size. On the two-sugar teaching
  slide, the captions identify C5 and C6 in the unnumbered projections.
- The instructor versions `image_047_numbered.cdml` and `image_048_numbered.cdml`
  retain editable carbon numbers. In E, the four explicit ring hydrogens lie on the
  faces opposite their OH or CH&#x2082;OH substituents. To review the numbering, run
  `ferrum render image_048_numbered.cdml --to svg -o instructor.svg`, substituting
  `image_047_numbered.cdml` for D. To refresh either displayed figure, render its
  base CDML with Ferrum 26.12.0 using `ferrum render FILE.cdml --to svg -o plate.svg`.
  Replace the intact molecular group inside the existing SVG placement transform with
  the top-level molecular group from `plate.svg`.
- `image_007.drawn.svg` is an
  open-chain D-glucose drawing. Its explicit aldehydic H and terminal alcohol H keep the
  carbonyl and primary alcohol unambiguous; four wedge/hash bonds preserve the assigned
  stereochemistry. `image_008.drawn.svg` is cyclic D-glucose with four assigned stereocenters and a
  wavy anomeric C1-OH bond, keeping the anomer unspecified in the question. The original raster
  files are retained as import evidence.
- Chemistry source: the artwork investigation checked the
  open-chain structure against [PubChem CID 107526](https://pubchem.ncbi.nlm.nih.gov/compound/aldehydo-D-glucose), formula `C6H12O6`, and centers C2 R,
  C3 S, C4 R, C5 R. Its input SMILES is `O=C[C@H](O)[C@@H](O)[C@H](O)[C@H](O)CO`. The cyclic input is
  [PubChem CID 5793](https://pubchem.ncbi.nlm.nih.gov/compound/5793), `C([C@@H]1[C@H]([C@@H]([C@H](C(O1)O)O)O)O)O`; formula `C6H12O6`, four assigned
  tetrahedral centers, one unassigned anomeric center. Ferrum accepts the wavy bond but not durable
  `stereoSemantics` / `stereoDepictions` records, so those records are omitted for
  `image_008.cdml`; the four fixed wedge/hash bonds and one wavy C1-OH remain.
- Regenerate from
  the maintained CDML with Ferrum available on `PATH`:

  ```sh
  mkdir -p _temp
  ferrum render biochem/LECT08/djot/assets/lect08b-carbs_1-monosaccharides/image_007.cdml --output _temp/image_007.raw.svg
  ferrum render biochem/LECT08/djot/assets/lect08b-carbs_1-monosaccharides/image_008.cdml --output _temp/image_008.raw.svg
  ```

  Both sources use native hidden carbons so adjoining skeletal bonds meet at a shared vertex.
  Replace the single molecular group of the placed SVG with the raw SVG's top-level `g`.
  Keep the shipped title, description, and viewport.
- For `image_016` and `image_018`, the same-stem CDML draws each triose and its labels.
  Ferrum's condensed hydroxymethyl bonds retain both the terminal carbon and oxygen. The
  glyceraldehyde Fischer projections place OH on the right for D and HO on the left for L.
  Run `ferrum render image_016.cdml --to svg -o -` or the same command for `image_018.cdml`
  with Ferrum 26.12.0. Copy the contents of each top-level molecular group to the matching
  named group in CDML order in the shipped SVG. The SVG holds the viewport, captions,
  generic R labels, source credit, and verified IsoSMILES. The original slide images are
  `image_016.png` and `image_018.png`.
- The editable `image_026.drawn.svg`, `image_035.drawn.svg`, `image_036.drawn.svg`,
  `image_045.drawn.svg`, and `image_046.drawn.svg` are the masters for their final placement,
  captions, highlighting, and label offsets. The same-stem CDML files carry the structural evidence.
  When refreshing chemistry, replace the affected Ferrum structure group at the existing scale.
  Preserve the four equal-scale 3-ketohexose structures in `image_026` and the upper-bound
  wording in `image_035`. Keep the
  shared projection scale and separate number key in `image_045`, and the eight named Fischer
  projections with the three blue comparisons in `image_046`. Reuse the maintained 3-ketohexose
  structure groups because the native Fischer command supports aldoses and 2-ketoses.
- For each terminal alcohol in `image_026`, `image_036`, `image_045` and `image_046`,
  run `ferrum render FILE.cdml --to svg -o -`. The condensed C-O bond supplies two
  atom-local glyph groups, CH&#x2082; and OH. Retain their rendered positions and the attached
  backbone endpoint so the bond approaches the middle of C. In `image_045`, apply the
  number-key color to C and black to H&#x2082;OH. The four yellow rectangles in `image_036.cdml`
  supply the padding around the C5 hydroxyls and glucose captions.
- For `image_020.drawn.svg`, produce each molecular group with Ferrum 26.12.0 using
  `ferrum fischer '<IsoSMILES>'`. The six shared records are `d_glyceraldehyde`, `d_ribose_open`,
  `d_glucose_open`, `d_galactose_open`, `dihydroxyacetone`, and `d_fructose_open`.
  D-ribulose uses `O=C(CO)[C@H](O)[C@H](O)CO` from PubChem CID 151261. Use the editable
  SVG as the composition master for the two rows, carbon-count columns, and highlights. Preserve
  a common molecular scale and the Pearson credit. [sugars.yaml](../../../biol301/LECT04/chemistry/sugars.yaml)

## `lect08c-carbs_2-monomer_exercises.djot`

- Import inventory: `assets/lect08c-carbs_2-monomer_exercises/import_report.json`.
- 08C uses local `image_019`-`image_021`, shared 08B `image_010` and `image_036`, and Haworth quiz
  drawings. The original C3-18 classification series was retained because the compared redraws
  crowded substituent labels.
- The three Haworth panels in "Take a Minute to Draw Some Sugar" use the
  [sugar catalog](../../../biol301/LECT04/chemistry/sugars.yaml) records
  `alpha_d_glucopyranose` (019), `beta_d_glucopyranose` (020), and `beta_d_galactopyranose`
  (021). Generate the base projections with Ferrum 26.12.0 using
  `ferrum haworth --sugar-code CODE --ring pyranose --anomer ANOMER --cdml`.
  The code and anomer are `ARLRDM alpha`, `ARLRDM beta`, and `ARLLDM beta`, respectively.
  The maintained CDML files also carry the source panels' display choices. Both glucose
  drawings show the H bonded to each ring carbon. The C1 H and hydroxyl O are blue, and
  the hydroxyl H and ring O are magenta. Galactose uses black labels and implicit ring hydrogens.
  All three CDML files retain five assigned stereocenters.
- To refresh any of the three placements, render the maintained CDML from its asset directory
  with `ferrum render image_019.cdml --to svg -o -` (substitute the panel number).
  Replace the child of the same-stem SVG's `haworth-projection` group with the raw SVG's
  outermost `g`. Keep the shared `translate(-940 -1467) scale(4)` transform, the
  `0 0 500 480` viewBox, and the separate name below the molecule. The carbon
  of the condensed CH<sub>2</sub>OH group sits directly over the bond to C5.
- 08C slide 35, "Where Pyranose and Furanose Get Their Names," and 08B slide 77:
  the Pyran and Furan templates replace the original `image_035.jpg` and `image_036.jpg`
  with same-stem `image_035.drawn.svg` and `image_036.drawn.svg` in the left and right slots. These are
  the unsaturated parent rings that lend their names to the sugar forms. Pyran has six ring atoms,
  oxygen at the top, and double bonds at C2=C3 and C5=C6, leaving C4 opposite oxygen saturated;
  Furan has five ring atoms and two double bonds. The Pyran/Furan labels are included in the SVGs;
  the finalized SVG viewBoxes restore a tight crop without clipping and preserve each original
  aspect ratio.
- Render the same-stem CDML sources to scratch.

  ```sh
  mkdir -p _temp
  ferrum render biochem/LECT08/djot/assets/lect08c-carbs_2-monomer_exercises/image_035.cdml --output _temp/image_035.raw.svg
  ferrum render biochem/LECT08/djot/assets/lect08c-carbs_2-monomer_exercises/image_036.cdml --output _temp/image_036.raw.svg
  ```

  Both CDML files use `show="no"` on the skeletal carbons. Ferrum joins the bonds at the
  carbon vertices and draws the shorter stroke of each double bond inside the ring. Replace
  the ring group of the placed SVG with the first top-level `g` from the raw render. Keep
  the shipped root, title, description, and editable caption.

## `lect08d-carbs_3-oligosaccharides.djot`

- Import inventory: `assets/lect08d-carbs_3-oligosaccharides/import_report.json`.
- Accepted replacements are `image_003`, `image_005` through `image_011`, and `image_031`.
  The original `image_005.jpg`, `image_006.jpg`, and `image_007.jpg` identify Wiley Figure
  11-13a, 11-13b, and 11-13c, respectively, and credit John Wiley & Sons, Inc.
- For `image_003`, `image_006`, and `image_009`, use the `beta_lactose` record. Use `sucrose`
  for `image_005` and `beta_maltose` for `image_007` and `image_031`. Each record contains the
  complete verified isomeric SMILES. The six same-stem CDML files store the linked Haworth
  structures with their substituents and stereochemistry. To rebuild one from the catalog,
  use Ferrum 26.12.0 `ferrum haworth '<IsoSMILES>' --cdml`. For the compact `image_003`
  layout, add 25 CDML units to the Y coordinates of the glucose atoms `a6` through `a16`
  in the fresh output. The maintained `image_003.cdml` already includes that offset.
  Run `ferrum validate <file.cdml>` and `ferrum convert <file.cdml> --from cdml --to smiles -o -`.
  Compare canonical isomeric SMILES with the catalog. [sugars.yaml](../../../biol301/LECT04/chemistry/sugars.yaml)
- Render any of these six CDML files directly with
  `ferrum render <file.cdml> --highlight-atom <id>=b1dfd7 --to svg -o -`.
  Copy the molecular group and the highlight ellipse into the corresponding SVG.
  The projection assigns `a7` for sucrose and `a5` for lactose and maltose.
  Retain the finished SVG's viewport, carbon numbers, residue names where present, and credits.
  The `image_009` and `image_031` quiz figures leave the linkage answer to the slide reveal.
- `image_008.cdml` stores the worksheet orientation of sucrose (ChEBI:17992) and all nine
  stereocenters, with hidden skeletal carbons and heavier front Haworth edges. Run
  `ferrum validate image_008.cdml` and `ferrum render image_008.cdml --to svg -o -` from the
  asset directory. Substitute the sole output group at the existing position in
  `image_008.drawn.svg`. Keep the live carbon numbers, residue names, and viewport.
- `image_010.drawn.svg` shows beta-D-glucopyranose, open-chain D-glucose, and D-gluconate.
  The original image shows gluconic acid. The alkaline conditions and the balanced `image_011`
  on the next slide support the carboxylate product. The source image credits *Biochemistry*,
  Sixth Edition, p. 309c, © 2007 W. H. Freeman and Company. The D-gluconate isomeric SMILES is
  `O=C([O-])[C@H](O)[C@@H](O)[C@H](O)[C@H](O)CO`.
  To regenerate a Fischer structure, retain `paper`, `standard`, and its molecule
  (`847-open-chain-d-glucose` or `847-d-gluconate`) in a scratch copy of `image_010.cdml`.
  Use Ferrum 26.12.0 to `validate` and `render` it. For each C6 alcohol, copy native
  source-order groups 67 (CH&#x2082;), 69 (OH), and 79 (C5-C6 bond) into the matching
  `*-hydroxymethyl` SVG group at its existing translation. The CDML marks the C6-O6
  bond as condensed and keeps both atoms in the sugar graph.
  Copy the native C-O bond and O<sup>-</sup> label groups into `gluconate-carboxylate-oxygen` at its existing
  translation. The editable SVG holds the other structure groups, reagent labels, and arrows.
  For the complete Haworth ring, isolate `847-beta-d-glucopyranose` with the same paper
  and standard. Render the molecule and copy the contents of its group into `closed-glucose`.
  Native hidden ring carbons join all adjacent bonds at the same vertex. The condensed
  C6-O6 bond places the terminal alcohol on a single baseline.
  The C4 oxygen sits 0.001 drawing unit left of its carbon to place
  the hydrogen outside the ring while aligning the oxygen with the vertical bond.
- `image_011.cdml` stores the common R substituent on each side of the balanced Benedict
  equation as a query atom with one attachment. Ferrum 26.12.0 validates the queries and
  draws the R glyphs with bond clearance when given their atom aliases. From the asset
  directory, run `sed -e 's/<query /<atom /g' -e 's|</query>|</atom>|g' image_011.cdml | ferrum render - --to svg -o -`.
  Replace the two children of `ferrum-rendered-chemical-geometry` with the two molecular
  groups in output order. The finished SVG holds the aligned reagents, arrow, precipitate
  marks, and caption.
- The broader image decisions are recorded in `../../../output/biochem_carb_projections.tsv`.

## `lect08e-carbs_4-polysaccharides.djot`

- Import inventory: `assets/lect08e-carbs_4-polysaccharides/import_report.json`.
- Slide 3: `image_001.png` -> `homopolysaccharide-forms.drawn.svg`;
  `image_002.png` -> `heteropolysaccharide-forms.drawn.svg`. Retain the category text below. The figures preserve
  eight-residue linear chains, eight-residue trunks plus three-residue branches, the source branch
  attachment at trunk residue 7, and dashed continuations. Horizontal rows fill the upper panels
  with larger headings and residue cues. Alternating A/B letters distinguish the two-type chain.
- Slides 4 and 7: `image_003.jpg` -> the
  same `polysaccharide-types.drawn.svg` composite in both slots, for the initial comparison and its later reuse.
  Slide 16: `image_011.png` -> `glycogen-ends-and-branches.drawn.svg`, distinguishing the 13 non-reducing ends, 12
  branch-bearing interior residues, one reducing end, and &alpha;(1->6) branches every 8-12
  residues. Each blue branch point has three incident bonds.
- The artwork audit
  compared `homopolysaccharide-forms.drawn.svg`, `heteropolysaccharide-forms.drawn.svg`, `polysaccharide-types.drawn.svg`, and `glycogen-ends-and-branches.drawn.svg`
  with the source assets. Regenerate recipe outputs into the slide repository's `_temp/`
  directory:

  ```sh
  mkdir -p _temp
  out="$PWD/_temp/polysaccharides"
  (cd ~/nsh/svg-creative-tools && source source_me.sh && python3 -m illustrations.biochem.polysaccharides.build --output-dir "$out")
  ```

## Additional reviewed placements

- 08B deck slide 57 places the separate ketone-alcohol hemiketal and
  aldehyde-alcohol hemiacetal figures together. Preserve both as distinct
  structures; the source PNGs remain in the asset folder and the live slide
   uses the same-stem drawn SVGs. The later hemiacetal motion example is a separate
  slide and should not be conflated with this paired static comparison.
  `../../../output/biochem_reactions.tsv` records both slots.
- 08D deck slide 13 uses a drawn SVG for the copper oxidation-state cue and
  intentionally omits stoichiometric coefficients; its speaker note explains
  that two Cu(I) ions form each Cu&#x2082;O unit. Slide 14 explicitly shows the balanced
  equation R-CHO + 2Cu&sup2;&#x207A; + 5OH&#x207B; -> R-COO&#x207B; + Cu&#x2082;O + 3H&#x2082;O. Keep the cue diagram distinct
  from the balanced reaction equation. Both placements and original assets are
  listed in `../../../output/biochem_reactions.tsv`.
- For Haworth and Fischer structures, maintained CDML files document the
  structural source where supplied, while the `.drawn.svg` files named in the
  Djot are the delivered figures. Keep imported originals alongside those
  authored sources and final SVGs as provenance evidence. The accepted
  placement inventory is `../../../output/biochem_carb_projections.tsv`.

