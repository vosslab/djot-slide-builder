# Lecture 05 development notes

The 05C five-base, purine, and pyrimidine panels use the `-repaired.drawn.svg` files in
`assets/lect05c-nucleic/`; the corresponding original SVGs remain alongside them. The repair
flattens nested molecule viewports to transformed groups without changing the RDKit paths,
bond orders, or intended placement. The recipe and geometry checks are in
`_temp/recording/chemistry/recipe.py` and `report.md`; source and repaired images matched in
librsvg except for a few rounding-related antialias pixels in the purine panel. Course production
record `_temp/biol301_refresh/public/full/05C/make_chemistry.py` generates these panels using
RDKit from the recorded SMILES below. The paired production notes identify the generated panels
as the lecture refresh. They are course-created molecular drawings; the OpenStax citation is
concept and structure-check context, not the artwork license. Inspect rebuilt slides for visibility.

The original recipe inputs, in order, are adenine `Nc1ncnc2[nH]cnc12`, guanine
`Nc1nc2[nH]cnc2c(=O)[nH]1`, cytosine `Nc1ncc(=O)[nH]c1`, thymine
`Cc1c(=O)[nH]c(=O)[nH]c1`, and uracil `O=c1cc[nH]c(=O)[nH]1`. The original generator uses
RDKit `MolFromSmiles` and `MolDraw2DSVG`, then arranges and labels the molecule views.

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

OpenStax, *Biology 2e*, senior contributing authors Mary Ann Clark, Jung Choi, and Matthew
Douglas (2018), Chapter 3 Sections 3.1-3.5, supplies context for synthesis, hydrolysis, and the
four macromolecule groups. Elizabeth F. Barkley and Claire Howell Major (2018), *Interactive
Lecturing: A Handbook for College Faculty*, Chapter 2, "Integrating Lectures and Active Learning,"
section "Asking Students Questions," describes individual response, peer discussion, and another
response. The in-class tasks use that sequence as a teaching design choice. Their timings and
prompts are local decisions.

## December 24, 2026 course artwork

The BIOL 301 course team drew three structural models for 05C.

