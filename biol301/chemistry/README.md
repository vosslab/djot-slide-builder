# BIOL 301 chemistry figures

Use the [scientific illustration standard](../../docs/slide-specs/SCIENTIFIC_ILLUSTRATION_STANDARD.md)
when drawing or reviewing figures.

Ferrum owns the chemical drawing, including highlights. Use the recipe for each
lecture to arrange whole structures, captions, legends and reaction arrows. For
example, the ATP labels sit beside the phosphorus atoms that Ferrum highlights.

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
The figure environment also uses PyYAML, RDKit, Pillow, fontTools and lxml.

```python
from biol301.chemistry.ferrum import molecule, molecule_cdml, panel

structure = molecule("acetic-acid")
drawing = panel(structure, 20, 30, 240, 150)
editable = molecule_cdml("acetic-acid")
```

- `molecule` returns a standalone SVG with intrinsic width, height and a padded ink crop.
- `panel` places this SVG's contents inside a rectangle using translation and uniform scale.
- Ordinary structures label carbons and show heteroatom hydrogens. `expanded=True` also
  shows hydrogen counts on internal and terminal carbons.
  Use a bonded `[H]` when the hydrogen itself is part of the lesson.
- `skeletal=True` requests Ferrum's `--skeletal` mode. Use `atoms` and `bonds` for native
  highlights. The helper resolves zero-based positions in the input document to Ferrum IDs
  for `render --highlight-atom` and `--highlight-bond`.
- For a reaction, use `direction=(start, end)` to orient two atoms from left to right.
  The helper rotates the full Ferrum layout before rendering. Use `standard` for CDML
  settings such as `line_width`, `bond_width` and `font_size`. Check the assembled figure
  at teaching size, especially the gaps between glyphs and bonds.

## Sugar projections

Run `source source_me.sh && python3 -m biol301.LECT04.chemistry.sugars`.
For a single ring, pass the sugar code, ring and anomer separately. For example,
`ferrum haworth --sugar-code ARLRDM --ring pyranose --anomer beta --cdml` gives
editable beta-D-glucopyranose. The code for 2-deoxy-D-ribose is `AdRDM`.
For a linked sugar use one complete stereochemical graph. Specify the reducing
end when the projection requires it. Use `fischer` for the open chain and
`chair` for the chair view. Keep the drawing in its native projection.

To check an editable ring, export the CDML with `ferrum convert ring.cdml --to smiles -o -`
and again with `--to sdf_v2000`. Compare the two molecular graphs to the catalog, including
each stereocenter. Inspect the front edge, substituent orientations and bridge positions.

## Lecture recipes and molecule catalogs

Run a recipe from the repository root, for example
`source source_me.sh && python3 -m biol301.LECT04.chemistry.lipids`.
Lecture 04's `sugars`, `lipids`, and `amino` module commands build their Lecture 04 assets.
Invoke the borrowed figure recipes directly for the placements in other lectures.

| Destination | Explicit callable |
| --- | --- |
| LECT02 open-chain glucose | `sugars.water_fischer()` |
| LECT05 glucose projections and editable Haworth source | `sugars.summary_glucose_projections()` |
| LECT05 pentose comparison and numbering | `sugars.pentoses()` |
| LECT22 sucrose Haworth projection | `sugars.lattice_sucrose()` |
| LECT22 side-chain shapes for diffraction | `amino.diffraction_sidechains()` |
| LECT25 Gly76-Lys48 isopeptide bond | `amino.isopeptide()` |
| LECT15 steroid, eicosanoid, and odorant recipes | `lipids.reception()`, `lipids.eicosanoids()`, `lipids.odorants()` |
| LECT15 archived trenbolone card with explicit hydrogens and stereocenter labels | `lipids.archived_trenbolone()` |

Run an explicit function from the slide repository root. For example,
`source source_me.sh && python3 -c 'from biol301.LECT04.chemistry import sugars; sugars.water_fischer()'`.
The LECT15 functions rebuild the complete figures, including the matching recording and archive
copies of the steroid overview, steroid pathway and eicosanoid comparison. The recording's
trenbolone card belongs to `reception()`. The odorant recipe builds both question and answer
figures for each activity.
The shared helper reads all lecture catalogs, so the same molecule key works across lectures.

| Lecture | Recipes and molecule catalogs |
| --- | --- |
| [LECT02](../LECT02/chemistry/) | Elements and bonding |
| [LECT03](../LECT03/chemistry/) | Carbon chemistry and functional groups |
| [LECT04](../LECT04/chemistry/) | Sugar projections, lipids and amino acids |
| [LECT05](../LECT05/chemistry/) | Macromolecule summary and nucleic acids |
| [LECT11](../LECT11/chemistry/) | Enzymes, glycolysis and respiration |
| [LECT13](../LECT13/chemistry/) | Photosynthesis in Lectures 13 and 14 and shared molecule catalog |
| LECT15 | [Steroid and eicosanoid comparisons](../LECT15/chemistry/reception.py), [cAMP and phosphoinositide cleavage](../LECT15/chemistry/signaling.py) |

## Geometry and stereochemistry

Ferrum's Rust document insertion computes the atom coordinates and bond geometry.
RDKit reads hydrogen counts for the native CDML atom labels. Ferrum's typed validator
and CLI renderer produce the drawing. The bounding box includes native glyph paths,
wedge outlines and bond strokes.

Use the Ferrum 26.12 build with complete export checks. Earlier builds could omit
bonds at crowded NH and CH labels. When changing a catalog entry, check the highlighted
atoms against the new atom order. Review sugar projections against their configurations,
including the anomer and bridge positions.

Run `source source_me.sh && python3 -m biol301.LECT13.chemistry.light` for the photosynthesis
figures. This recipe places magnesium in the chlorophyll CDML and uses Ferrum to draw the
four Mg-N contacts. The measured absorption spectra stay in a separate source image.

Run `source source_me.sh && python3 -m biol301.LECT15.chemistry.signaling` for cAMP and
phosphoinositide cleavage. This recipe uses Ferrum's matched phosphoinositide example and
the signaling entries in the [shared molecule catalog](../LECT13/chemistry/light.yaml).
