# Lecture 18 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

Practice materials: [UNIT_3_STUDENT.md](../../practice/UNIT_3_STUDENT.md) and
[UNIT_3_KEY.md](../../practice/UNIT_3_KEY.md). The revised cover and slide 2 in each deck, and
the final practice versions, define current scope and task wording.

## [lect18a-2027_biol301_announcements.djot](lect18a-2027_biol301_announcements.djot)

This file is an announcements template. Agenda, observance, weather, icebreaker, next-class,
course-content, and announcement slides still contain `REPLACEME` instructions. It supplies no
settled OpenStax reading or content activity; do not treat template prompts as course facts.

## [lect18b-common_lecture-dna_structure_story.djot](lect18b-common_lecture-dna_structure_story.djot)

Slide 2 cites OpenStax *Biology 2e* sections 14.1, *Historical Basis of Modern Understanding*,
and 14.2, *DNA Structure and Sequencing*. Use 14.1 for Chargaff's equalities and the historical
evidence sequence; use 14.2 for complementary purine-pyrimidine pairing, constant helix width,
and structure. These readings support the stated concepts, not every disputed detail of the
historical narrative.

The in-slide Chargaff calculation asks for an individual written commitment (60 seconds), partner
comparison (45 seconds), and revision (30 seconds), followed by a worked reveal. The final
standalone practice supersedes the draft: given G = 22%, calculate A, T, and C with arithmetic;
work alone 2 minutes, compare 2 minutes, revise 1 minute. Feedback checks A + T + G + C = 100%,
A = T, and G = C; the key gives 28%, 28%, 22%, and 22%. The adapted task form comes from the
Biology Problems project `problems/molecular_biology-problems/chargaff_dna_percent.py` and is
credited to Neil R. Voss, *Biology Problems*, CC BY 4.0. No new borrowed figure was added; retained
art and its existing credits remain in `assets/lect18b-common_lecture-dna_structure_story/`.

Slides 26 and 32-34 connect pairing specificity to the X-ray width constraint and Chargaff's
equalities. The original `image_018.jpg` was checked visually: its upper pair is A (left) with T
(right) and shows two dotted hydrogen bonds; its lower pair is G (left) with C (right) and shows
three. The displayed counts are for each standard pair in complete double-stranded DNA.

Keep the revised Franklin discussion specific: Photo 51 supports a helix; other measurements and
collaborators' evidence constrain strand number and dimensions. Franklin and Gosling's X-ray
findings appeared alongside the Watson-Crick model in Nature in 1953. Her contributions received
uneven recognition; documented exchanges do not settle permission or consent. Do not repeat the
older claims that her work was uncredited for decades, first made known by the 1968 memoir, or
shared without her knowledge. The revised chronology separates Photo 51 exposure (May 2) from
development (May 6); its exact archival handoff and submission dates remain unverified.

## [lect18c-dna_replication.djot](lect18c-dna_replication.djot)

Slide 2 cites sections 14.3-14.6: *Basics of DNA Replication*, *DNA Replication in Prokaryotes*,
*DNA Replication in Eukaryotes*, and *DNA Repair*. They support replication models, fork mechanics,
bacterial and eukaryotic examples, telomere replication, proofreading, and DNA repair. Section
14.6 is also named in feedback and figure citations.

The in-class strand-direction task gives 2 minutes to draw and label, 2 minutes to compare, and
then asks for revision; adjacent feedback traces 5' to 3' polymerase extension. Final practice
uses a bacterial four-protein fork-triage case: match helicase, single-strand binding protein,
primase, and ligase to observations; work 3 minutes alone, compare 3 minutes, revise/defend
2 minutes. Feedback separates opening the duplex, stabilizing open strands, starting synthesis,
and joining fragments. It adapts `problems/matching_sets/molecular_biology/dna_replication_enzymes-biol_301.yml`
from the Biology Problems project and is credited to Neil R. Voss, *Biology Problems*, CC BY 4.0;
the student task also credits OpenStax *Biology 2e*, CC BY-NC-SA 4.0.

Slides 37-38 pair the original vector schematics `assets/lect18c-dna_replication/fork-prompt.drawn.svg`
and `assets/lect18c-dna_replication/fork-check.drawn.svg`: the prompt leaves new strands blank,
and the check shows their directions and ends. OpenStax *Biology 2e* Section 14.4, *DNA Replication
in Prokaryotes*, supplies the conceptual source for antiparallel template reading and synthesis,
continuous leading-strand synthesis, and lagging-strand Okazaki fragments; neither schematic
reproduces OpenStax artwork.

