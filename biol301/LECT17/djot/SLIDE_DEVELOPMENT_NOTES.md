# Lecture 17 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

Practice: [Unit 3 student pages](../../practice/UNIT_3_STUDENT.md) and
[worked key](../../practice/UNIT_3_KEY.md). No close Biology Problems item is listed for either
lecture in the Spring 2027 match map.

## [17A announcements](lect17a-2027_biol301_announcements.djot)

This template is separate from the academic decks. `REPLACEME` lines are placeholders.

## [17B Genome Sizes](lect17b-genome_sizes.djot)

The two opening claims connect 17B's comparison of DNA quantities to 17C's question about the
carrier of a trait. OpenStax *Biology 2e* 17.2-17.3 gives mapping/sequence context; section 17.5
supports the distinction between genomes and protein sets. Campbell *Biology* 12e, Concepts 21.3
and 21.4, benchmarks genome size, gene count, and noncoding sequence. Neither textbook supplies
the current slide counts.

### Assembly numbers and denominator

The activity asks students to commit for 45 seconds, compare for 60, and revise for 20. Valid
counterexamples compare the human reference with corn or rice using both columns. Yeast and
plants give useful examples that follow the stated trend without establishing a general rule.
The source column in the activity is approximate assembled length, a reference sequence proxy
for haploid DNA amount. It includes gaps where present; assembly units and evidence differ by
record. Annotations count the named site's reported protein-coding gene category. Only the last
three rows use NCBI's pipeline. Sequence contents and annotation criteria differ among these
snapshots. They do not establish a universal species ranking, genome complexity, or the causes
of length differences. External records checked December 23, 2026.

