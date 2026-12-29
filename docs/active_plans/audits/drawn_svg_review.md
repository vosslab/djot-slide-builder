# Drawn SVG review

Independent agents gave all 1,529 drawn SVGs two labeled visual reviews and a cue-free
reading. The audit covers 225 figures in Biochemistry and 1,304 in BIOL 301. The review
table identifies the source version behind each observation and records the repairs.

[drawn_svg_review.tsv](drawn_svg_review.tsv),
[SCIENTIFIC_ILLUSTRATION_STANDARD.md](../../slide-specs/SCIENTIFIC_ILLUSTRATION_STANDARD.md)

## Coverage and method

The original review flagged 502 figures. After edits, the second labeled pass raised 138
concerns. Follow-up reviewers passed 310 drawings and referred 28 for further work. Their
338 checks included all 138 concerns. Later passes rechecked changes in the drawing and
on the slide, including small labels, contrast, cues, and reveals. The most recent
recorded pass came from a later proof for 580 drawings, the follow-up for 171, and
the second review for 778. Every drawing has a current cue-free reading.

Labeled proofs used the smallest and largest distinct visible placements on their slide
backgrounds. Figures without a measured placement received 600-pixel standalone previews.
Cue-free reviewers recorded the subject, pose, action, or relationship they could see before
reading the brief. Text drawn as paths sometimes stayed visible. Other formula-heavy
figures lost most of their marks when the text was masked. The artwork, labels, and verified
structures together establish chemical identity.

The table has one row per path and counts visible, hidden, and Markdown uses separately.
Each `*_preview_sha256` value hashes the SVG source bytes used to generate that preview.
Repeated proofs carry forward when the source and geometry still match. The TSV records
current placement counts. Preview images and historical rectangle comparisons were
generated in the disposable local `_temp/art/` workspace. The comparison gallery aligns
original and current artwork. Its librsvg comparison uses CoreText on macOS and measures RGBA pixels and
dimensions at up to 1,000 by 700 pixels. Of 1,274 changed SVGs, 1,120 render differently
and 154 render the same as their originals. The other 255 match their original bytes.

## Illustration and slide changes

- **Resting and running bear.** A low resting pose, spread paws, and open space under
  the running bear distinguish the actions. After a reader found one muzzle doglike,
  three independent first-exposure readers recognized both poses and preferred the two
  shorter profiles. The selected drawing has a blunter muzzle and fuller cheek. The
  enlarged hindlimb detail and its alt text show the cell boundary. Students predict the
  direction and amount of heat transfer during recovery.
  [bear_energy.drawn.svg](../../../biol301/LECT10/djot/assets/lect10b-energy/bear_energy.drawn.svg)

  ![Two simple bear silhouettes become distinct resting and bounding poses. A leader links the running bear to a striped hindlimb muscle cell.](drawn_svg_review_evidence/bear-comparison.webp)

- **Recognizable forms.** Two archived frameshift illustrations now use a side-profile
  rubber duck. Two reviewers named the toy without a prompt. In the membrane lesson
  on BIOL 301 09B slide 41, two solid, complementary proteins show how neighboring
  cells join. The diagram follows the lesson on membrane channels.
  [chair-frame.drawn.svg](../../../biol301/LECT22/djot/assets/lect22d-translation_5-mutations/chair-frame.drawn.svg),
  [mut22-chair-frame.drawn.svg](../../../biol301/LECT22/djot/assets/lect22d-translation_5-mutations/mut22-chair-frame.drawn.svg),
  [lect09b-membranes_1.djot](../../../biol301/LECT09/djot/lect09b-membranes_1.djot)