Recovered figures are live assets under `assets/lect18c-dna_replication/`, including
`lect18c-page-07.svg` through `lect18c-page-24.svg` and later page-specific SVGs. Their source
locators are the same-numbered pages in the archived Spring 2024 lecture PDF
`../../old/Current-Unit_3-Spring_2024/lect18c-dna_replication.pdf`. Campbell figures
retain printed Pearson credits where present; a figure match or accompanying OpenStax text credit
does not grant figure reuse rights. The original artwork retained from archived PDF pages 65, 67,
and 68 has no identified creator or printed art credit; its current citations identify the 2024
lecture page as provenance and leave the art source/license unresolved. The corrected page-specific
attributions on these figures separate OpenStax text credit from artwork provenance.

Slides 79-80 restore Campbell figures 16.19-2 and 16.19-3 from archived Spring 2024 Lecture 18C
PDF pages 76-77. Each SVG is cropped to the diagram and retains the original strand-end and enzyme
labels; the existing Campbell/Pearson art credit remains on both slides.

## [lect18d-telomeres_packaging.djot](lect18d-telomeres_packaging.djot)

Slide 2 cites OpenStax sections 14.2, *DNA Structure and Sequencing* (subsection *DNA Packaging in
Cells*), 14.3, *DNA Replication*, and 14.5, *DNA Replication in Eukaryotes*. Section 14.2 supports
compaction and packaging levels; sections 14.3 and 14.5 support replication and telomere
replication. The claim that the same post-replication chromosome contains no more DNA at the later
observation depends on the task's stated timing and no-synthesis condition.

Slides 6-7 deliberately hold the explanation until after students inspect the full-screen
chromosome-end diagram: slide 6 asks where the gap remains, and slide 7 reuses that figure for the
gap interpretation and feedback.

The opening telomere sequence describes repeat DNA as a buffer against gene loss, then explains
that unmaintained shortening can eventually expose chromosome ends to damage, instability, or
cell-cycle arrest. Germline, early-development, cancer, and aging claims are qualified rather than
presented as universal outcomes or a simple aging clock. Slide 4 keeps the age cartoon but states
that telomere length varies among people of the same age, with notes prompting discussion of the
population trend and individual overlap.

The in-slide "Same DNA, Tighter Packaging?" prompt gives 90 seconds for an individual claim and
reason, then 90 seconds to compare/revise before feedback. Final practice asks for a corrected
2-3 sentence caption using the timing evidence: 2 minutes alone, 3 minutes with a partner, then
1 minute to revise. No close BPQ match is listed for telomeres or chromatin packaging; no project
path or BPQ credit applies.

Slide 10 restores the 1 micrometer scale bar with a crop of only the chromosome micrograph and
scale bar from archived Spring 2024 Lecture 18D PDF page 8,
`../../old/Current-Unit_3-Spring_2024/lect18d-telomeres_packaging.pdf`. The original image remains
unchanged; the printed 2011 Pearson Education credit is recorded on the slide. Students describe
where the bright signals sit relative to the chromosome bodies before feedback identifies the end pattern
with telomere locations. The still image shows location, not shortening over time.

Slides 20-22 retain the original packaging illustrations and group their 2-, 10-, 30-, 300-,
700-, and 1,400-nm labels by scale and structure. They identify this hierarchy as the classic
textbook model. The qualification is based on OpenStax 14.2, *DNA Structure and Sequencing*,
subsection *DNA Packaging in Cells* (senior contributing authors Mary Ann Clark, Jung Choi, and
Matthew Douglas; 2018), and ChromEMT, which found disordered 5- to 24-nm chromatin chains in the
cells examined, including mitotic chromosomes: Ou et al., "ChromEMT: Visualizing 3D chromatin
structure and compaction in interphase and mitotic cells," *Science* (2017),
https://pubmed.ncbi.nlm.nih.gov/28751582/. The same model framing was added to the adjacent
loop-domain description, the structure-order question, feedback, and summary; its answer order
and the existing ChatGPT attribution remain. The original 2024 PDF and current contact sheets
were checked for slides 20-22; the embedded Pearson and Wiley credits remain in the images.

Recovered live artwork includes
`assets/lect18d-telomeres_packaging/telomere-end-replication.svg`,
`assets/lect18d-telomeres_packaging/telomere-shortening-rounds.svg`,
and `assets/lect18d-telomeres_packaging/chromatin-and-chromosome.svg`,
from archived lecture PDF pages 5, 6, and 24. The first two source pages show no art credit; none
was inferred. The page-24 recovery retains `Copyright (c) 2006 Pearson Prentice Hall, Inc.`.
Other embedded Pearson art and credits remain in place. Credits and archival matching do not
establish broader reuse permission.