| Reference | Approximate length and source | Protein-coding gene counts and source |
| --- | --- | --- |
| *Saccharomyces cerevisiae*, S288C R64-1-1, GCA_000146045.2 (2011 assembly) | 12.2 Mbp; 12,157,105 bp Golden Path Length in Ensembl Fungi | 6,600 coding genes; SGD import, [Ensembl Fungi release 63 (2026)](https://jun2026-fungi.ensembl.org/Saccharomyces_cerevisiae/Info/Annotation) |
| *Oryza sativa* Japonica Group, Nipponbare IRGSP-1.0, GCF_001433935.1 (2015) | 374 Mbp; [Genome Warehouse record](https://ngdc.cncb.ac.cn/gwh/ncbi_assembly/55080/show) gives 374,422,835 bp for paired assembly GCA_001433935.1 | 27,912; [NCBI RefSeq annotation 101 (2016)](https://www.ncbi.nlm.nih.gov/refseq/annotation_euk/Oryza_sativa_Japonica_Group/101/) |
| *Zea mays*, B73 RefGen_v4, GCF_000005005.2 (2017) | 2,100 Mbp; [Genome Warehouse record](https://ngdc.cncb.ac.cn/gwh/ncbi_assembly/55201/show) gives 2,134,373,047 bp for paired GenBank assembly GCA_000005005.6 | 37,380; [NCBI RefSeq annotation 101 (2017)](https://www.ncbi.nlm.nih.gov/refseq/annotation_euk/Zea_mays/101/) |
| *Homo sapiens*, GRCh38.p14 Primary Assembly, GCF_000001405.40 (2022) | 3,100 Mbp rounded from 3,099,734,149 bp, primary assembly total in [GRC assembly statistics](https://www.ncbi.nlm.nih.gov/grc/human/data?asm=GRCh38.p14) | 19,853; [NCBI RefSeq annotation 110 (2022)](https://www.ncbi.nlm.nih.gov/refseq/annotation_euk/Homo_sapiens/110/), Primary Assembly column. The full assembly column reports 20,024. |

The earlier slide 27's 3,080 Mbp human, 2,300 corn, and 420 rice estimates and the previous
historical tables and timeline used different records or did not identify their source. The
historical 22,333 plotted human count and the spreadsheet's 20,338 were distinct values. Spring
2024's archive gives neither a creator nor a method for the chart. The deck retires those numbers
and the historical charts from the teaching comparison. The new slide set uses one internally
consistent group for human/corn/rice, and identifies any outside comparison by its own source
and method. The length differences between GenBank and RefSeq for the paired crop records do
not change these rounded comparisons.

Practice p. 37 uses a distinct historical exercise on yeast, soybean, and Norway spruce. Its
year, evidence category, and numbers must travel together. The published estimate of 5,885
potential protein-encoding yeast genes is from [Goffeau et al. (1996)](https://pubmed.ncbi.nlm.nih.gov/8849441/).
If retaining the older 6,294 yeast value, its traceable context is the predicted-protein dataset
in Table 1 of [Schwartz et al. (2001)](https://genome.cshlp.org/content/11/5/703), not Goffeau's
coding annotation. Soybean's 1,115 Mbp is the genome size [reported by Ensembl Plants](https://jun2026-plants.ensembl.org/Glycine_max/Info/Index),
and 46,430 is [Schmutz et al.'s](https://www.ars.usda.gov/research/publications/publication/?seqNo115=246548)
protein-coding prediction count. Norway spruce's 19.6 Gbp and 28,354 **well-supported** loci
are from [Nystedt et al. (2013)](https://www.diva-portal.org/smash/get/diva2%3A636198/FULLTEXT01.pdf).
Those criteria differ, so students may compare the reported values without inferring true counts.

### Chromosome counts and DNA amount

*Human and Mouse Chromosome Sets* uses an original museum-caption check with the course rod
diagram. Students trace 15% to the difference in chromosome counts relative to the mouse count.
They identify total base pairs per complete set as the measure for a genome-size comparison.
The learning target comes from Robert F. Schleif, *Genetics and Molecular Biology*, 2nd ed.
(Johns Hopkins University Press, 1993), chapter 2, "Nucleic Acid and Chromosome Structure,"
problem 2.3 (`Genetics_and_Molecular_Biology-1993.md`, lines 2284-2285). Schleif's problem uses
base-pair count to estimate DNA length.

### Figure sources and roles

- `17B-slide-52.drawn.svg`, *Feedback: More DNA, Fewer Genes*. Original course chart by Codex
  for BIOL 301; transparent vector bars drawn from the three NCBI annotation reports above,
  with a zero baseline and proportional lengths. No external chart or raster. The preceding
  native table includes the separate Ensembl yeast row. The old chart is inactive.
- `17B-slide-18.drawn.svg`, *Human and Mouse Chromosome Sets*. Original course vector by Codex
  for BIOL 301. The 46 and 40 diploid counts are typical values, verified in the comparative
  evidence of [Damas et al. (2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9550189/).
  Equal-sized unbanded rods count chromosomes and pair grouping. They omit actual banding,
  lengths, and morphology. Robertsonian variation means 40 is not universal in house mice.
  The old banded drawing is inactive.
- `17B-slide-36.drawn.svg`, *What Is the Denominator?*. Original course vector by Codex for
  BIOL 301, revised from its numbered course candidate. Shared numbers stipulate a match in
  this hypothetical gene example, with the same teal for matched IDs 1-3 and gray for unmatched
  4-5. The separate eight-position alignment uses different labels and has one mismatch.
  The next slide exposes the answers in native text: three genes out of four from A, and seven
  matching positions out of eight. There are five distinct IDs across both sets, so a union-of-
  IDs question would give 3/5. Real gene comparisons need a biological match criterion; real
  base-identity comparisons need defined alignments. Original art within this project; no
  inferred public license. The old unsourced species-percentage graphic is inactive.
- `17B-slide-16.svg`, *Human Chromosome 2 Fusion*. Existing course schematic by Codex. The
  observed head-to-head internal telomere-like repeats in [IJdo et al. (1991)](https://pmc.ncbi.nlm.nih.gov/articles/PMC52649/)
  support ancestral fusion. The figure is a model, and chromosome fusion can change sequence
  at the join. The new slide separates the observed sequence and the inferred history.
- `variant-41-sample-report.svg`, *Which Part of the Report Was Measured?*. Existing course art
  by Codex. The genotype and sample ID are fictional. Selected marker calls remain fixed in
  the hypothetical, while a changed reference panel can change the ancestry estimate. Reports
  can have health interpretations, and privacy depends on who has access to the data. No clinical
  recommendations and no current service- or company-specific claims are made.
- `species-lepidosiren-paradoxa.jpg`, *A Lungfish Has How Much DNA?*. JSutton93, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:South_American_lungfish_(Lepidosiren_paradoxa).jpg),
  CC BY-SA 4.0. Scaled on slide, no additional edits. [Schartl et al. (2024)](https://www.nature.com/articles/s41586-024-07830-1)
  estimate 91 Gbp and identify repeat-rich intervening regions and introns as drivers of the
  unusually large genome. The photo identifies the species and does not measure genome size.
- *One Ant, One Chromosome Set*. The low chromosome count from [Crosland and Crozier (1986)](https://pubmed.ncbi.nlm.nih.gov/17839565/)
  is now assigned to _M. croslandi_ in [Taylor's species description](https://zenodo.org/record/24844/files/2836.pdf).
  The former photo depicts a relative in the species complex. It remains a source asset and the
  new slide omits it to keep the exact species unambiguous.

The named study slides retain the 1995 bacterial-genome and 1990-2003 Human Genome Project
milestones and distinguish approximate human identity estimates (single-base agreement versus
broader reference matching) using the [NHGRI genomic variation fact sheet](https://www.genome.gov/about-genomics/educational-resources/fact-sheets/human-genomic-variation).
The approximately 1.5% coding-sequence scale is a fraction of bases, not of genes or function.
Older category lists and gene/protein estimates without traceable definitions have been retired.

## Objective check 17B

Physical slide 9 asks students for two reasons before the reveal. Slide 8's lungfish provides
the repeat-rich DNA example. Muscle and nerve cells illustrate how the same gene set yields
different expressed products. The feedback asks for a defined trait and a direct measure to
justify a comparison of complexity. Use 20 seconds to write, 10 to compare or check alone,
and 10 to revise within the existing explanation. The calculation on slide 11 immediately
reuses the distinction between what was counted and what a claim requires. Unit 3 p. 37 applies
the distinction to a different set of genome reports.

T. A. Brown, *Genomes*, 2nd ed. (2002), section 2.1.1, "Genomes of eukaryotes," Figure 2.2,
compares equal-length segments with different gene densities, introns, and repeats. Section
3.1, "Genome Expression in Outline," links the subset of genes a cell uses to its protein
repertoire. Slide 9 is native text. The prior lungfish visual is the credited photograph above.

## [17C History of DNA](lect17c-dna_major_experiments.djot)

OpenStax *Biology 2e* 14.1 and Campbell *Biology* 12e, Concept 16.1, provide general-biology
context. The sequence separates the heritable observation from the identity inference in each
study. Students reconstruct the significance of recovery of living S from Griffith's controls,
then explain the role of intact DNA using the complete-material comparison, then predict and
read T2 tracer distributions. Methods are represented through the reported observations and
what each label tracked.

[Griffith (1928)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2167760/) supports a change of type.
[Avery, MacLeod, and McCarty (1944)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2135445/) describes
transmissible changes and a highly purified, DNA-rich active fraction, and the candidate table is
a teaching summary of multiple comparisons. DNA activity loss establishes necessity under the
comparison, while composition and trait persistence strengthen the identity inference. In T2,
[Hershey and Chase (1952)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2147348/) found most DNA-related
phosphorus in the cell-associated fraction, most sulfur outside, and parental phosphorus in
progeny with very little parental sulfur. Prefer distribution language over absolute separation.
The phage protein coat still participates in infection. The three studies address their own
systems. [NHGRI's timeline](https://www.genome.gov/25520232/online-education-kit-1869-dna-first-isolated)
supports the Miescher date and terminology.

### T2 progeny check

Physical slide 23 replaces the walk through the results with a claim for each sample. Give
30 seconds to write, 25 to compare or underline the supporting observations, and 15 to revise
after the reveal. Most DNA tracer with cells and most protein tracer outside support DNA entry.
Recovering appreciable parental DNA tracer and very little parental protein tracer in the
progeny provides the link to inheritance.
The tracer follows labeled material. Use slides 24-25 to ask what progeny signal would favor
protein in the counterfactual. Appreciable parental sulfur-35 and very little phosphorus-32
would strengthen the protein model in that hypothetical.

Benjamin Lewin, *Genes IX* (2008), chapter 1, “DNA Is the Genetic Material of Viruses,”
describes the separate cell-associated and progeny measurements and compares the parental
tracers in each. Elizabeth F. Barkley and Claire Howell Major, *Interactive Lecturing* (2018),
ALT 19, informs the individual commitment and comparison before feedback.

### Figure sources and roles

- `griffith-stage-1.svg` through `griffith-stage-5.svg`, *Live S* through *Living S Recovered*.
  Course-redrawn vectors by Codex based on [OpenStax Biology 2e, 14.1](https://openstax.org/books/biology-2e/pages/14-1-historical-basis-of-modern-understanding),
  Figure 14.3, credited to A. Rao, K. Ryan and A. Tag (Texas A&M). The cumulative sequence preserves the three controls, mixture result, and recovered
  living S. The captions and alternate text now state the intended observation. CC BY-NC-SA 4.0.
- `hershey-chase-labels.drawn.svg`, `hershey-chase-separation.drawn.svg`, and
  `hershey-chase-results.drawn.svg`, *Two Tracers*, *Two Locations*, and *Two Readouts*. Existing
  course-redrawn vectors by Codex based on the same section, Figure 14.4. Only the labels precede
  the student prediction. The observation slides retain the DNA/protein locations and display
  the differences as distributions. CC BY-NC-SA 4.0.
- `t2-phage-cycle.drawn.svg`, *T2 Phage in Context* (17C, slide 28). Course drawing by Codex based on
  [OpenStax Biology 2e, 21.2](https://openstax.org/books/biology-2e/pages/21-2-virus-infections-and-hosts),
  Figure 21.10. The schematic distinguishes attachment from DNA entry, shows new parts inside
  the cell, and shows assembled phages as the cell opens. This study-route slide follows the
  tracer prediction. CC BY-NC-SA 4.0.
- `t2-phage-micrograph-cc.jpg`, *A Virus With Two Candidates*. SnaxMikn, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Enterobacteria_phage_T2_transmission_electron_micrograph.jpg),
  CC BY-SA 4.0. JPEG unchanged; the 100 nm scale bar remains part of the micrograph.
