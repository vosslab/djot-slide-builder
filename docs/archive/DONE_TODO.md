# Completed TODO and roadmap items

Archived on 2026-11-14 from [TODO.md](../TODO.md), [ROADMAP.md](../ROADMAP.md), and
[SVG_TOOL_ROADMAP.md](https://github.com/vosslab/svg-creative-tools/blob/main/docs/SVG_TOOL_ROADMAP.md). This preserves the completed work and its
original evidence boundaries. Open tasks remain in those active documents.

## Completed TODO items

- [x] Publish one normative syntax reference for the supported Djot presentation surface.
- [x] Route canonical `.djot` source through the native export pipeline.
- [x] Generate and one-time accept the eight-deck Djot corpus on short layout names, including
  strict validation, bounded-region review, asset integrity, and independent private regeneration.
- [x] Run the native-layout Djot E2E through editable ODP and LibreOffice-derived PDF.
- [x] Complete one-time native acceptance, then remove its disposable runners after proof: strict
  lint, `build_slides.sh genetics`, two explicit native E2Es, and eight sequential matching
  ODP/PDF exports with editable text/direct images and the Lecture 02e native table.
- [x] Build the bounded ODF/SMIL reveal model; the dated
  [wp_a1_animation_fidelity.md](wp_a1_animation_fidelity.md) records the
  earlier OOXML design context.
- [x] Record native ODP package semantics, headless LibreOffice open/save preservation, and
  ODP-derived PDF final-state evidence.
- [x] Document authoring through [slide-specs/DJOT_SLIDE_SYNTAX.md](../slide-specs/DJOT_SLIDE_SYNTAX.md),
  [USAGE.md](../USAGE.md), and [COOKBOOK.md](../COOKBOOK.md).
- [x] Keep Biotechnology source folders inside their lecture folders and delete obsolete duplicates.
- [x] Keep copyrighted assets local and ignored while validating their real paths with Djot lint.
- [x] Split large import and measurement modules into cohesive responsibilities.
- [x] Keep one canonical Djot source for each maintained deck.
- [x] Keep slide geometry in the layout registry rather than infer it from source order or images.
- [x] Keep source-only lint separate from native E2E and attended visual checks.
- [x] Use explicit layout directives and native Djot blocks for normal slide structure.
- [x] Keep permanent pytest fast, deterministic, offline, and behavior-focused; record corpus,
  rendering, and attended Office checks as one-time acceptance evidence.
- [x] Clear completed items from the active TODO and roadmap files into this archive.

## Native presentation implementation

The implementation and headless acceptance below are historical results. Attended Impress
playback and the remaining formatter/editor compatibility lanes stay open in
[ROADMAP.md](../ROADMAP.md).

### Current milestones

| M | Title | Status | Evidence boundary |
| --- | --- | --- | --- |
| M1 | IR and catalog | Complete | Presentation-neutral nodes and registry-derived grammar |
| M2 | Djot parser | Complete | `.djot` source parses to named cells with source locations |
| M3 | Short layouts and multiple choice | Complete | Canonical names and slot contracts, no aliases |
| M4 | Djot export | Complete | `.djot` is the only admitted deck source suffix |
| M5 | Animation backend | Implementation complete; attended gate open | Bounded ODF/SMIL writer; structural and headless ODP/PDF evidence passed |
| M6 | Linter and corpus | Complete | Strict lint and one-time eight-deck corpus/reproducibility acceptance |
| M7 | Verification and close-out | Complete | Permanent and native acceptance passed; attended animation observation remains separate |

### Completed implementation and historical acceptance

- [slide-specs/DJOT_SLIDE_SYNTAX.md](../slide-specs/DJOT_SLIDE_SYNTAX.md) defines the completed source language, layout,
  content, and reveal contract. The layout registry implements its canonical names and slots.
- Authored `@notes` sections parse into speaker-note records and export to native ODP notes.
  Includes preserve physical source locations and support shared repository assets.
- Djot source lint checks local assets and hyperlinks independently of Git tracking and private
  course URL configuration. Builds resolve configured course URLs before export.
- Import and measurement responsibilities use the focused modules documented in
  [CODE_ARCHITECTURE.md](../CODE_ARCHITECTURE.md); their line-limit advisories are resolved.
- M5's bounded adapters support object APPEAR/FADE and paragraph APPEAR on click. Permanent
  structural tests and parser contract tests passed; a LibreOffice ODP round trip retained native
  layouts and editable objects, and PDF export retained the final state.
- The current native-layout evidence covers the 15-layout catalog: twelve LibreOffice identities
  plus the project-owned `multiple-choice`, `gallery`, and `big-image` layouts. It establishes editable native
  ODP, a LibreOffice ODP open/save round trip, and ODP-derived PDF; LibreOffice normalizes an empty
  blank page's saved reference to its title-slide definition while preserving the empty page.
- The native-only all-eight imported-corpus acceptance passed: 378 source slides, 336 visible slides,
  42 hidden slides, 150 reachable genuine source-image assets, 72 native normalization relations,
  113 review slides, and 185 image occurrences. No rendered source-slide or composite substitute
  remains.
- One-time native acceptance passed: strict lint covered 8 decks, 336 visible slides, and 185 image
  occurrences; `build_slides.sh genetics`, the Djot native-layout E2E, and eight sequential matching
  ODP/PDF exports passed. Text and direct images remained editable, and Lecture 02e retained its
  native table.

### Completed layout extension

- [x] Build a reusable `subsection` divider layout for topic transitions within a chapter. Keep the
  full-page `section` layout for chapter transitions so, for example, Chapter 4 is visibly more
  prominent than Topic 10 within that chapter.

### Verification lanes

| Lane | Permanent status | What it proves |
| --- | --- | --- |
| Fast pytest | Permanent, offline | Parser, grammar, layout, suffix, and source diagnostics |
| Strict Jotdown and source lint | One-time/source acceptance | Raw-Djot syntax and project slide semantics |
| Native E2E | Passed explicit E2E | Editable native ODP, ODP round trip, and ODP-derived PDF |
| Imported corpus review | Passed one-time acceptance | Regenerated corpus, provenance, asset integrity, and reproducibility |
| Native all-format output | Passed one-time acceptance | Editable ODP and PDF artifacts for every regenerated deck |
| LibreOffice ODP round trip | Passed explicit E2E | Nonblank built-in identities, editable ODP objects, and PDF final state |

## Original SVG survey and priorities

The following is the dated 2026-11-13 survey, preserved as written. Its proposed cells,
flowchart, gene-track, font, and later binding/phenotype work has since shipped in the
[SVG_TOOLKIT.md](https://github.com/vosslab/svg-creative-tools/blob/main/docs/SVG_TOOLKIT.md). Words such as "future" below describe that original
survey, not the current backlog. Inventory counts and paths are a historical snapshot.
Delivery evidence is recorded in [SVG_TOOLKIT_IMPLEMENTATION_REPORT.md](../SVG_TOOLKIT_IMPLEMENTATION_REPORT.md)
and [SVG_AESTHETIC_UPGRADE_REPORT.md](../SVG_AESTHETIC_UPGRADE_REPORT.md).

### Reusable SVG drawing-tool roadmap

This dated roadmap records the 2026-11-13 SVG inventory and its original priorities. The
implemented toolkit is documented in the [capability catalogue](https://github.com/vosslab/svg-creative-tools/blob/main/docs/SVG_TOOLKIT.md),
[cookbook](https://github.com/vosslab/svg-creative-tools/blob/main/docs/SVG_TOOLKIT_COOKBOOK.md), and [gallery](../slide-specs/illustration_examples/svg_toolkit/index.webp).
The inventory is a historical baseline, not a current resurvey of later files or `OTHER_REPOS`.

![Existing cell and workflow illustrations and an existing gene-track demonstration](../slide-specs/illustration_examples/svg_tool_candidates.webp)

The overview shows existing material, not output from proposed tools. Reading left to right,
top to bottom:

1. [Mitosis: interphase and prophase](../../genetics/LECT06/djot/assets/lect06b-intro_cells/mitosis_interphase_prophase.drawn.svg), whole source.
2. [Tay-Sachs lysosome comparison](../../genetics/LECT14/djot/assets/lect14c-hardy_weinberg_1/tay_sachs_lysosome_comparison.drawn.svg), detail cropped from rendered coordinates (0, 0) to (1200, 560); the source remains whole.
3. [Array comparison workflow](../../genetics/LECT12/djot/assets/lect12d-chromo_alter_1-deletions/array_comparison_workflow.drawn.svg), whole source.
4. Existing [gene-track helper](https://github.com/vosslab/svg-creative-tools/blob/main/svg_tools/gene_tracks.py) demonstration: segments
   `('1', '#8056A5', 60)`, `('2', '#25877F', 100)`, `('3', '#D6A62E', 80)`;
   separated introns `(40, 80)`, width 600, height 60; joined introns `(0, 0)`, width 400,
   height 60. Exon widths remain the same. This is not an operon demonstration.

The first three figures are referenced by
[lect06b-intro_cells.djot](../../genetics/LECT06/djot/lect06b-intro_cells.djot),
[lect14c_hardy_weinberg_1_part_01.djot](../../genetics/LECT14/djot/lect14c_hardy_weinberg_1_part_01.djot),
and [lect12c_deletion_mechanisms.djot](../../genetics/LECT12/djot/lect12c_deletion_mechanisms.djot),
respectively. The overview is an index; fine print in the full figures may not be readable there.

#### Inventory: what exists

The [filterable inventory](../active_plans/reports/svg_inventory_2026_11_13.csv) records every
SVG path found on 2026-11-13, including coursework, documentation, archives, development,
temporary files, and Biotechnology LECT11. Inclusion does not change ownership or permission to
edit a file. It contains 1,039 paths, 1,011 unique content hashes, and 28 duplicate paths in
25 hash groups. Counts in each category are paths and distinct hashes within that category;
hashes can occur in more than one scope. There are 882 vector, 126 mixed, and 31 raster-wrapper
paths; 157 paths contain embedded images. A wrapper is catalogued but is not necessarily
editable vector artwork.

Categories describe subject matter, not priority, artistic acceptance, rights, or live use.
The table summarizes recurring subject or visual parts; consult the CSV for individual paths,
confirmed object tags, and review basis. Archived and temporary examples are historical
references, while a literal Djot or Markdown `source_consumers` reference alone does not prove
a current compiled slide uses the asset.

| Inventory category | Paths | Unique hashes | Recurring parts and coverage or opportunity |
| --- | ---: | ---: | --- |
| Administrative and branding icons | 3 | 3 | Labels and symbols; use existing assets. |
| Biochemistry and molecular structure | 34 | 32 | Molecules, antibodies, membranes and enzymes; BPQ covers several motifs; antibody parts merit later examination. |
| Cell structure and division | 49 | 49 | Cells, nuclei and division; fixed figures suggest reusable cell parts. |
| Chromosome and cytogenetics | 249 | 245 | Chromosomes, chromatids, bands and intervals; local chromosome helper covers much of the geometry. |
| DNA, RNA and gene structure | 43 | 41 | Gene tracks, exons, introns and constructs; extend the local track helper. |
| Gene mapping and recombination | 135 | 135 | Maps, recombination, asci and tetrads; existing mapping and tetrad work supplies related parts. |
| Genetic cross and probability | 87 | 85 | Punnett squares, allele tokens and branching; BPQ already covers crosses; general flow parts are separate. |
| Inheritance and pedigree | 38 | 38 | Pedigree symbols and relationships; BPQ pedigree layout and SVG output already exist. |
| Instructional text and annotation | 80 | 71 | Text, boxes, arrows and workflow nodes; simple composable flow parts may help. |
| Laboratory methods and equipment | 67 | 65 | Wells, apparatus, samples and workflows; Virtual Lab supplies labware artwork and BPQ covers gels. |
| Organism and phenotype | 22 | 21 | Plants, animals and phenotype details; BPQ has phenotype artwork; selected plant parts may merit later work. |
| Phylogenetics and trees | 103 | 103 | Branching trees and labels; BPQ has phylogenetic tree rendering. |
| Population genetics and evolution | 79 | 75 | Alleles, organism and population tokens, plots; selected tokens may merit later examination. |
| Statistics and data visualization | 50 | 48 | Tables, graphs, distributions and comparisons; existing BPQ statistics renderers cover related needs. |

The content audit used four partitions and assigned each path a review basis: 85 visual renders,
427 XML geometry and text reviews, and 527 source-context classifications. The last is not a
visual review. The CSV has zero parse errors and no unresolved category labels, but that does
not mean every label or artwork has received visual acceptance. Confirmed visible-object tags
appear on 418 paths: these are lower bounds from the reviewed subset, not complete object
counts. Keyword mentions are separate and must not be counted as visible objects. Duplicate
classifications or tags may inherit evidence from identical content, without implying that every
copy was rendered. Five blank imports noted during review are converter artifacts, not evidence
for a new tool. No repair is proposed here.

#### Recommended drawing parts

##### 1. Cells and cell structures

Start with a cell outline, nucleus and nucleolus, and selected organelle glyphs grounded in real
teaching illustrations. The mitosis and lysosome sources above show different combinations of
cells, nuclei and subcellular structures. Let the authored recipe choose the parts, sizes,
positions and labels. Preserve the particular structure being taught; the goal is useful
schematic components, not a biological simulation or a generic engine for every anatomy.
Compare rendered results to the source examples at slide size before expanding the vocabulary.

##### 2. Basic flowchart parts

The array comparison above and other catalogued workflows show boxes, arrows and branches.
Start with explicitly placed process boxes, decision shapes, arrows and branch labels. Authors
supply the placement and scientific relationships. Automatic graph layout is not promised.
Do not import an entire slide converter or browser scene engine to draw a few parts.

##### 3. Extend DNA gene tracks

[gene_tracks.py](https://github.com/vosslab/svg-creative-tools/blob/main/svg_tools/gene_tracks.py) already provides exon blocks and intron spans,
including zero gaps, with width, height and returned exon offsets. Extend this existing helper
rather than create a parallel DNA tool. Future oriented features, promoter and operator
landmarks, and composition of an operon from supplied parts address the unmet teaching target.
Biological order, direction and labels remain in the recipe. The archive includes
[phy_e_enhancer_losses.drawn.svg](genetics_gene_tree_svg/artwork/phy_e_enhancer_losses.drawn.svg),
historical artwork rather than a current tool. No native operon component was confirmed in
the inspected sources; validate a future extension against a concrete teaching example.

##### Later candidates

The inventory includes antibodies, flowers, seeds, population tokens and molecular assemblies.
Examine small reusable parts only after the three priorities, and first check the existing
coverage below. These are observations to investigate, not commitments to build complete
scene engines. Coverage in another format still counts as coverage; an SVG adapter alone is
not a new subject gap.

#### Reuse before building

Local [chromosomes.py](https://github.com/vosslab/svg-creative-tools/blob/main/svg_tools/chromosomes.py), [gene_tracks.py](https://github.com/vosslab/svg-creative-tools/blob/main/svg_tools/gene_tracks.py),
and `project`, `cuboid`, and `cylinder` in [drawing.py](https://github.com/vosslab/svg-creative-tools/blob/main/svg_tools/drawing.py) provide existing
building blocks. [render_tetrad_tables.py](https://github.com/vosslab/svg-creative-tools/blob/main/illustrations/genetics/tetrads/render_tetrad_tables.py)
reuses BPQ tetrad work. Paths below are relative to the `biology-problems` repository (BPQ).

| Subject | Existing BPQ work |
| --- | --- |
| Pedigrees | `problems/inheritance-problems/pedigrees/pedigree_lib/svg_output.py` and `layout.py`: SVG and layout. |
| Gels | `problems/dna_profiling-problems/gellib.py`: HTML and Pillow. |
| Punnett squares | `problems/inheritance-problems/punnett_choice.py`. |
| Restriction maps | `problems/molecular_biology-problems/restriction_enzymes/dna_render_lib.py`. |
| Tetrads and asci | `problems/inheritance-problems/gene_mapping/genemap_art/asci.py`. |
| Trees and phenotype | `problems/inheritance-problems/phylogenetic_trees/treelib/` and `problems/inheritance-problems/gene_mapping/genemap_art/phenotype_art.py`. |
| Membranes | `problems/biochemistry-problems/membranes/` PGML and SVG motifs; `tools/sync_membrane_svgs.py`. |
| Enzyme simulation | `problems/biochemistry-problems/enzymes/enzyme_simulation.pgml`: canvas illustrations. |
| Sequences and chemical structures | `problems/molecular_biology-problems/seqlib.py` and `problems/biochemistry-problems/PUBCHEM/`: sequence HTML and chemical depiction. |
| Statistics | `problems/biostatistics-problems/` boxplots, `problems/chi_square/` HTML, and enzyme plots using PG graphing. |

The separate `virtual-lab-protocol-simulation` repository has equipment artwork under
`assets/equipment/{static,binary_state,multi_state,variable_volume}/`, including tubes,
pipettes, plates, racks, microscope, centrifuge, incubator, flasks and electrophoresis equipment.
Reuse suitable asset geometry or artwork, not the whole Solid browser runtime in
`src/scene_runtime/renderer/`. Check `assets/equipment/SOURCES.md` and
`docs/THIRD_PARTY_ASSETS.md` there for each asset's provenance and attribution; sources include
CC BY 3.0, CC BY 4.0, CC0 and repository-authored work. Its cell observation panels are not a
general organelle library. No flowchart, exon/intron/operon or general organelle counterpart was
found in the inspected Virtual Lab source; unlabelled static assets were not exhaustively reviewed.
These cross-repository references do not add runtime dependencies.

#### Design and review boundaries

Keep SVG fragments editable and compose them in authored recipes. Titles and captions stay native
in Djot; figure-specific scientific relationships and labels remain the author's responsibility.
Reference illustrations may retain legacy fonts. For future normal text use Atkinson Hyperlegible
Next, and use the Mono role for aligned sequences as needed. The current `drawing.text` Arial
default is a future fix, not a change here. Follow [COLOR_GUIDE.md](../slide-specs/COLOR_GUIDE.md):
keep semantic color meanings stable independently of course hue. No theme framework is proposed.
Review future output at its intended slide size; this inventory is not classroom, license, or
complete visual-quality validation.
