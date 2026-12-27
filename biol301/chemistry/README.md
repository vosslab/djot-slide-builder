# BIOL 301 chemistry figures

Use the [scientific illustration standard](../../docs/slide-specs/SCIENTIFIC_ILLUSTRATION_STANDARD.md)
when drawing or reviewing figures.

Lecture 04's phosphatidylcholine figure uses Ferrum's skeletal render and static atom and bond
highlights for phosphate and the cis double bond. The ATP recipe still overlays circles on the
three phosphorus atoms and explains their colors in the legend. Verify the native atom highlights
and legend at slide size before replacing those circles.

Each YAML entry gives a unique key, molecule name, isomeric SMILES and identity source.
The SMILES specifies the protonation state, anomer and stereoisomer used in the figure.
Keep a literal `[H]` in the source when students need to see a particular covalent bond
to a hydrogen atom.
For a Haworth projection, record `sugar_code`, `ring` and `anomer` together in the
[sugar catalog](../LECT04/chemistry/sugars.yaml).

Run figure recipes from the slide repository root with its Python environment.
The local Ferrum 26.12 build supplies `build/bin/ferrum` and the matching
`build/runtime/python/ferrum_chem` extension. Set `FERRUM_ROOT` for a build outside
`~/nsh/RUST/ferrum-chemical-forge`. The Python version must match the extension.
The figure environment also uses PyYAML, RDKit, NumPy, fontTools and lxml.

```python
from biol301.chemistry.ferrum import molecule, molecule_cdml, panel

structure = molecule("acetic-acid")
drawing = panel(structure, 20, 30, 240, 150)
editable = molecule_cdml("acetic-acid")
```

- `molecule` returns a standalone SVG with intrinsic width, height and a padded ink crop.
- `panel` places this SVG's contents inside a rectangle using translation and uniform scale.
- Ordinary structures label carbons and show heteroatom hydrogens. `expanded=True` also
  shows carbon hydrogen counts. Literal hydrogen atoms in the source get their own bonds.
- `skeletal=True` uses a small native CDML carbon font at unmarked vertices. It retains
  full labels on charged and isotopic carbons and carbons bonded to a drawn H. Molecules with
  directed stereobonds retain the ordinary presentation to preserve native wedge and hash
  strokes. Check junctions and multiple bonds at final display size.

## Lecture recipes and molecule catalogs

Run a recipe from the repository root, for example
`source source_me.sh && python3 -m biol301.LECT04.chemistry.lipids`.
Each recipe writes the assets used by its lecture and any later decks that reuse its figures.
The shared helper reads all lecture catalogs, so the same molecule key works across lectures.

| Lecture | Recipes and molecule catalogs |
| --- | --- |
| [LECT02](../LECT02/chemistry/) | Elements and bonding |
| [LECT03](../LECT03/chemistry/) | Carbon chemistry and functional groups |
| [LECT04](../LECT04/chemistry/) | Sugar catalog, lipids and amino acids |
| [LECT05](../LECT05/chemistry/) | Macromolecule summary and nucleic acids |
| [LECT11](../LECT11/chemistry/) | Enzymes, glycolysis and respiration |
| [LECT13](../LECT13/chemistry/) | Photosynthesis and signaling |

## Geometry and stereochemistry

Ferrum's Rust document insertion computes the atom coordinates and bond geometry.
RDKit reads hydrogen counts for the native CDML atom labels. Ferrum's typed validator
and CLI renderer produce the drawing. The bounding box includes native glyph paths,
wedge outlines and bond strokes.

Ferrum 26.12 can lose tetrahedral records when its document writer resolves aromatic
bonds. For affected graphs the helper copies Ferrum's own pre-conversion directed bonds
and tetrahedral descriptors. It checks native atom ordering, endpoints and every coordinate
under the uniform document placement before transferring the records. Partial or mixed
stereo records that require interpretation raise an error. Compare stereocenters,
protonation and label placement against the catalog source.
