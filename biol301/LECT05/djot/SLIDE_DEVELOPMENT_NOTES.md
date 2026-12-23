# Lecture 05 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

OpenStax, *Biology 2e*, senior contributing authors Mary Ann Clark, Jung Choi, and Matthew
Douglas (2018), Chapter 3 Sections 3.1-3.5, supplies context for synthesis, hydrolysis, and the
four macromolecule groups. Elizabeth F. Barkley and Claire Howell Major (2018), *Interactive
Lecturing: A Handbook for College Faculty*, Chapter 2, "Integrating Lectures and Active Learning,"
section "Asking Students Questions," describes individual response, peer discussion, and another
response. The two in-class tasks use that sequence as a teaching design choice. Their timings and
prompts are local decisions.

## [lect05a-2027_biol301_announcements.djot](lect05a-2027_biol301_announcements.djot)

The dated announcements deck remains a course and schedule deck, not chapter instruction.

## [lect05c-nucleic.djot](lect05c-nucleic.djot)

Coverage follows OpenStax 3.5, "Nucleic Acids": nucleotide components, purine and pyrimidine
bases, ribose and deoxyribose, nucleotide uses, 5'-to-3' phosphodiester linkage, chain direction,
and DNA/RNA distinctions. This deck covers nucleotide structure and information roles. It does
not teach the later replication and gene-expression mechanisms in detail.

"Audit Four Nucleotide Labels" gives 60 seconds for individual matching, 60 seconds for pair
comparison, and 30 seconds for revision before adjacent feedback. The nucleotide-component clue
uses `problems/multiple_choice_statements/biochemistry/nucleotide_components.yml`. The vocabulary
is supported by `problems/matching_sets/biochemistry/macromolecules-biol301.yml`. The in-class
BPQ adaptation has visible Neil R. Voss, *Biology Problems* (CC BY 4.0) credit.

The local source is `biol301/old/Current-Unit_1-Spring_2024/lect05c-nucleic.pdf`.
Pages 4-6 support restored step titles, arrows, molecules, and outcomes in the gene-expression
overview. Pages 13, 16, and 18-19 support component and terminology labels. Pages 24-28 support
chain direction and antiparallel strands. Page 29 supports the DNA/tRNA comparison. On source
page 21, the original chain diagram labels the strand ends, 1'/3'/5' sugar positions, and
nucleoside, base, sugar, and phosphate. The following caption makes those distinctions explicit
and explains that an incoming nucleotide's 5' phosphate joins the growing chain's 3' hydroxyl
with two phosphates released as pyrophosphate.

Slides 20-21 retain the original sugar comparison from old PDF page 16 (source slide 16), with
the deoxyribose and ribose image order switched between slides to prompt attention to the 2'
group (H versus OH). Slide 21 asks students to compare ten free ribose molecules with ten free
deoxyribose molecules and identify which set has more oxygen atoms and by how many. The original
`image_009.jpg` and `image_010.jpg` remain in the asset folder.
The import report identifies the figure as Figure 5.24c; no new source attribution is inferred.

Slide 22 replaces the original nomenclature-table image (`image_011.jpg`, retained in the asset
folder) with an editable four-column table preserving its original facts. Synonyms are in teacher
notes.

Slide 23 keeps the ATP image at the bottom unchanged. The uncredited inherited top image
`image_012.jpg` is retained in the asset folder and replaced on the slide by the original
`modified-bases.drawn.svg` artwork. Its manually laid-out molecular graphs, derived from Ferrum,
show N6-methyladenine, N2-methylguanine, 5-methylcytosine, and 5-hydroxymethylcytosine; magenta
groups mark modification sites. The structures were checked against the previous archive.

The unchanged OpenStax Figure 3.31 on the nucleotide slide is the exact `word/media/rId28.so`
member from `biol301/old/OpenStax/biology-2e/3-5-nucleic-acids.docx`. The replaced crop,
`nucleotide-components-openstax.svg`, remains in the asset folder. The visible credit is OpenStax,
*Biology 2e* (CC BY-NC-SA 4.0); the figure number is recorded here for provenance, not on the
slide. `image_017` is the separate antiparallel-strand diagram retained in its existing placements.
The sugar-comparison sequence and slides 22-23 are documented above.