- **Stable nuclides.** The proton-neutron chart plots 250 evaluated stable ground-state
  nuclides from NUBASE2026. Mass-number guides have direct labels. Argon-40 and calcium-40
  share one mass guide while the lead isotopes share a proton count. The preceding
  classification chart uses large isotope names and circle and diamond marks that are
  distinct in grayscale.
  [nuclide-stability-guide.drawn.svg](../../../biol301/LECT02/djot/assets/lect02b-ch02-elements/nuclide-stability-guide.drawn.svg),
  [NUBASE2026](https://doi.org/10.1088/1674-1137/aebced)
- **Molecular structures.** Ferrum now draws phosphatidylcholine with both tails in a
  single projection. Students can trace the ester linkages and find the highlighted cis
  bond. The adjacent OpenStax schematic grew from about 205 to 371 pixels wide. A separate
  Fischer quiz and feedback pair grew from 90 to 140 pixels wide, bringing its hydroxyl
  letters into the size range of nearby choices.
  [lipids.py](../../../biol301/LECT04/chemistry/lipids.py),
  [lect04d-lipid.djot](../../../biol301/LECT04/djot/lect04d-lipid.djot),
  [glucose-fischer.drawn.svg](../../../biol301/LECT05/djot/assets/lect05d-chap5_summary/glucose-fischer.drawn.svg)
- **Kinase activation.** Inactive PKA shows two empty cAMP pockets on each regulatory
  subunit. After binding, each pocket holds a cAMP molecule and the two catalytic subunits
  have separated from the regulatory pair. The editable slide text names the inactive
  complex as R<sub>2</sub>C<sub>2</sub>.
  [lect07xd-irrev_inhib.djot](../../../biochem/LECT07/djot/lect07xd-irrev_inhib.djot)
- **Enzyme cycle.** On Biochemistry 06C slides 26 and 28 the schematic shows one
  joined substrate in E+S and ES and two product pieces in EP and E+P. On slide 28
  the red reveal marks EP as omitted from the rate model.
  [lect06c-mm_equation.djot](../../../biochem/LECT06/djot/lect06c-mm_equation.djot)
- **Ribosomes and ER.** Goodsell Oxillustrate views of deposited bacterial and human
  assemblies give comparable silhouettes with labeled subunits and a shared 50-angstrom
  scale bar. On a separate organelle lesson, two equally wide ER micrographs flank the
  corresponding halves of the schematic on 06D slide 48. The cue "Find curved Golgi stacks
  below RER" directs students by shape. The original lowercase `g` markers remain small
  in the supplied micrograph. The answer on slide 50 outlines the Golgi region and both markers.
  [subunit22-ribosome-pair.drawn.svg](../../../biol301/LECT22/djot/assets/lect22b-translation_3-ribosomes/subunit22-ribosome-pair.drawn.svg),
  [PDB 6QNR](https://www.rcsb.org/structure/6QNR), [PDB 8QOI](https://www.rcsb.org/structure/8QOI),
  [lect06d-cells_3-organelles.djot](../../../biol301/LECT06/djot/lect06d-cells_3-organelles.djot)
- **Cell death.** The redrawn apoptosis sequence replaces similar-looking nuclear marks with
  dispersed strands in the first cell and compact peripheral masses in the blebbing
  cell. Dark fragments recur inside membrane-bound apoptotic bodies. In the companion
  necrosis sequence, three distinct parcels remain within the intact membrane through
  swelling. The rupture panel shows one still inside, one at the tear and one outside.
  [apoptosis-stages.drawn.svg](../../../biol301/LECT16/djot/assets/lect16b-cell_comm_5-cell_death/apoptosis-stages.drawn.svg),
  [necrosis-morphology.drawn.svg](../../../biol301/LECT16/djot/assets/lect16b-cell_comm_5-cell_death/necrosis-morphology.drawn.svg)
- **Arrows and labels.** A smaller water-formation arrowhead leaves the reaction partners
  prominent. Moving the light arrows ahead of their junctions shows direction even in
  grayscale. In a ribosome drawing, the water label clears its arrow while the tip still
  points to the ester bond.
  [water-count.drawn.svg](../../../biol301/LECT02/djot/assets/lect02b-ch02-elements/water-count.drawn.svg),
  [transmittance-method.drawn.svg](../../../biol301/LECT13/djot/assets/lect13c-photo2-light/transmittance-method.drawn.svg),
  [tr22-hydrolysis-at-p.drawn.svg](../../../biol301/LECT22/djot/assets/lect22c-translation_4-stages/tr22-hydrolysis-at-p.drawn.svg)
- **Question and feedback.** BIOL 301 14B slide 6 identifies the earlier choice, presents
  the prediction about absent photosystem II on the first click, and reveals the explanation
  on the second. The question on slide 5 names the linear and cyclic paths. In Biochemistry
  03B slide 37 the histidine comparison names four pH ranges. The two alanine slides
  associate pK<sub>a</sub> 9.69 with the NH<sub>3</sub><sup>+</sup>/NH<sub>2</sub> pair
  and direct the proton-addition cue to NH<sub>2</sub>.
  Biochemistry 05C gives -7.27 kJ/mol on slide 49. Slide 52 gives the standard transformed
  free-energy change of +7.53 kJ/mol for DHAP to GAP and asks for the value at the stated
  concentrations. The worked answer on slide 53 gives +4.93 kJ/mol.
  [lect14b-photo4-electron_flow.djot](../../../biol301/LECT14/djot/lect14b-photo4-electron_flow.djot),
  [lect03b-ch3-amino_acid_ions.djot](../../../biochem/LECT03/djot/lect03b-ch3-amino_acid_ions.djot),
  [OpenStax amino acid equilibria](https://openstax.org/books/organic-chemistry/pages/26-2-amino-acids-and-the-henderson-hasselbalch-equation-isoelectric-points),
  [lect05c-thermo.djot](../../../biochem/LECT05/djot/lect05c-thermo.djot)
- **Sugar cyclization.** Colored rectangles crossed bonds and crowded the original worksheet.
  The redraw gives each group and response field its own outline in the sugar chain and ring.
  Two related worksheets ask where C6 or C1 lies relative to its neighbor and leave all 18
  response fields blank between them.
  [worksheet_98.drawn.svg](../../../biochem/LECT08/djot/assets/lect08b-carbs_1-monosaccharides/worksheet_98.drawn.svg),
  [worksheet_97.drawn.svg](../../../biochem/LECT08/djot/assets/lect08b-carbs_1-monosaccharides/worksheet_97.drawn.svg),
  [worksheet_103.drawn.svg](../../../biochem/LECT08/djot/assets/lect08b-carbs_1-monosaccharides/worksheet_103.drawn.svg)

  ![Original worksheet highlights cross bonds and crowd answer boxes. The revised chain and ring have separate outlines for groups and blank fields.](drawn_svg_review_evidence/worksheet-comparison.webp)

Two drawings needed the surrounding lesson to resolve a review concern. The 04D tripalmitin
overview shows the three tails and locates the ester region. Students trace the three
new links in the adjacent enlargement, where the bonds are 41 pixels long. In BIOL 301
13B slide 13, the carbon-fixing enzyme label inside the lumen represents a student's
proposal. The answer has students move it across the thylakoid membrane to the stroma.
[tripalmitin-condensation-model.drawn.svg](../../../biol301/LECT04/djot/assets/lect04d-lipid/tripalmitin-condensation-model.drawn.svg),
[lect13b-photo1-intro.djot](../../../biol301/LECT13/djot/lect13b-photo1-intro.djot)

Alt text identifies useful clues, including positions in gel exercises and wedges in
stereochemistry. The ketose question and hint now share the verified &beta;-D-tagatopyranose
structure. The 21-gene assay schematic traces a tissue sample through an illustrative
gene-expression profile to a risk report. Across both offline practice templates, 17 embedded placements
received updates from 15 drawings. The original boat-conformation raster remains as choice C on
08B slides 12-14, where its details are small in the proof.
[immun23-assay.drawn.svg](../../../biol301/LECT23/djot/assets/lect23e-cancer_4_treatment/immun23-assay.drawn.svg),
[lect08b-carbs_1-monosaccharides.djot](../../../biochem/LECT08/djot/lect08b-carbs_1-monosaccharides.djot),
[visual_checks.html.in](../../../biol301/practice/visual_checks.html.in),
[lecture_questions.html.in](../../../biol301/practice/lecture_questions.html.in)

The animal redraws use major masses and gaps between forms from Mariko Higaki's
*Observational Sketching* and emphasize foreground contours following *A Handbook of
Biological Illustration*. *Preparing Scientific Illustrations* informed the reduction checks
and outlining of the pale light beam so its path survives at slide size.

The biotechnology patent diagram shows the shoot and primary root emerging from a split
seed coat beside a patent document with a matching specimen drawing. The archived
tobacco illustration now joins the left bud to its branch. Wendy Hollender's *The Joy of
Botanical Drawing* informed the leaf veins, turns, and foreshortened trumpet flowers.
[field20-086.drawn.svg](../../../biol301/LECT20/djot/assets/lect20b-gmo/field20-086.drawn.svg),
[code21-36-tobacco.drawn.svg](../../../biol301/LECT21/djot/assets/lect21b-translation_1-genetic_code/code21-36-tobacco.drawn.svg)

Native Ferrum redraws distinguish the two substituents in the peptide exercise and show
both C-H bonds and the C=O bond in formaldehyde. The enlarged ubiquitin labels follow
the attachment sites from left to right in both the protein pair and the capped Ferrum
bond detail. Both residue labels grew from 9.45 to 18.8 points in the rendered PDF.
The companion caption identifies the animation's gold tail as ending at Gly76.
The L-idose and L-arabinose
Haworth choices use the same unnumbered format as their neighbors. Numbered diagrams are
available for instruction. The six choices on Biochemistry 08B slide 51 grew from 165 to
203 pixels tall to match the answer slide. The 08C slide 36 options use darker D and E labels.
BIOL 301 05D slide 19 asks students to mark a structural clue for each choice when
classifying glucose and lipid drawings that use different conventions. Stronger bonds
in choice E's overview make its three tails easier to trace. The receptor-binding exercise
shows separate inner lines on all three ring double bonds.
[lect05b-enzymes.djot](../../../biochem/LECT05/djot/lect05b-enzymes.djot),
[lect06e-inhbitors.djot](../../../biochem/LECT06/djot/lect06e-inhbitors.djot),
[lect05d-chap5_summary.djot](../../../biol301/LECT05/djot/lect05d-chap5_summary.djot),
[lect15c-cell_comm_2-reception.djot](../../../biol301/LECT15/djot/lect15c-cell_comm_2-reception.djot),
[lect25b-post-translation.djot](../../../biol301/LECT25/djot/lect25b-post-translation.djot)

## Recipes and credits

The full Biochemistry toolkit replay ran 25 static entry points across 23 recipe families
twice. All 82 installed targets matched rendered pixels at 95 native placements and
additional preview sizes under CoreText and two Fontconfig configurations. Fifty-seven
matched the installed SVG bytes. In BIOL 301, two runs of 20 static toolkit entry points
each produced 126 SVGs. All 60 toolkit-authored drawn SVGs in the audit matched the
installed bytes. Those drawings account for 58 slide placements.

Ferrum 26.12.0 supplied verified native chemistry. Independent replay matched native
groups in 28 SVGs and reproduced the rendered output of 15 Lecture 15 figures, including
the repaired cross-lecture recipes. Three similarly named toolkit outputs correspond to
course drawings made by the native Ferrum recipes. The replay records 63 ordinary
`.svg` outputs and independent archive variants separately. The course evidence ledger
records component credits, NUBASE data selection, and the deposited assemblies and
settings for the Goodsell comparison.
[chemistry/README.md](../../../biol301/chemistry/README.md),
[artwork_evidence.tsv](../../../biol301/artwork_evidence.tsv),
[LECT06 development notes](../../../biochem/LECT06/djot/SLIDE_DEVELOPMENT_NOTES.md),
[LECT07 development notes](../../../biochem/LECT07/djot/SLIDE_DEVELOPMENT_NOTES.md),
[LECT08 development notes](../../../biochem/LECT08/djot/SLIDE_DEVELOPMENT_NOTES.md),
[LECT15 development notes](../../../biol301/LECT15/djot/SLIDE_DEVELOPMENT_NOTES.md),
[LECT18 development notes](../../../biol301/LECT18/djot/SLIDE_DEVELOPMENT_NOTES.md),
[LECT24 development notes](../../../biol301/LECT24/djot/SLIDE_DEVELOPMENT_NOTES.md),
[LECT25 development notes](../../../biol301/LECT25/djot/SLIDE_DEVELOPMENT_NOTES.md)

## Verification and limits

Lint passed for 160 decks, covering 6,045 slides and 3,583 images. BIOL 301 passed capacity.
Biochemistry reported the same 243 warnings on 239 slides with the original and revised
artwork, with two warning locations shifted four source lines on 08B. All 310 Biochemistry
slides with drawn SVGs passed capacity. The repository suite passed 14,162 tests and reported
five third-party SWIG deprecation warnings.
The focused toolkit suite passed 58 tests. Its full suite passed 4,570 tests and
reproduced 18 existing failures.

The layout and package checks covered 1,287 placements in 106 ODPs, including six hidden
placements and 20 WebP embeds. They checked alt text, frame positions, source and embedded
bytes, and 365 click actions. Of 4,718 pages, 44 are hidden. The audit recorded 417 changed
rectangles among 1,060 directly comparable placements. The BIOL 301 credit check covers
1,443 placements in 73 masters, including 1,424 visible placements.
The last collection-wide check reused 100 exact packages and rebuilt six. Follow-up
checks rebuilt Biochemistry 03B after the alanine caption edits and BIOL 301 09B after
the revision to the cell-joining diagram.

The headless PDF comparison covered 1,281 visible drawing placements in 106 decks. It
found nine distinct drawings with defects across 19 placements. Complete cubic paths
restore missing enzyme silhouettes, and drawn-SVG measurement now reports path parsing
errors by file and line. Explicit font properties restore helium and nuclear-envelope
labels. Standard weights replace intermediate values in 131 drawings. The sampled weights
600, 700, and 800 retained bold emphasis in the PDF. Explicit opacity
restores the spectrum bands. Supported charge glyphs restore the phosphate minus signs.
The chart and adjacent course image retain their respective pKa values and give the same
answer at pH 7.4. Ferrum insets use explicit crop paths to keep fatty-acid and phytol tails
clear of adjacent structures. The lipid, summary, and chlorophyll recipes regenerate the
revised crops with the original molecular groups.
[SVG_DIAGRAMS.md](../../slide-specs/SVG_DIAGRAMS.md#pdf-rendering),
[LECT02 development notes](../../../biochem/LECT02/djot/SLIDE_DEVELOPMENT_NOTES.md),
[lipids.py](../../../biol301/LECT04/chemistry/lipids.py),
[summary.py](../../../biol301/LECT05/chemistry/summary.py),
[light.py](../../../biol301/LECT13/chemistry/light.py)

A second review of all 1,281 visible PDF pairs passed 1,275 placements and referred six.
Near-white pump numerals and ribosome labels accounted for five referrals, and a tiny
pentose 4-prime mark for the other. A style sweep found three more affected pump drawings.
All eight drawings now use solid dark labels or separate light backing shapes. Three
pentose drawings use live primes from a face that supports the glyph. At the smallest PDF
placement, the two 4-prime marks went from 6 ink pixels each to 19 and 20.
On the two nucleotide slides, editable keys make the abbreviations on the small legacy
rasters readable. A cue identifies the 3-prime example beside the 5-prime set on slide 25.
All 22 targeted source-to-PDF rechecks passed. From the preceding full PDF pass to that
rerun, 1,260 of the 1,281 placements kept identical PDF pixels.
[lect09b-nucleic_acids_1-nucleotides.djot](../../../biochem/LECT09/djot/lect09b-nucleic_acids_1-nucleotides.djot)

The PDF text review found overlaps separate from the drawings. The ODP writer now
omits space-only runs immediately before automatic line breaks. Five checked overlaps,
including the BIOL 301 25B slide 7 prompt, cleared with this change. BIOL 301 05C
slide 33 gives the comparison cue room for the fallback arrow glyphs. The final clearance
scan matched all 1,281 visible artwork placements to their ODP frames across 1,120 PDF
pages and found no clearance issues.
[lect05c-nucleic.djot](../../../biol301/LECT05/djot/lect05c-nucleic.djot)

The CoreText and bundled Fontconfig screens measured 1,464 views of 1,400 drawings with
live text. The other 129 drawings have no live text. Neither renderer flagged a group
of 18 solid pixels below 4.5:1. The five-pixel screen
found two large bold labels and a label whose white halo separates it from the line below.
Reviewers checked those findings at slide size. Nine drawings retain small credits, detailed
annotations, or compact symbols at an estimated cap height of 9 pixels or less. The screen
can miss thin strokes, outlined letters, and isolated marks. Native text checks also darkened
the add-proton cue, paired glucose captions, and three disaccharide titles.

The reduced-size review screened 118 placements across 110 drawings for fine strokes.
It passed 117 placements on the first review. The referred steroid drawing passed a
fresh review at 75% PDF size after its three ring double bonds were clarified.

Paired slide proofs use native slide geometry with approximate styling and text shaping.
They show settled click states and abbreviate private course links in the local render.
One round reviewed 186 states across 154 slides. The next checked 33 states across 30
slides. Four edited slides passed final review in all five sampled states. Their static
PDF pages also passed. The revised necrosis, seed-patent, and PKA slides passed both the
native comparison and PDF review. The final PDF review checked the enlarged 25B ubiquitin
labels and the editable 05D classification prompt. All 1,281 visible placements in the
final PDF set passed. Live presentation playback, projection, and screen-reader output
remain unverified.
