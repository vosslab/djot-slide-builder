# Slide image replacement checklist

Use when replacing an image. See [pedagogy](PEDAGOGY_GUIDE.md), [SVG](SVG_DIAGRAMS.md), [raster](RASTER_IMAGE_GUIDE.md), and [biochemistry tools](BIOCHEMISTRY_IMAGE_TOOLS.md).

## Decide

1. **Name the task.** Check its prompt, evidence, labels, answer timing, and nearby slides. Use [image counts](../USAGE.md#count-images-and-text-only-slides) for visible coverage.
2. **Inventory placements.** For batch work, record deck, source slide, slot, visibility, role, source, asset, and a content hash. Group matching hashes and distinguish repeats, hidden slides, and announcements. For one-off replacements, record the source and asset without calculating a hash. Optional local snapshots are `output/biochem_image_assessment.{tsv,md,html}`. The [image audit](../USAGE.md#audit-image-shrinkage) matches originals only when ODP and Djot slide order match.
3. **Inspect and rank.** Start with wrong, missing, unreadable, misleading, or failed renders. Check the exact original, handout, course assets, and each repeat. For failed metafile conversions, use source evidence and established artwork. Leave unseen content unchanged until evidence supports a rebuild.
4. **Choose and verify.** Keep, crop, reuse, fix, reconstruct, convert to native text/table/equation, or drop. Preserve evidence, context, source, date, scale, labels, and provenance. Compare original and replacement at placement size. Record changes and review evidence. [LECT08C slides 3-18](../../genetics/LECT08/djot/LECT08_REVIEW.md#lect08c-findings) keep the stronger original because redraws crowded substituent labels. The [LECT04E slide 18](../../biochem/LECT04/djot/lect04e-centrifugation.djot) micropipette must show sample layered over the gradient and retain credit. For drawn SVGs, use `rsvg-convert` and `svg_tools.normalize_svg`, inspect original and composed bounds, preserve proportions, and use `xmlns="http://www.w3.org/2000/svg"` without `ns0:` prefixes. See [SVG normalization](SVG_DIAGRAMS.md#normalize-a-drawn-svg).
5. **Keep the learning sequence.** Preserve solo and peer revision, let students answer before revealing, and check that motion adds needed information. Keep optional trials separate from adopted slides. See the [animation gallery](../ANIMATION_GALLERY.md) and [classroom activity figure recipes](BIOCHEMISTRY_IMAGE_TOOLS.md#classroom-activity-figures). Keep originals and source notes. The manager checks the assembled ODP and affected exports.

## Quick lookup

BPQ means Biology Problems. Read `problems/...` paths from `~/nsh/PROBLEMS/biology-problems/`. Read `illustrations/...` and `svg_tools/...` paths from `~/nsh/svg-creative-tools/`.

A familiar icon identifies an object. A diagram explains a relationship. Source evidence shows what happened. A question asks students to use information.

| Student task | Starting point | Deciding check |
| --- | --- | --- |
| Inspect original evidence | Original microscopy, photo, screenshot, paper, or handout | Inspect the actual source item before replacing it. Preserve evidence, context, labels, and scale that students need. |
| Solve a fixed BPQ | HTML/PGML source, a finished matching figure, or a fixed-seed preview in `~/nsh/PROBLEMS/webwork-pg-renderer/` | Capture the exact variant with prompt, choices, data, and key. Preserve the volume, units, and digits in `problems/laboratory-problems/pipet_size_mc.py`. For DNA size estimation, see `problems/molecular_biology-problems/dna_gel-estimate_size-MC_or_NUM.py`. |
| Interpret electrophoresis | `problems/biochemistry-problems/electrophoresis/two_dimensional_gel_spots.pgml`, `problems/biochemistry-problems/electrophoresis/kaleidoscope_ladder/` | Match the exercise, captured variant, rendered figure, and key. Preserve spots, lanes, and scale. See the [LECT04 electrophoresis adaptation](../../biochem/LECT04/djot/lect04c-electrophoresis.djot) (slides 38 and 98) and [2D gel activity](../../biochem/LECT04/gel_activity.md) as worked paths. A real gel photo shows what happened when students interpret evidence. |
| Read a genetic code | `data/genetic_code.html` | Verify codons and translation. Use a native table for cell comparisons. |
| Explain inheritance or gene mapping | `problems/inheritance-problems/pedigrees/pedigree_lib/svg_output.py`, `problems/inheritance-problems/gene_mapping/tetrad_ordered-centromere_distance.py`, `problems/inheritance-problems/gene_mapping/genemap_art/asci.py`, `problems/dna_profiling-problems/who_father_html.py` | Check relationships, spore order, centromere, crossover, and problem data. The DNA profiling BPQ uses band inheritance to identify a likely father. |
| Identify chromosomes or loci | `problems/inheritance-problems/chromosome_visuals/`, `svg_tools/chromosomes/renderer.py`, `svg_tools/gene_tracks.py` | Confirm ploidy, orientation, homologs, and loci. Distinguish model from evidence. |
| Teach a biotech method or readout | `biotech/LECT04/djot/assets/lect04c-talking_points_set_3/`, `svg_tools/binding.py`, `illustrations/biotech/proteomics/western_detection.py` | For Western and ELISA examples, keep steps, controls, antibody/antigen/enzyme tags, and readout appropriate to the method. |
| Show genetics | `illustrations/genetics/`, `svg_tools/phenotypes.py` | Use `phenotypes.py` for schematic seeds and flowers. Check karyotypes, meiosis stages, chromosome relationships, and tree/pedigree data against the teaching claim. |
| Show enzyme fit | `illustrations/biochem/enzyme_fit/build.py` | Check enzyme and substrate shapes, binding state, and labels against the claim. |
| Show cells, organelles, or signaling | `svg_tools/cells.py`, `svg_tools/organelles/`, `svg_tools/signaling.py` | Check compartments, states, boundaries, and causal links against the claim. |
| Draw a molecule, reaction, or sugar | Ferrum Chemical Forge (see [tool guide](BIOCHEMISTRY_IMAGE_TOOLS.md)) | Use Ferrum for Fischer and Haworth sugar projections. Verify structures, atom balance, charge, stereochemistry, and reaction meaning. |
| Show protein structure or motion | Goodsell/PDB renderer, protein-structure-animator | Check assembly and what the view or motion represents. Keep a static first frame in PDF. |
| Interpret a plot or statistical result | `problems/biostatistics-problems/boxplot_from_summary.py`, `svg_tools/plots.py` (Matplotlib), or `~/nsh/xmgrace/` for an existing Grace AGR or XY dataset | Trace values to data. Retain units, axes, groups, sample size, and uncertainty. Use source code as a recipe for a finished figure. |
| Match a statistics exercise | `~/nsh/SLIDES/biostats-tutorial-builder/` for its workbook and data | Keep the exercise data and interpretation aligned. Retain Matplotlib and BPQ plots when they fit the exercise. |
| Link to an activity | `~/nsh/qr-code-generator/` | Decode the final export to verify its destination and retain a readable URL. |
| Document software or protocol state | A current window from `~/nsh/easy-screenshot/` or an authored lab step from `~/nsh/TYPESCRIPT/virtual-lab-protocol-simulation/` | Preserve the exact state and keep private material local. |
| Build or critique a concept map | BIOL301 Concept Map Maker at `~/nsh/TYPESCRIPT/concept-map-maker`, rebuild via [USAGE](../USAGE.md#rebuild-biol-301-concept-maps) | Use the course CSV or real student map. Keep links and linking phrases legible and attribution clear. |
| Recognize lab apparatus | `OTHER_REPOS/bioicons/static/icons/cc-by-3.0/`, then `Chemistry/Servier/` or `Lab_apparatus/Servier/` | A Servier pipette icon identifies equipment. The BPQ tests its setting. A real photo captures what happened. Crop and normalize the icon, preserve proportions, and credit Servier Medical Art via Bioicons, CC BY 3.0, with changes noted. See the [genetics illustration guide](GENETICS_ILLUSTRATION_GUIDE.md). |
| Cue scientific concepts or software | Other Bioicons, with each license in `OTHER_REPOS/bioicons/static/icons/icons.json` (for example, Ken Dill's funnel). Use Font Awesome via `svg_tools/icons.py` and `assets/fontawesome_free/`, plus `OTHER_REPOS/scienceicons/` for ORCID/Jupyter | Check the per-asset Bioicons credit/license. Use Font Awesome for general icons. Keep one visual family per set. |
| Reuse course or date-specific material | `evergreen/`, `shared/`, and the relevant deck assets | Keep evergreen course material distinct from shared or dated weather, podcast, and event material. Preserve date and source when they affect the claim. |
| Replace decoration | Native Djot text, table, equation, or a small consistent icon | Remove it when it carries no meaning or task cue. |

## Review the placed figure

- [ ] Djot carries editable text. Use LaTeX/MathJax for equations and native tables for compared
      values. In ODP, keep authored slide text editable above transparent objects and slide objects
      movable; labels integral to a figure can remain in its image.
- [ ] Evidence, data, source, date, labels, orientation, units, and credit remain correct and traceable. Follow [classroom fair-use handling](../CLASSROOM_SLIDE_FAIR_USE.md).
- [ ] The crop and viewport retain meaningful content. The [image-audit command](../USAGE.md#audit-image-shrinkage) compares identical artwork only when source ODP and Djot slide order match. Inspect transformed or moved figures manually.
- [ ] Check that the opening ODP view hides the answer and the click reveals it. A static PDF can show the answer immediately. Use separate question and solution pages if a PDF must preserve the pause. Aim for under 1 MiB where practical. Motion may exceed the goal.
- [ ] Review ODP and PDF when crop, SVG rendering, labels, colors, or reveals could change. Run all LibreOffice-capable commands, including `soffice`, through repository scripts with `sandbox_permissions="require_escalated"`.

For migration from an existing ODP, see the [slide conversion checklist](../SLIDE_CONVERSION_CHECKLIST.md). Record detailed asset provenance in [slide development notes](AUTHORING_GUIDE.md#slide-development-notes).