The ATP slide replaces the inherited bottom-right `image_013.jpg` with an unchanged copy of
OpenStax *Biology 2e*, section 6.4, Figure 6.13. Its source path is
`biol301/LECT10/djot/assets/lect10b-energy/openstax-atp-figure-6-13.jpg`; SHA-256 is
`fd03f4a0d3bdfcf1da066ad7e85359e1d357731b70baf8a628775379cd5db69c`. The source is recorded as
Figure 6.13 in `_temp/biol301_refresh/os_text/figure_media.tsv` (row 378), described as ATP with
an adenosine backbone and three phosphate groups. It is also listed in
`_temp/biol301_refresh/book-contact/figure_index.tsv` (row 152) with the same digest. The visible
ATP citation applies to this bottom-right figure. The replaced `image_013.jpg` itself prints
"Figure 4-6 part 1," *Biochemistry, Sixth Edition*, and identifies 2007 W.H. Freeman and Company
as the copyright holder. The top-right `image_012.jpg` comes from the course archive; it has no
legible source credit, and its reuse rights are unverified. The ATP citation applies only to the
bottom figure and does not credit the archived top image or the new modified-bases artwork.

## [lect05d-chap5_summary.djot](lect05d-chap5_summary.djot)

This summary deck maps to OpenStax Chapter 3 Sections 3.1 "Synthesis of Biological
Macromolecules," 3.2 "Carbohydrates," 3.3 "Lipids," 3.4 "Proteins," and 3.5 "Nucleic Acids."
It revisits the four families, polymer formation and hydrolysis, structures, and biological roles.
Despite its filename, the title slide says "Summary" and "Chapter 3." OpenStax is a reference
for the learning objectives, not part of the title. The retained topics include the
nucleotide-labeling prompt, original multiple-choice questions and answer letters, A-G structure
classification, and summary.

"Which of These Structures Are Lipids?" gives 60 seconds for individual A-G classification,
90 seconds for partner comparison and revision, then feedback. "Four Evidence Cards, One Claim
to Repair" is a complementary BPQ adaptation: students classify from whole-structure evidence,
identify the flawed claim, compare, and revise. Its source is
`problems/matching_sets/biochemistry/macromolecules-biol301.yml`. The credit is visible on the
slide. The new Summary reviews family structure/function, common linkages, DNA/RNA roles, and
classification from multiple clues.

The local source is the archived
`biol301/old/Current-Unit_1-Spring_2024/lect05d-chap5_summary.pdf`.
Page 11 supports the restored glycerol/palmitic-acid triglyceride reaction labels. Pages 15-16
show A-G and identify A/C/D as glucose, B as steroid, E as fat/triglyceride, and F/G as fatty
acids. The A-G image sequence and all 14 prompt/feedback placements are retained. The four small
legacy summary-table screenshots were replaced with native Djot tables so the text is readable:
`image_001.jpg` remains in the asset folder as provenance for the carbohydrate table,
`image_002.jpg` for lipids, `image_003.jpg` for proteins, and `image_004.jpg` for nucleic acids.
The carbohydrate table retains glucose and fructose, lactose and sucrose, and the examples and
roles of cellulose, starch, glycogen, and chitin. The lipid table retains fats/oils,
phospholipids, and steroids, including the membrane bilayer role and amphipathic head/tail
pattern. The protein table retains the 20 amino-acid types, all six example groups, and their
functions. The nucleic-acid table retains DNA/RNA sugars, bases, usual strandedness, and roles.
Each replacement cites OpenStax *Biology 2e* section 3.2, 3.3, 3.4, or 3.5, respectively.

The source notes associate `image_001.jpg` through `image_004.jpg` with legacy textbook IDs
5.UN03-5.UN06; the historical publisher is unverified. The source PDF shows no visible reuse or
license credit. No new OpenStax figure was added, and no new OpenStax image credit was asserted
for those legacy images.
Their original figure rights remain unconfirmed. The two macromolecule comparison tables now
share their column widths, and the carbohydrate monomer label is singular, avoiding the split
word in the prior rendering. Summary and key takeaways now distinguish polysaccharides from
monosaccharides and disaccharides when describing polymers.

The dehydration question was checked against the source answer D and now identifies nucleic
acids, with phosphodiester linkage and paired phosphate release rather than water. The labeling
question distinguishes guanine, which can label both DNA and RNA but not phospholipids, from
thymidine, which labels DNA but not RNA. The macromolecule table distinguishes the carbohydrate
family from polymers and describes glycerol and
fatty acids as fat components rather than universal lipid monomers. It also qualifies the
simple-carbohydrate formula and lipid element statements to avoid overgeneralizing.
