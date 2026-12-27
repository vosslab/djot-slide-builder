# Ferrum 26.12.0 handoff

These reproduction cases and slide references document an earlier Ferrum Chemical Forge 26.12.0
build tested on December 26, 2026 on macOS. They preserve the observed behavior and expected
chemistry from that snapshot.

The currently installed 26.12.0 build exposes `render --skeletal`, static atom and bond highlights
on `render`, and `haworth`, `fischer`, and `chair` commands for configured carbohydrate SMILES.
Review these routes per molecule for the required projection, stereochemistry, and slide-size
readability. Record independently confirmed limitations and local dispositions using the current
[illustration plan](../active/biol301_scientific_illustration_plan.md#verification-and-completion).

![The catalog alpha-glucose drawing crosses a ring bond. The SDF import drawings are identical. Native SMILES insertion shows distinct C1 wedge and hash bonds.](ferrum_26_12_evidence/glucose-stereo.webp)

## Tetrahedral stereo in the CLI

From the slide repository root, prepare the two anomers and a smaller enantiomer pair.

```bash
export FERRUM="$HOME/nsh/RUST/ferrum-chemical-forge/build/bin/ferrum"
mkdir -p _temp/ferrum_handoff
handoff_dir=$(mktemp -d "_temp/ferrum_handoff/run.XXXXXX")
cd "$handoff_dir"
"$FERRUM" --version
printf '%s\n' 'OC[C@H]1O[C@H](O)[C@H](O)[C@@H](O)[C@@H]1O' > alpha.smi
printf '%s\n' 'OC[C@H]1O[C@@H](O)[C@H](O)[C@@H](O)[C@@H]1O' > beta.smi
printf '%s\n' 'C[C@H](O)F' > r.smi
printf '%s\n' 'C[C@@H](O)F' > s.smi
for name in alpha beta r s; do
  "$FERRUM" convert "$name.smi" --to cdml -o "$name.cdml"
  "$FERRUM" coords "$name.cdml" -o "$name.coords.cdml"
  "$FERRUM" render "$name.coords.cdml" -o "$name.coords.svg"
  "$FERRUM" convert "$name.smi" --to sdf_v2000 -o "$name.sdf"
  "$FERRUM" open "$name.sdf" -o "$name.open.cdml"
  "$FERRUM" render "$name.open.cdml" -o "$name.open.svg"
done
"$FERRUM" convert alpha.cdml --to smiles
```

- **Direct CDML conversion loses tetrahedral semantics and depiction.** All four CDML files use
  plain single bonds and have no `stereoSemantics`. The last command returns
  `OCC1OC(O)C(O)C(O)C1O`, with no configuration. Running `coords` does not restore stereo.
  Each pair renders to identical SVGs.
- **SDF import loses the tetrahedral depiction.** Ferrum's V2000 output contains opposite
  wedge/hash codes at glucose C1 and at the enantiomeric center of the small pair. The opened
  CDML retains `stereoSemantics`, with differing parity at glucose atom index 4 (C1) or at
  index 1 of the small pair. All single bonds still serialize as `n1` with no
  `tetrahedralDirectedBond` depiction, so each pair renders identically.
- **Expected.** Preserve the five configured glucose stereocenters, with only C1 inverted
  between anomers, and the configured center in each small molecule. Render correctly
  directed wedge/hash bonds so the configurations are distinguishable.
  [ChEBI alpha-D-glucopyranose](https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:17925) and
  [ChEBI beta-D-glucopyranose](https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:15903).

The native Python binding on the same installation supplies a control with five directed
tetrahedral bonds in each anomer and opposite wedge/hash marks at C1. The same CLI renderer
displays the marks from that CDML. This uses generic 2D coordinates. Run from the reproduction
directory with the installed binding's Python 3.12 ABI.

```bash
PYTHONPATH="$HOME/nsh/RUST/ferrum-chemical-forge/build/current/runtime/python" python3.12 - <<'PY'
from pathlib import Path
import ferrum_chem as ferrum

placement = ferrum.validate_insertion_placement_v1(40.0, 200.0, 150.0)
for name in ("alpha", "beta", "r", "s"):
    session = ferrum.DocumentSession.load('<cdml xmlns="urn:ferrum:cdml"/>')
    molecule = ferrum.prepare_smiles_molecule_v1(Path(f"{name}.smi").read_text().strip(), placement)
    operation = ferrum.DocumentOperationV1.insert_molecule_v1(molecule)
    result = session.apply_document_operation_v1(0, operation)
    Path(f"{name}.native.cdml").write_text(result.observation.snapshot.cdml)
PY
"$FERRUM" render alpha.native.cdml -o alpha.native.svg
"$FERRUM" render beta.native.cdml -o beta.native.svg
```

## Coordinate scale and clipping

In the same reproduction, `alpha.coords.cdml` has heavy-atom bonds of roughly 1.5 CDML units,
with atom centers spanning x = -3.66 to 3.17 and y = -2.82 to 2.58. Its SVG uses a page
`viewBox` from (0, 0) measuring about 595 by 842 units. Labels overlap and the drawing clips
against the top and left edges. The SDF-open route places the same atom skeleton inside the
page with 40-unit bonds. Generate coordinates in the output document's drawing space so the
molecule and its labels are visible at normal bond scale.

![The top-left crop of the CLI SVG shows only a small clipped fragment of glucose.](ferrum_26_12_evidence/coordinate-clipping.webp)

## Glucopyranose catalog templates

Both catalog entries have C3-OH directed down. In the alpha template, the C1-OH segment also
crosses the C2-C3 ring edge. The ring front uses a mixture of solid wedges and a heavy bond.
In the standard Haworth orientation with C1 at right, C2-OH, C3-OH and C4-OH point down, up and
down in both anomers, and C5-CH2OH points up. C1-OH points down for alpha and up for beta.
Give the ring front a consistent heavy stroke and keep substituent bonds clear of the ring
edges. [IUPAC carbohydrate nomenclature](https://iupac.qmul.ac.uk/2carb/05.html).

From the reproduction directory, generate both catalog drawings through the shipped CLI.

```bash
python3 - <<'PY'
import json
import os
from pathlib import Path
import subprocess

def operation(**fields):
    request = dict(schema="ferrum-operation-request-v1", request_id="glucose", operation=fields)
    response = subprocess.check_output(
        [os.environ["FERRUM"], "protocol", "run", "-"], input=json.dumps(request), text=True
    )
    return json.loads(response)["outcome"]

document = '<cdml xmlns="urn:ferrum:cdml"/>'
fence = operation(kind="document.inspect", document=document)["document_fence"]
for name in ("alpha", "beta"):
    entry = f"biomolecules/carbohydrates/d-glucose/{name}-d-glucopyranose"
    result = operation(kind="catalog.insert.v1", document=document, catalog_id=entry,
                       anchor_x=200, anchor_y=250, **fence)
    Path(f"{name}.catalog.cdml").write_text(result["document"])
PY
"$FERRUM" render alpha.catalog.cdml -o alpha.catalog.svg
"$FERRUM" render beta.catalog.cdml -o beta.catalog.svg
```

## Haworth input and projections

```bash
"$FERRUM" haworth 'O1CCCCC1OC2CCCCO2' -o scaffold.svg
"$FERRUM" haworth 'O1CCCCC1OCC2CCCCC2O' -o help-example.svg
"$FERRUM" haworth 'C1CCOCC1' -o single-ring.svg
"$FERRUM" haworth ARLRDM -o sugar-code.svg
"$FERRUM" haworth "$(cat alpha.smi)" -o alpha.haworth.svg
"$FERRUM" haworth 'OC[C@H]1O[C@@](CO)(O[C@H]2O[C@H](CO)[C@@H](O)[C@H](O)[C@H]2O)[C@@H](O)[C@@H]1O' -o sucrose.haworth.svg
```

- The first command works. The advertised help example and the single ring fail the direct
  topology check, which requires two five- or six-membered C/O cycles and a direct bridge
  oxygen. Update the help example to the working scaffold.
- `ARLRDM` is the open-chain D-glucose key in Ferrum's `data/sugar_codes.yaml`. The active
  `haworth` command rejects it as structural SMILES with exit status 1. It also rejects
  the isomeric glucose and sucrose inputs. The current parser accepts uppercase C/O atoms,
  branches and one-digit ring closures and has no stereochemical SMILES syntax. Sugar-code
  support would need explicit ring size and anomer selection for ring drawings.
- **Requested capability.** Generate single-ring and linked Haworth drawings from verified
  isomeric SMILES, preserving each substituent's side and each glycosidic endpoint. Prioritize
  glucose anomers (03C45, 04C11), free beta-D-ribofuranose and 2-deoxy-beta-D-ribofuranose
  (05C10/15), and sucrose, lactose, and maltose (04C12, 30-33, 37). An alpha(1-6) branch
  fixture should cover the linkage in 04C35.
- **Requested capability.** The installed CLI exposes no Fischer projection or chair
  generation from isomeric SMILES. For open-chain D-glucose, the Fischer form needs a vertical
  chain with CHO at top, CH2OH at bottom and C2-C5 OH right/left/right/right (02C51, 03C43-44,
  04C28). The beta-D-glucopyranose chair used in 04D20-21 and 05D18/20 needs the
  <sup>4</sup>C<sub>1</sub> conformation with all nonhydrogen substituents equatorial.
  Fischer and Haworth also appear in those quiz and feedback slides.
  [IUPAC Blue Book, Chapter 10](https://iupac.qmul.ac.uk/BlueBook/P10.html).

## Reference data errors

- `data/biomolecule_smiles.yaml` labels `OCC1(O)OCC(O)C1O` as beta-D-fructofuranose. The
  entry gives the five-carbon formula C5H10O5 and has no specified configuration. Its
  CID 2723872 identifies fructopyranose with unspecified anomer. Use
  `OC[C@H]1O[C@](O)(CO)[C@@H](O)[C@@H]1O` and PubChem CID 439709 for
  beta-D-fructofuranose. With Ferrum, compare
  either string using `printf '%s\n' '<SMILES>' | "$FERRUM" convert --from smiles --to inchi_standard -`.
  This monosaccharide is the structural reference for the fructofuranose unit in the sucrose
  examples on 04C30-31.
  [PubChem 2723872](https://pubchem.ncbi.nlm.nih.gov/compound/D-fructopyranose),
  [ChEBI 28645](https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:28645) and
  [PubChem 439709](https://pubchem.ncbi.nlm.nih.gov/compound/439709).
- `data/sugar_codes.yaml` swaps two L-ketohexose names. `MKLLLM` is L-psicose (C3-C5 OH
  left/left/left in Fischer projection). `MKRRLM` is L-tagatose (right/right/left).
  The paired D/L projection reference is on 03C44.
  [ChEBI L-psicose](https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:145026) and
  [ChEBI L-tagatose](https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:134275).

## Aromatic molecules and skeletal display

The same native insertion route loses tetrahedral stereo for the aromatic molecules tested.
Use the `s-ibuprofen`, `r-ibuprofen` and `atp` IsoSMILES in
[carbon.yaml](../../../biol301/LECT03/chemistry/carbon.yaml) as `.smi` inputs in both command
loops above. Both `ferrum_chem.parse_smiles` and the V2000 exports retain one directed
wedge/hash bond in each ibuprofen enantiomer and four in ATP(4-). The native insertion
and CLI SDF-open CDML each have zero
tetrahedral semantic records and zero directed tetrahedral bonds for all three. The two
ibuprofen SVGs become identical. Preserve configuration through document preparation,
including any aromaticity normalization, and render the resulting directed bonds.
The affected BIOL 301 examples are the enantiomer comparison (03C18) and ATP (03C29).

For skeletal display, add `ethanol.smi` containing `CCO[H]` to the native insertion loop.
Then render the molecule with and without explicit carbon visibility attributes.

```bash
sed 's/name="C"/name="C" show="no"/g' ethanol.native.cdml > ethanol.hidden.cdml
"$FERRUM" render ethanol.native.cdml -o ethanol.native.svg
"$FERRUM" render ethanol.hidden.cdml -o ethanol.hidden.svg
```

The hidden CDML retains both heavy-atom bonds. The first SVG draws both and the second
draws only an oxygen label. Provide a skeletal label mode that suppresses the carbon
text while retaining the C-C and C-O bonds. The ethanol and water interaction on 03C46
needs both the alcohol skeleton and the hydroxyl hydrogen.

Reducing the document font size to hide carbon labels can also erase hashed stereobonds.
Generate native CDML for `morphine` from
[elements.yaml](../../../biol301/LECT02/chemistry/elements.yaml). Add
`<standard font_size="0.001"/>` before the molecule and rerender. The four `h1` bonds
remain in CDML, but their strokes disappear in the SVG, even with 12-point fonts on
each atom. The BIOL 301 helper retains full labels on molecules with `w1` or `h1`
bonds to preserve Ferrum's ordinary stereobond rendering.

## Atom highlights on static ATP

03C29 and 10B16 use the same ATP figure. Ferrum 26.12.0 supports atom and bond
highlights in `ferrum-reaction-v2`. A single step rendered all three colors on
glycerol. The ordinary `ferrum render` command lacks this option.

To reproduce, save `molecule_cdml("atp", skeletal=True)` from the
[slide helper](../../../biol301/chemistry/ferrum.py) as `slide.cdml`. Use it as the
initial drawing in a one-step reaction with a 1,000 ms duration. Highlight phosphorus
atoms 16, 20 and 24 by their CDML IDs. Run
`ferrum reaction render slide.json --at-ms 500 --to svg -o -`.
The reaction reader rejects `stereoSemantics`. In a diagnostic copy without stereo
metadata it still rejects the `w1` wedge. This is a reaction input limitation.

For static illustrations, expose atom and bond highlights on the ordinary document
renderer while retaining stereochemistry, label placement and bond clipping. The
current slide recipe puts colored circles behind the three phosphorus labels.

## Bond weights at slide size

04D13 shows phosphatidylcholine beside a space-filling model and a membrane symbol.
The [lipid recipe](../../../biol301/LECT04/chemistry/lipids.py) currently thickens single
and double bond strokes after export. Check whether Ferrum's drawing settings can keep
the long tails legible at that size while separating the two lines of the cis double bond
and preserving the hashed bond at glycerol. If needed, extend those settings in Ferrum.

## Additional course cases

The course review records chlorophyll Mg-N coordination, renderer admission failures for
&alpha;-amanitin and rifampicin on 19C, native insertion failures for three eicosanoids,
and unreadable matched PIP<sub>2</sub> cleavage layouts. See the affected slides, catalog
inputs and rendering requirements in the
[chemistry follow-up table](biol301_illustration_review.md#other-chemistry-follow-up).