- **05C:10.1** uses `ribofuranose-numbering.drawn.svg`, a Ferrum Haworth projection of free
  beta-D-ribofuranose with C1' marked. Students follow the carbon bonds past the ring oxygen
  to find the four ring carbons, the exocyclic C5', and the hydroxyl positions before the
  answer reveal. The primed labels prepare students for RNA numbering. The paired free
  pentose drawings on 05C:15-17 extend the comparison to deoxyribose.
  [OpenStax, *Biology 2e*, section 3.5](https://openstax.org/books/biology-2e/pages/3-5-nucleic-acids).
- **05C:24.1** uses `rna-phosphodiester-trace.drawn.svg`, a Ferrum bond drawing of two RNA
  residues in the same sugar orientation. Students trace the base bond at C1', the terminal
  C5'-O-P path, and the C3'-O-P-O-C5' bridge. The free 2'-OH branches and terminal 3'-OH
  remain visible. The Spring 2024 05C diagram on p. 21 gives the strand polarity context.
- **05C:31.1** uses `dna-duplex-and-trna-backbone.drawn.svg`. The flattened course drawing
  uses four contiguous DNA pairs from Drew et al. and 76 ordered yeast phenylalanine tRNA
  residues from Shi and Moore, both CC0 PDB datasets. Students follow one continuous backbone
  past both sides of the selected A5-U68 pair to the 3' CCA tail, then compare it with
  pairing between two antiparallel DNA strands. The model shows selected stem contacts and
  simplifies spatial geometry. [PDB 1BNA](https://doi.org/10.2210/pdb1bna/pdb),
  [PDB 1EHZ](https://doi.org/10.2210/pdb1ehz/pdb).

The former 05C:10.1 placement of `openstax-3-31.jpg` is retired. Figure 3.31 remains at 05C:22.1
with its textbook attribution and CC BY-NC-SA 4.0 terms. The original course drawings
`phosphodiester-linkage.drawn.svg` and `dna-and-trna.drawn.svg` remain as records of the former
05C:24.1 and 05C:31.1 placements.

## [lect05a-2027_biol301_announcements.djot](lect05a-2027_biol301_announcements.djot)

The dated announcements deck remains a course and schedule deck, not chapter instruction.

## [lect05c-nucleic.djot](lect05c-nucleic.djot)

Coverage follows OpenStax 3.5, "Nucleic Acids": nucleotide components, purine and pyrimidine
bases, ribose and deoxyribose, nucleotide uses, 5'-to-3' phosphodiester linkage, chain direction,
and DNA/RNA distinctions. This deck covers nucleotide structure and information roles. It does
not teach the later replication and gene-expression mechanisms in detail.

"Name Each Base or Structure" gives 60 seconds for individual matching, an explanation of one
match on one's own or with a partner, and 30 seconds for revision before adjacent feedback. The
nucleotide-component clue uses `problems/multiple_choice_statements/biochemistry/nucleotide_components.yml`. The vocabulary
is supported by `problems/matching_sets/biochemistry/macromolecules-biol301.yml`. The in-class
BPQ adaptation has visible Neil R. Voss, *Biology Problems* (CC BY 4.0) credit.

The local source is `biol301/old/Current-Unit_1-Spring_2024/lect05c-nucleic.pdf`.
Pages 4-6 support restored step titles, arrows, molecules, and outcomes in the gene-expression
overview. Pages 13, 16, and 18-19 support component and terminology labels. Pages 24-28 support
chain direction and antiparallel strands. Page 29 supports the DNA/tRNA comparison. On source
page 21, the original chain diagram labels the strand ends, 1'/3'/5' sugar positions, and
nucleoside, base, sugar, and phosphate. The caption at 05C22 identifies the attachment
positions. The notes explain that an incoming nucleotide's 5' phosphate joins the growing
chain's 3' hydroxyl with two phosphates released as pyrophosphate.

### December 23, 2026 nucleotide and pentose artwork

The BIOL 301 course team created `free-pentoses.drawn.svg` and `free-pentoses-reversed.drawn.svg`
with coordinate-authored Haworth projections rendered in Ferrum 26.9.0 and composed by
`illustrations/biol301/pentose_and_nucleotide.py` in the sibling `svg-creative-tools` checkout.
The structures show free beta-D-2-deoxyribofuranose and beta-D-ribofuranose. The C1 hydroxyl and
C4 hydroxymethyl are on the same face, the C3 hydroxyl points down, and the C2 group is H or OH.
PubChem [439576](https://pubchem.ncbi.nlm.nih.gov/compound/439576) and
[447347](https://pubchem.ncbi.nlm.nih.gov/compound/447347) verify the cyclic forms and formulas.
Carbon labels use nucleotide numbering to connect this view to the rest of the deck. The two
structures swap positions between the explanation and the written prediction, then the prediction
view repeats on the adjacent feedback slide. The previous base-attached figures were retired from
slide use. The archived 05C PDF p. 16 and OpenStax *Biology 2e* §3.5 provide course context.

The same recipe created `nucleotide-components.drawn.svg` as an original compact drawing of
2'-deoxycytidine 5'-monophosphate for `Two Samples, One Shared Clue`. The covalent connections
run from C5' through oxygen to phosphate and from C1' to N1 of cytosine. See the [ChEBI dCMP
record](https://www.ebi.ac.uk/chebi/CHEBI:15918) and [dCMP dianion
record](https://www.ebi.ac.uk/chebi/CHEBI:57566). The adjacent phospholipid schematic is unchanged
course art from LECT04D. Its local copy has SHA-256
`62b944643b5f5cb97787c2dd08a47dceff0e6506d1e46adeddc70d7348692d56`.

The editable four-column nomenclature table preserves its facts. Synonyms are in
teacher notes.

`Other Uses For Nucleotides` uses `modified-bases.drawn.svg` for manually laid-out molecular
graphs derived from Ferrum: N6-methyladenine, N2-methylguanine, 5-methylcytosine, and
5-hydroxymethylcytosine. Magenta groups mark modification sites. The structures were checked
against the previous archive.

The OpenStax Figure 3.31 image on slide 22, previously also used on slide 10, uses the exact
`word/media/rId28.so` member from `biol301/old/OpenStax/biology-2e/3-5-nucleic-acids.docx`,
sourced from [OpenStax, *Biology 2e*, Section 3.5](https://openstax.org/books/biology-2e/pages/3-5-nucleic-acids).
Its CC BY-NC-SA 4.0 license includes the NonCommercial term. The visible credit is OpenStax,
*Biology 2e* (CC BY-NC-SA 4.0); the figure number is recorded here for provenance, not on the
slides.

The gene-expression overview uses `central-dogma.drawn.svg`, `transcription-nucleus.drawn.svg`,
`mrna-export.drawn.svg` and `translation-ribosome.drawn.svg`, conceptually based on archived
course PDF pages 4-6. The earlier strand-direction prompt used
`strand-direction-connected.drawn.svg` (repaired from `strand-direction-prompt.drawn.svg`).
`Antiparallel Means Opposite Directions` uses `antiparallel-dna-attachments.drawn.svg`. The
course PDF pages 21 and 24-28 provide chain-direction, base-pairing, and antiparallel-strand
concept references. Page 29 provides the historical DNA/tRNA comparison reference. The current
two-sugar bridge trace and DNA/tRNA diagrams are credited in the
[December 24 artwork record](#december-24-2026-course-artwork).

The December 23, 2026 BIOL 301 redraw `antiparallel-dna-attachments.drawn.svg` extends the
connected duplex with 1' labels on both sugars in the A:T row. Its A:T and G:C rows and the
downward 5' to 3' direction of the left strand are preserved. The polygons represent
deoxyribose sugars, P circles represent phosphates, and solid connectors trace the two
backbones. A 3' hydroxyl and a 5' terminal phosphate identify the ends of each depicted
strand. Dashes indicate two hydrogen bonds for A:T and three for G:C. This is a structural
schematic. Course artwork was created with `illustrations/biol301/antiparallel_duplex.py` in
the sibling `svg-creative-tools` checkout, using `svg_tools.dna.base_pair_part` and the
shared palette. The older `base-pairs-attached.drawn.svg` was retired after its geometry put
the right-hand bases beyond their sugars. `Bases Pair Across The DNA Helix` now uses the 1BNA
molecular view described below;
its text retains the distinction between the sugar-to-base C1' bond and hydrogen bonds connecting
the facing bases. Archived 05C PDF pages 24-28 and OpenStax *Biology 2e* Sections 3.5 and
14.2 supply structural context.

The ATP image on `Other Uses For Nucleotides` is a copy of OpenStax *Biology 2e*, Section 6.4, Figure
6.13. Its source path is `biol301/LECT10/djot/assets/lect10b-energy/openstax-atp-figure-6-13.jpg`; SHA-256
is `fd03f4a0d3bdfcf1da066ad7e85359e1d357731b70baf8a628775379cd5db69c`. The figure shows ATP
with an adenosine backbone and three phosphate groups. OpenStax, *Biology 2e*, Section 6.4,
Figure 6.13, is the source (https://openstax.org/books/biology-2e/pages/6-4-atp-adenosine-triphosphate);
CC BY-NC-SA 4.0 applies, including the NonCommercial term. The visible ATP citation applies only
to this figure.

December 23 repair: `assets/lect05c-nucleic/strand-direction-connected.drawn.svg` adapts the
original course `strand-direction-prompt.drawn.svg`, preserving the sugar orientation. It joins
the two broken backbone connectors to the existing sugar bonds, connects the terminal 3' OH,
and removes an extraneous dangling stroke at the first phosphate. Normalization reported no
changes; rsvg renders were inspected. The diagram is a simplified teaching model, not a complete
structural formula. The original remains available.

## [lect05d-chap5_summary.djot](lect05d-chap5_summary.djot)

This summary deck maps to OpenStax Chapter 3 Sections 3.1 "Synthesis of Biological
Macromolecules," 3.2 "Carbohydrates," 3.3 "Lipids," 3.4 "Proteins," and 3.5 "Nucleic Acids."
It revisits the four families, polymer formation and hydrolysis, structures, and biological roles.
Despite its filename, the title slide says "Summary" and "Chapter 3." OpenStax is a reference
for the learning objectives, not part of the title. The retained topics include the
nucleotide-labeling prompt, original multiple-choice questions and answer letters, A-G structure
classification, and summary.

"Which of These Structures Are Lipids?" gives 60 seconds for individual A-G classification,
90 seconds for partner comparison and revision, then feedback.
"Four Structures. Is C a Nucleic Acid?" is a complementary BPQ adaptation. Students classify
from whole-structure evidence, identify the flawed claim, compare, and revise. Its source is
`problems/matching_sets/biochemistry/macromolecules-biol301.yml`. The credit is visible on the
slide. The new Summary reviews family structure/function, common linkages, DNA/RNA roles, and
classification from multiple clues.

The 05D Djot has 27 slide blocks. Its A-G sequence has 14 structure placements across the two
prompt and two feedback slides. The archived
`biol301/old/Current-Unit_1-Spring_2024/lect05d-chap5_summary.pdf` provides
content context: page 11 for the glycerol/palmitic-acid triglyceride reaction, and pages 15-16 for
the A-G structure examples.
The four summary tables use native Djot text and cite OpenStax *Biology 2e* sections 3.2, 3.3,
3.4, and 3.5, respectively. They retain the carbohydrate, lipid, protein, and nucleic-acid
examples and roles. The two macromolecule comparison tables share their column widths, and the
carbohydrate monomer label is singular. Summary and key takeaways distinguish polysaccharides
from monosaccharides and disaccharides when describing polymers.

The dehydration question was checked against the source answer D and now identifies nucleic
acids, with phosphodiester linkage and paired phosphate release rather than water. The labeling
question distinguishes guanine, which can label both DNA and RNA but not phospholipids, from
thymidine, which labels DNA but not RNA. The macromolecule table distinguishes the carbohydrate
family from polymers and describes glycerol and
fatty acids as fat components rather than universal lipid monomers. It also qualifies the
simple-carbohydrate formula and lipid element statements to avoid overgeneralizing.

## Objective check 05C

Slides 16-17, 21, and 24 follow the same model A-G-C strand. The letters are shared by DNA
and RNA, so the sugar evidence determines the label. Slides 16-17 extend the oxygen comparison
to both full base sets. Slide 21 uses three idealized removals to link each component to its
name. Freeing the first A unit with its terminal phosphate puts the 3&prime; hydroxyl back on that
sugar. Removing the phosphate leaves adenosine, and removing the sugar leaves adenine. On slide
24 the two-sugar model ends at G and lets students trace the base and phosphate attachments
and the first bridge. Slide 25 then shows contacts between paired bases.

Slide 21 uses `rna-three-unit-trace.drawn.svg`, an original editable BIOL 301 drawing. Its
three connected rings use the orientation from slide 10 and the A-G-C sequence from the
previous strand schematic. The explicit ester oxygens and CH&#x2082; branches follow the slide 24
model. P circles abbreviate phosphates. Follow the terminal phosphate through O to A's C5&prime;
CH&#x2082;. On C, lower-left HO marks C3&prime; and lower-right OH marks C2&prime;. Students use these
connections to place the strand-end labels. The rings schematize connectivity.

The three checks take 80, 80, and 70 seconds within the 28-minute block. They extend the oxygen,
strand-end, and bridge checks and use time from the nomenclature table walkthrough and repeated
component and backbone explanations on slides 18 and 21-23. OpenStax, *Biology 2e*, §3.5,
"DNA and RNA" and Fig. 3.31 in the local
`biol301/old/OpenStax/biology-2e/3-5-nucleic-acids.docx`, supports the component names,
standard base sets, 2&prime; comparison, and 1&prime;/3&prime;/5&prime; connectivity. Archived 05C PDF pp. 13, 16, and
18-21 supplies course vocabulary and the strand model context.

Physical slide 33 remains the live gene-expression map. Students name the process, template, and product of each
synthesis step and identify what crosses the nuclear envelope. Give 25 seconds to write, 10 to
explain or compare, 15 to reveal and trace the route, and 10 to revise. Use those 60 seconds for
the existing one-map segment. Reveal the original course `central-dogma.drawn.svg` after the written route and
feedback. The art provenance remains the archived 05C course PDF, pp. 4-6. Slides 34-37 provide
support for study. The 19C polymerase check revisits which step makes the transcript. The 20C
mRNA processing and 21B translation checks follow that transcript through its next steps.

Bruce Alberts, Alexander Johnson, Julian Lewis, Martin Raff, Keith Roberts, and Peter Walter,
*Molecular Biology of the Cell*, 4th ed. (2002), chapter 6, "How Cells Read the Genome: From DNA
to Protein," Fig. 6-2 and "From DNA to RNA," explains transcription, nuclear RNA processing,
and translation. The local copy is in the `biol301/old/cell_biology/` textbook collection.

## Objective check 05D

- Physical slide 14 uses `trace-ester-oxygen.drawn.svg`, an original BIOL 301 drawing made for
  this exercise. The archived 05D course PDF p. 11 and Bolsover et al. below supply concept
  context. The two glycerol backbones share an orientation. A star follows one glycerol O to
  the ester linkage. Students use the changed bonds to identify the fatty acid OH and the
  glycerol H that supply water, then count three ester links and three water molecules for
  complete esterification. Give 20 seconds to mark, 10 to explain or compare, 15 to reveal and
  trace, and 5 to revise inside the tracer and bond segment. The notes assume no atom exchange
  with the surroundings and distinguish this net condensation model from cellular acyl transfer.
  In the later lipid cards, students look for three attachments to glycerol to identify E.
- Physical slide 15 keeps the starch and cellulose choices with the C key. Students use the
  opposite orientations at C1 to recall and explain the chain shapes, fiber formation, and
  amylase specificity. Use 30 seconds to sketch, 15 to explain or compare, 20 to reveal and trace,
  and 10 to revise inside the starch and closure segment. Reuse the original 04C course Ferrum
  drawing, `glucose-anomers-repaired.drawn.svg`, through a `repo:` reference. Its production and
  repair details are in the [LECT04 development notes](../../LECT04/djot/SLIDE_DEVELOPMENT_NOTES.md).
  The Unit 1 question "Choose a biopolymer for the job" applies the same reasoning to four chains.

Stephen R. Bolsover, Jeremy S. Hyams, Elizabeth A. Shephard, Hugh A. White, and Claudia G.
Wiedemann, *Cell Biology: A Short Course*, 2nd ed. (2004), chapter 2, "Lipids" and Fig. 2.19,
supports ester atom accounting. Chapter 2, "Out of the Sweet Comes Forth Strength" and Fig. 2.10,
contrasts the geometry of alpha(1-4) bonds in glycogen with beta(1-4) bonds in cellulose. The same
alpha(1-4) comparison applies to amylose. George Johnson, *The Living World*, 3rd ed. (2002),
section 24.5, verifies the role of salivary amylase. A. D. Smith et al., eds., *Oxford Dictionary
of Biochemistry and Molecular Biology*, revised ed. (2000), "diacylglycerol O-acyltransferase,"
describes acyl-CoA as a donor in the final ester-forming step. The local copies are in the
`biol301/old/cell_biology/`, `biol301/old/general_biology/`, and `biol301/old/molecular_biology/`
textbook collections.

### 1BNA paired nucleotides on 05C

`Bases Pair Across The DNA Helix` replaces the OpenStax Figure 3.32 inset
`openstax-3-32.jpg` with the full Voss Lab Protein Structure Animator 1BNA WebP,
`assets/lect05c-nucleic/1bna-paired-bases.animated.webp` (SHA-256
`fdc2c73fa03ac94a012b985afda2d68e773d8b008e423b34231f3efd0f66f1ec`). The
virtual `.animated.gif` reference asks the slide build to convert the sibling WebP; no GIF
is stored. Credit on the slide identifies the CC BY 4.0 animation, GIF conversion, and CC0
[PDB 1BNA](https://www.rcsb.org/structure/1BNA) data.

The solo cue asks where the strands meet: complementary bases face each other inside the
helix. Blue and gold identify the strands; the moving pink band highlights paired nucleotides,
not physical motion or a reaction. This space-filling model does not label individual bases,
sugar carbons, or hydrogen bonds; slide text supplies those relationships. Its opening frame
shows both strands even before the pink band appears, so the PDF still supports the cue.

The full 160-frame, 16 fps, approximately 10-second transparent animation is copied unchanged
from `protein-structure-animator/output/showcase/1BNA/animation.webp`, not the shortened
README preview. Its input `output/inputs/1BNA.cif` SHA-256 is
`76d550f32963de46f4f3c63caacb530f91a24f333fbc4312766d240b14e8cf30`; selected CIF
SHA-256 is `0d0d63897a9dafcf50f64f714639ab7b3989932f1111addc724fc0cf5ebaf3df`
(486 atoms). The renderer executable SHA-256 was
`1ebc120a1fcd80ed35610c06551a857f15498c03a844b3362200bf74a59ec70f`.
The animator's showcase notes report complementary selections on opposite strands, positive
occupancy, and omitted waters; coordinates stay fixed. To regenerate from the animator root
after its documented input download, set `illustrate` to the native renderer executable and run
`source source_me.sh && python3 builders/build_dna.py --illustrate "$illustrate"`.
Sampled frames 0, 40, 80, and 120 were inspected; assembled ODP and PDF remain for manager review.
