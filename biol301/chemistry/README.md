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
Each recipe writes the assets used by its lecture and any later decks that reuse its figures.
The shared helper reads all lecture catalogs, so the same molecule key works across lectures.

| Lecture | Recipes and molecule catalogs |
| --- | --- |
| [LECT02](../LECT02/chemistry/) | Elements and bonding |
| [LECT03](../LECT03/chemistry/) | Carbon chemistry and functional groups |
| [LECT04](../LECT04/chemistry/) | Sugar projections, lipids and amino acids |
| [LECT05](../LECT05/chemistry/) | Macromolecule summary and nucleic acids |
| [LECT11](../LECT11/chemistry/) | Enzymes, glycolysis and respiration |
| [LECT13](../LECT13/chemistry/) | Photosynthesis and signaling |

## Geometry and stereochemistry

Ferrum's Rust document insertion computes the atom coordinates and bond geometry.
RDKit reads hydrogen counts for the native CDML atom labels. Ferrum's typed validator
and CLI renderer produce the drawing. The bounding box includes native glyph paths,
wedge outlines and bond strokes.

Use the Ferrum 26.12 build with complete export checks. Earlier builds could omit
bonds at crowded NH and CH labels. When changing a catalog entry, check the highlighted
atoms against the new atom order. Review sugar projections against their configurations,
including the anomer and bridge positions.

Lecture 13 uses Ferrum's matched phosphoinositide example and the Rust
`coordination_chlorophyll` example. The latter requires Cargo and Ferrum's local macOS
runtime. Its four Mg-N contacts come from Ferrum. The lecture keeps the measured
absorption spectra in their separate source image.
