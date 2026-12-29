# Lecture 25 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## December 24, 2026 course artwork

OpenAI Codex drew the following illustrative models for BIOL 301.

- **25B:18.1 and 25B:18.2** use `surface-glycoprotein-anchor.drawn.svg` and
  `asparagine-n-glycan-core.drawn.svg`. Match the GPI lipid tails in the outer leaflet to
  the protein's C-terminal anchor and follow a separate glycan attachment to Asn. The
  companion panel traces the Man3GlcNAc2 core and its branch linkages. Shapes and distances
  are schematic. The archived 2024 slide p. 10, Rudd et al., and Kinoshita's *Biosynthesis
  and biology of mammalian GPI-anchored proteins* supply scientific context.
  [N-glycan core reference](https://pmc.ncbi.nlm.nih.gov/articles/PMC3901393/).
- **25B:19.1 and 25B:19.2** use `abo-red-cell-surfaces.drawn.svg` and
  `abh-terminal-sugar-structures.drawn.svg`. Compare H, A and B termini on a type 2 chain.
  The A and B sugars branch from the same galactose that carries fucose. At C2, GalNAc
  carries an acetamido group and Gal carries a hydroxyl. The AB panel shows A and B on
  separate chains. Surface counts are illustrative. The archived 2024 slide p. 11
  taught compatibility. These models teach antigen structure.
  [Cooling (2015)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4475644/),
  [Australian Red Cross Lifeblood](https://www.lifeblood.com.au/blood/learn-about-blood/blood-types).
- **25C:9.1**, `egg-cleavage-determinants.drawn.svg`, follows three round and two diamond
  determinants through cleavage. Both daughter nuclei contain the same example genes.
  The unequal partition supports the modeled expression difference.
- **25C:10.1**, `induction-neighbor-signal.drawn.svg`, compares two receivers with the same
  receptor and gene. Only the exposed receiver has the relay and the new RNA trace.
- **25C:11.1**, `myod-two-outcomes.drawn.svg`, shows two branches of the MyoD program. Students
  complete the dashed path to myosin. The solid path leads to cell-cycle exit. See
  [Objective check 25C](#objective-check-25c) for sources and the answer.
- **25C:20.1**, `one-cell-local-translation.drawn.svg`, locates mRNA, ribosomes and their
  protein products within one region of one cell. This example and the two preceding models
  draw on Spring 2024 pp. 9, 11 and 13 and *Campbell Biology*, 12th ed., Concept 18.4.

Earlier 25B:18.1-2 and 25B:19.1-2 used `mod25-glycoprotein.svg`, `mod25-nglycan.svg`,
`mod25-blood-antigens.svg` and `mod25-abo-sugars.svg` in that order. Earlier 25C:9.1, 25C:10.1
and 25C:20.1 used `develop25-egg-determinants.svg`, `develop25-induction-cascade.svg` and
`develop25-mrna-polarity.svg`, respectively. These are earlier Codex-authored course assets.

## [Lecture 25B](lect25b-post-translation.djot)

The live sequence follows the salivary secretory enzyme from Lecture 06D's ER/Golgi route and
Lecture 22B's cotranslational targeting decision. Both hypothetical conditions show secreted
protein in equal quantities, but equal amounts assayed under identical conditions have distinct
activities. The mRNA and protein values in the table are invented, with relative units within
rows. Case evidence narrows the explanation to the state of the recovered protein. The slide
leaves the kind of modification and production/turnover rates open. Its comparison with Q adds a
separate distinction between protein activity per equal amount and abundance per cell.

OpenStax *Biology 2e* §§16.6 and 16.7 are the assigned readings. Urry et al., *Campbell Biology*,
12th ed., Concept 18.2, "Protein Processing and Degradation," is a development benchmark. Detailed
terminus chemistry, sugar and ABO examples, the kinase active site, ubiquitin bond chemistry,
and the human 26S structure are available after the `Study Reference: Protein Processing` divider.
Use the [student practice](../../practice/UNIT_3_STUDENT.md) and [key](../../practice/UNIT_3_KEY.md)
for the p. 58 transfer. The Unit 3 Biology Problems match review found no close ready-to-use
post-translational regulation problem. The lecture and practice data tables are original examples.

The phosphate check takes inspiration from Harvey Lodish et al., *Molecular Cell Biology*, 7th ed.
(W. H. Freeman, 2013), chapter 3, "Protein Structure and Function," Review the Concepts, question 7
(`Molecular_Cell_Biology-Lodish_Berk_Kaiser_et_al-2013.md`, lines 904-906). The book asks students to
explain several ways to regulate protein function. The BIOL 301 prompt asks students to follow one
arrow in the original course diagram and predict what happens to a bound phosphate when the kinase
stops and the phosphatase keeps working.

### Objective check 25B

Slide 7 uses two equally supplied tubes to test whether the precursor cut is necessary for
digestion. Both receive trypsinogen, food protein, and enteropeptidase. Tube B differs only at the
trypsinogen cut site. The model keeps its precursor fold intact and enteropeptidase leaves the
food protein intact. Give 25 seconds to predict, 15 seconds to compare or recheck, and 10 seconds
to hear one chain of events. Reveal for 20 seconds, then give 10 seconds to revise. In A,
enteropeptidase removes the N-terminal activation peptide. The new end stabilizes trypsin's active
site, allowing trypsin to cut the food protein. B keeps its activation peptide. The bottom panel
gives a separate contrast in the site and timing of processing. The prediction replaces narrating
the two panels. Slide 9 still traces the covalent phosphate cycle and asks what an activity
comparison could establish. Lodish et al., *Molecular Cell Biology*, 7th ed. (2013), §3.4,
"Proteolytic Cleavage Irreversibly Activates or Inactivates Some Proteins," grounds the activation
mechanism.

### Active course art

The 25B refresh drew signal routing, translation termini and N-terminal processing schematics
for BIOL 301. The replacement glycan and ABO schematics are credited in the
[December 24 artwork record](#december-24-2026-course-artwork). Scientific references for
the earlier sequence are
[Frottin et al. (2006)](https://pubmed.ncbi.nlm.nih.gov/16963780/),
[Giglione et al. (2010)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2906754/),
[Rudd et al. (PMC3901393)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3901393/),
[Cooling (2015)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4475644/), and
[Australian Red Cross Lifeblood](https://www.lifeblood.com.au/blood/learn-about-blood/blood-types).
The ABH drawings illustrate common ABO patterns.

Seven additional figures are original, transparent course SVGs authored with Codex. The
`illustrations/biol301/protein_processing.py` recipe in `svg-creative-tools` writes geometric paths,
labels, and grouped components, then normalizes the viewport. Each SVG has a title and description.
Scientific structures and papers below establish concepts and molecular topology. The SVGs contain
no imported visual components. The new assets have no separate license grant recorded.

| Slide | Asset | Scientific scope |
| --- | --- | --- |
| Two Ways to Cut a Precursor | `mod25-trypsinogen-cleavage.drawn.svg` | Enteropeptidase releases an N-terminal activation peptide. The new terminus stabilizes trypsin's active region. Human trypsin [PDB 1TRN](https://www.rcsb.org/structure/1TRN), bovine zymogen fold [PDB 1TGB](https://www.rcsb.org/structure/1TGB), and [Nemoda and Sahin-Toth (2005)](https://pubmed.ncbi.nlm.nih.gov/15970597/). |
| Two Ways to Cut a Precursor | `mod25-proinsulin-cleavage.drawn.svg` | The B-C-A precursor releases C-peptide after cleavage and trimming at both junctions. Two disulfides link A and B, and a third is within A. The simplified drawing begins after signal-peptide removal. [Yang et al. (2010)](https://pubmed.ncbi.nlm.nih.gov/20106974/), [native human insulin PDB 1MSO](https://www.rcsb.org/structure/1MSO), [Asadi et al. (2015)](https://pubmed.ncbi.nlm.nih.gov/26216140/). |
| Add a Group to the Same Protein | `mod25-covalent-modification.drawn.svg` | A new covalent bond connects a generic transferred group to the same target. The transfer enzyme borrows the idea of a bilobal catalytic fold. [OpenStax §16.6](https://openstax.org/books/biology-2e/pages/16-6-eukaryotic-translational-and-post-translational-gene-regulation) and [PKA PDB 1ATP](https://www.rcsb.org/structure/1ATP). |
| Follow One Phosphate | `mod25-phosphorylation-cycle.drawn.svg` | Kinase transfers ATP's terminal phosphate. Phosphatase hydrolyzes the ester and releases inorganic phosphate. The enzyme shapes are schematic. [PKA PDB 1ATP](https://www.rcsb.org/structure/1ATP) and [Egloff et al. (1995)](https://pubmed.ncbi.nlm.nih.gov/7500362/). |
| What If the Tag Is Missing? | `mod25-ubiquitin-tag.drawn.svg` | One four-unit tag separates attachment to the target from attachment along the chain. Tag type, target context, and degradation route matter. Four units are illustrative. [Chau et al. (1989)](https://pubmed.ncbi.nlm.nih.gov/2538923/) and [RCSB PDB 2BGF](https://www.rcsb.org/structure/2BGF). |
| The Proteasome Cuts the Target Into Peptides | `mod25-proteasome-degradation.drawn.svg` | The 19S cap recognizes the tag, releases it, and unfolds the substrate using ATP. The cutaway shows the peptide products of the 20S core. Frames summarize an overlapping process. [Dong et al. (2019)](https://www.nature.com/articles/s41586-018-0736-4) and [PDB 6MSB](https://www.rcsb.org/structure/6MSB). |
| Ubiquitin Up Close (archived drawing) | `mod25-ubiquitin-linkage.drawn.svg` | Detailed example linking the C-terminal carbonyl of Gly76 on one ubiquitin to the side-chain nitrogen of Lys48 on another. [PDB 1UBQ](https://www.rcsb.org/structure/1UBQ) and [PDB 2BGF](https://www.rcsb.org/structure/2BGF). |

The editable tag prediction assumes the target is produced at the same rate and usually enters
this degradation pathway. Lower targeted removal can allow accumulation. Other routes may remove
some targets, and ubiquitin can mark proteins for purposes besides proteasomal degradation.

## Protein structure studies

The original BIOL 301 drawings use Goodsell projections of coordinate data under the
[PDB archive's CC0 1.0 policy](https://www.rcsb.org/pages/usage-policy). Both slides remain
after the optional study divider. Ask students to commit to an explanation before clicking
for feedback and revise their answer using the drawing.

- **25B:20.1** uses `pka-substrate.drawn.svg` to locate the active site and ask what alanine
  would lack in place of the substrate serine. The mouse PKA catalytic subunit in 3X2W
  contains intact ATP and unphosphorylated SP20, a synthetic peptide substrate. The close-up
  shows Ser21 conformer B, one of two modeled conformations. Its hydroxyl oxygen lies 3.27
  angstroms from ATP's terminal phosphorus. The dashed line marks that measured gap.
  This geometry supports the inference that serine can accept ATP's terminal phosphoryl group.
  The drawing replaces the 1ATP inhibitor view at this placement. The reversible cycle and
  kinase-off prediction stay on *Follow One Phosphate* (25B:9). [PDB 3X2W](https://www.rcsb.org/structure/3X2W),
  [Das et al. (2015)](https://doi.org/10.1016/j.str.2015.10.005).
- **25B:22.1** uses `proteasome-open-gate.drawn.svg` to compare the exterior and cutaway of
  the substrate-engaged human 26S assembly and ask why a folded target must unfold. The
  solid trace follows modeled substrate coordinates through the 19S ATPase motor in the open-gate
  state. The dashed extension into the 20S chamber is schematic. Three diamonds mark selected
  modeled catalytic Thr1 side-chain oxygen positions. This pair replaces the exterior-only 5GJR
  view at this placement. The main lesson's `mod25-proteasome-degradation.drawn.svg` (25B:12)
  still teaches tag recognition and release, unfolding, and production of short peptides.
  The ubiquitin motion and linkage drawing stay on *Ubiquitin Up Close* (25B:21).
  [PDB 6MSK](https://www.rcsb.org/structure/6MSK), [Dong et al. (2019)](https://doi.org/10.1038/s41586-018-0736-4).

The earlier course renderings remain in the deck's assets. `mod25-kinase.webp` reorients
[PDB 1ATP](https://www.rcsb.org/structure/1ATP) with MnATP and a peptide inhibitor.
`mod25-ubiquitin.webp` reorients [PDB 1UBQ](https://www.rcsb.org/structure/1UBQ) with course chain
coloring. `mod25-26s-proteasome.webp` reorients assembly 1 from [PDB 5GJR](https://www.rcsb.org/structure/5GJR)
and preserves the 26S view from the former 20S/26S comparison. The earlier kinase slide noted that Edwin Krebs
and Edmond Fischer shared the 1992 Nobel Prize for discoveries about reversible protein phosphorylation.

The former composite `mod25-proteasome-structures.svg`, the duplicate OpenStax degradation image
from §16.6, and the seven earlier unattributed candidate adaptations remain in the local source
assets and are unplaced. The candidate adaptations' individual authorship remains unresolved.

## [Lecture 25C](lect25c-develop_biology.djot)

Students analyze a hypothetical lineage before seeing the MyoD model. The observed later
muscle-gene expression and tissue support differentiation and a lineage outcome. A comparison
across environments tests the claim that the earlier cell was already committed. The same
inferential distinction returns in the adult fish axis illustration and the embryo positional-cue
model. In the newt example, contrasting donor and host pigmentation helped identify participation
by host cells in a second neural structure. This helps students see what makes a causal claim about
induction stronger than a map or a record of descendants in one setting. [Spemann and Mangold
(1924), English translation](https://pubmed.ncbi.nlm.nih.gov/39079784/) and
[Gilbert, *Developmental Biology*, amphibian axis formation](https://www.ncbi.nlm.nih.gov/books/NBK10101/).

The germ-layer question asks which layer is missing from a trio and why one swap supplies it.
The neuron is ectodermal. Skeletal muscle and the red blood cell are both mesodermal.

The reading is OpenStax §§16.4 and 43.6-43.7, with §27.2 for animal-axis terms. Campbell 12e,
Concept 18.4, "Cytoplasmic Determinants and Inductive Signals" and "Sequential Regulation of Gene
Expression During Cellular Differentiation," supports distinctions among determinants, induction,
commitment, and specialization. The OpenStax sections support selected topics, including early
division, transcriptional control and pattern formation. Lewin's *Genes IX* (2008), §25.15, "Helix-
Loop-Helix Proteins Interact by Combinatorial Association," supports the MyoD partner
question.

The two earlier MyoD states, localized mRNA, and a human embryo photograph are available under
`Study Reference: Developmental Evidence`. Compare Lecture 16B Part 5's mouse foot histology and
model when discussing what body shape and a snapshot can establish. The [student practice p. 59](../../practice/UNIT_3_STUDENT.md)
and [key](../../practice/UNIT_3_KEY.md) remain aligned. The practice case reports two lineage
outcomes. The germ-layer slide now adapts the stem-cell-potency matching set at
`PROBLEMS/biology-problems/problems/matching_sets/biotechnology/stem_cell_potency.yml`.
Students use the diagram to find the missing layer in a trio of derivatives. Feedback accepts
either intestinal or lung epithelium in place of either skeletal muscle or the red blood cell.
The activity checks whether students can identify derivatives across three germ layers.
Establishing pluripotency would require evidence of what one cell can produce. Neil R. Voss,
*Biology Problems*, is credited for the question text (CC BY 4.0). The diagram is original BIOL
301 course artwork.

### Active art and reuse

- `develop25-openstax-43-24.png`, *How Do You Get From One Cell to Many?*, is byte-identical to the
  current OpenStax archive download linked from [section 43.6](https://openstax.org/books/biology-2e/pages/43-6-fertilization-and-early-embryonic-development).
  OpenStax identifies no separate artist in the caption. Reproduced unchanged under
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), with the access sentence
  and change notice on the slide.
- `germ-layer-examples.drawn.svg` and `fish-axes.drawn.svg` are original BIOL 301 course illustrations
  authored as transparent semantic SVGs with Codex and normalized with `svg_tools.normalize_svg`.
  The germ-layer image shows examples of vertebrate derivatives. Lung and gut refer to epithelial
  linings, while organs as a whole have several tissue types. The generalized ray-finned fish is
  adult, with side and dorsal views. The fish's own right is at the top of the dorsal view. Its
  fin directions are relative to the base and tip. No scale or embryonic cue is depicted. Supporting
  references are [Gastrulation, NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/books/NBK554394/),
  [OpenStax, *Anatomy and Physiology*, §4.1](https://openstax.org/books/anatomy-and-physiology/pages/4-1-types-of-tissues),
  and [OpenStax, *Biology 2e*, §43.7](https://openstax.org/books/biology-2e/pages/43-7-organogenesis-and-vertebrate-axis-formation).
- `develop25-myod-off.svg`, `develop25-myod-commitment.svg`, and `develop25-neural-pattern.svg`
  are course drawings authored in the earlier refresh with Codex. The 2024 Pearson-credited
  models informed the teaching concepts. The neural pattern
  shows a schematic cue, separate from the adult fish axis illustration and the reported
  newt experiment. See the [December 24 artwork record](#december-24-2026-course-artwork)
  for the current determinant, induction and local translation drawings.
- `develop25-openstax-43-29.jpg`, *Recognize Form in an Embryo*, is the OpenStax edition of
  [Ed Uthman's photo](https://commons.wikimedia.org/wiki/File%3AHuman_Embryo_%287th_week_of_pregnancy%29_%28304334264%29.jpg),
  under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). The local file is identical to
  the original OpenStax extraction, which is resized and recompressed from the Commons photo.
  [OpenStax §43.7](https://openstax.org/books/biology-2e/pages/43-7-organogenesis-and-vertebrate-axis-formation)
  is under CC BY-NC-SA 4.0. Both credits and the change notice appear on the study slide.

The original BIOL 301 `develop25-myod-program.svg` is retained as an earlier version of the
slide 11 artwork. The former OpenStax editions of the NIH/NCBI germ-layer figure and NOAA fish
figure are unplaced. Their exact original source works and separate licenses were unresolved.
The original files remain with the lecture for source history.

## Objective check 25C

**Slides 4-5, commitment.** On slide 4, give students 90 seconds solo and 2 minutes to compare
or recheck. Students explain what the lineage record can establish and propose a comparison and
a result that would support earlier commitment. Show the key on slide 5 and give students 45
seconds to revise beside their first answer. Ask them to check the starting cell and the result
they chose. Follow equivalent marked precursors of the same stage and kind in their original
setting and one that normally produces another tissue. Muscle in both settings supports
commitment under the tested conditions.
A different fate among surviving descendants shows flexibility. The conceptual comparison follows
Bruce Alberts et al., *Molecular Biology of the Cell*, 4th ed. (2002), chapter 21, "A Cell Makes
Developmental Decisions Long Before It Shows a Visible Change," Fig. 21-7. Slide 4 uses
`precursor-lineage.drawn.svg`, an original BIOL 301 diagram by OpenAI Codex. The diamonds
track one marked precursor's descendants into skeletal muscle, where muscle-specific proteins
show specialization. The fish signal task on slide 14 and Unit 3 p. 59 ask students to
design another comparison.

**Slide 6, cell number and form.** Students use the pictured stages to check whether an embryo
with more cells has grown. Before the click, they explain how cell arrangement changes the
blastula's form and cite and interpret a specialization observation from the earlier lineage.
Give 25 seconds to write, 15 seconds to compare or recheck, and 10 seconds to hear a reason.
Give 25 seconds for the click key and 10 seconds to revise a link between evidence and process.
Cleavage divides the starting cytoplasm into more, smaller cells. The layer around a cavity gives
the embryo a hollow interior. Muscle-specific proteins show the marked descendants developed
specialized features. The question replaces the definitions walkthrough.
Urry et al., *Campbell Biology*, 12th ed., Concept 18.4, "A Genetic Program for Embryonic
Development," and Concept 47.1, "Cleavage," ground this comparison. OpenStax *Biology 2e*, §43.6
and Fig. 43.24, supply the pictured stages.

**Slides 9-10, cue origin.** Students compare what happens in the two models if the neighbor
never sends its signal. Slide 9 shows the egg supplying different maternal molecules to the
daughters. Slide 10 shows an external cue reaching one receiver and starting a relay. The
prediction and reveal replace the earlier narration of the receiver diagram. The diagrams
illustrate two mechanisms that can interact in real embryos. Urry et al., *Campbell Biology*,
12th ed., Concept 18.4, "Cytoplasmic Determinants and Inductive Signals," supports the comparison.

**Slide 11, From MyoD to Muscle Proteins.** Use 20 seconds to sketch, 5 seconds to compare or
recheck, and 5 seconds to revise after one click. Students trace the dashed branch from MyoD
and its partners to myosin and name the muscle function. MyoD and partner regulators help
activate transcription of muscle genes. Ribosomes translate the mRNA to make myosin, which helps
skeletal-muscle fibers contract. Ask students who jumped from gene to protein to add mRNA and
label both steps. The lineage record supplies the observed downstream muscle proteins.

OpenAI Codex drew `myod-two-outcomes.drawn.svg` as an original BIOL 301 diagram for this check.
The rounded nucleus shows a regulator pair on DNA. The filament has outward-facing myosin heads
and a central bare zone. A separate solid branch points to cell-cycle exit and stands for
regulation involving factors such as p21. The objects differ in scale. This replaces the earlier
linear diagram on slide 11.

Bruce Alberts et al., *Molecular Biology of the Cell*, 4th ed. (2002), chapter 7,
"Expression of a Critical Gene Regulatory Protein Can Trigger Expression of a Whole Battery of
Downstream Genes," Fig. 7-72, supports the regulatory roles and contractile-protein example.
Thomas D. Pollard, William C. Earnshaw, and Jennifer Lippincott-Schwartz, *Cell Biology*, 2nd ed.
(2007), chapter 39, "Thick Filaments," Fig. 39-6, supports the filament anatomy. Chapter 41,
"G1 Phase and Regulation of Cell Proliferation," Fig. 41-3 and its accompanying text, support
p21-mediated cell-cycle exit during muscle differentiation.

**Slides 13-15, map and test.** The fish field notes replace the axis vocabulary walkthrough
with two locations to describe. The side view identifies dorsal and posterior. The top view
shows which fin is the fish's own left. The fin base supplies the reference point for distal.
The next prompt asks students to propose a controlled cue comparison and a readout before
feedback. Listen for equivalent same-stage cells, a single cue difference, and a neural gene
expression or later tissue location measure. The adult map and the embryo schematic are
independent models. OpenStax *Biology 2e*, §27.2, supplies body-axis terminology. Gilbert,
*Developmental Biology*, 6th ed. (2000), chapter 6, "Induction and Competence," relates
inducer exposure and tissue response. The newt observation provides a documented example on
slide 16.

## Teaching-design references

Barkley and Major, *Interactive Lecturing* (2018), "Asking Students Questions," supports the
sequence of individual response, peer discussion, revision, and feedback. Lovett et al.,
*How Learning Works*, 2nd ed. (2023), chapters 2 and 6, supports cued retrieval of the 06D/22B
secretory route and practice with feedback targeted to the student's claim. Choice of these
particular cases, timing, and section cuts are design decisions. The lecture models use constructed
data. The newt organizer example and the embryo photograph use documented source observations.

### Ubiquitin motion adoption (December 23, 2026)

*Ubiquitin Up Close* pairs [the current linkage drawing](assets/lect25b-post-translation/gly76-lys48-linkage.drawn.svg) with the full
Voss Lab Protein Structure Animator `1ubq-tail.animated.webp` (CC BY 4.0). The absent
`.animated.gif` reference requests build-time GIF conversion; PDF uses its opening frame.
Gold marks residues 71-76. The teal highlight traces residues 1-70 toward and away from the
tail as a reading guide. Coordinates stay fixed: neither the changing view nor the highlight
shows conjugation. The drawing connects the C-terminal Gly76 carbonyl to Lys48 of another
ubiquitin. The leaders end at gold attachment marks on the two ubiquitins. The Ferrum
inset models a capped fragment of the linkage in PDB 1AAR. The side-by-side ubiquitins
put the enlarged Gly76 and Lys48 labels in the same order as the highlighted bond.
The PDB 1UBQ deposit has partial occupancies in tail residues 73-76, not shown by sphere size.
[PDB 1AAR](https://www.rcsb.org/structure/1AAR)

PDB 1UBQ input SHA-256 `056f98710cb2b36f633c45e41902a02eb446e82871da21ff2dd44f74a56ca0f6`;
selected structural input SHA-256 `78beecde41451c8f58b416f8f34a932b52652aaa84e00cd0e13fcbbd71f28751`;
native goodsell-oxillustrate-rs renderer SHA-256
`1ebc120a1fcd80ed35610c06551a857f15498c03a844b3362200bf74a59ec70f`.
From `~/nsh/protein-structure-animator`, run `bash examples/showcase/download_inputs.sh`,
then `source source_me.sh && python3 builders/build_ubiquitin.py --illustrate "$illustrate"`,
with `illustrate` set to the renderer executable. The 160-frame, 16-fps view and selection
verification are described in `examples/showcase/README.md` there.
