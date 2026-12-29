# Lecture 24 development notes

[IMAGE_REPLACEMENT_CHECKLIST.md](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## Content currency

- **24C14.** The prompt starts with maintenance of an expression state through mitosis.
  The notes distinguish inheritance between generations, when many marks are reset.
  [NHGRI Epigenomics Fact Sheet](https://www.genome.gov/about-genomics/fact-sheets/Epigenomics-Fact-Sheet).
- **24C76.** The existing Neil R. Voss course drawing `splice24-sirna-target.svg`
  now explicitly identifies a target mRNA in the slide description. The prompt contrasts loss
  of mRNA available for translation with chromatin silencing at the transcribed locus.
- **24C77.** OpenAI Codex drew the original BIOL 301 `splice24-sirna-chromatin.drawn.svg`.
  In this fission yeast model, the RITS guide pairs with nascent RNA at pericentromeric
  repeats, followed by histone H3 lysine 9 methylation and local heterochromatin formation.
  [Creamer and Partridge (2011)](https://doi.org/10.1002/wrna.80).

## December 24, 2026 course artwork

OpenAI Codex drew these original BIOL 301 models. Placement numbers follow the current 24C Djot.

### Albumin and crystallin expression

- **24C:26.1 and 34.1.** `albumin-crystallin-control-elements.drawn.svg` introduces the enhancer,
  promoter and transcribed region, then asks students to compare the two enhancers. Both include S.
- **24C:35.1.** `albumin-crystallin-prediction.drawn.svg` supplies different liver and lens
  activator sets and the same enhancer sites. Give students 30 seconds to predict and 30 seconds
  to compare or recheck. Ask them to support their answer using the activator inventory and
  the matching enhancer sites.
- **24C:36.1.** `albumin-crystallin-reveal.drawn.svg` shows the four possible cell and gene
  pairings. All three sites are occupied at albumin in liver and crystallin in lens. Only S is
  occupied in each other pairing. The all-three rule and the high and low transcription
  outcomes are assumptions and results of this model.

The albumin and crystallin teaching case comes from the Campbell example used on Spring 2024
24C pp. 37-39. The drawing geometry and element sets were authored for this course. The
separate five-gene Biology Problems matching exercise reuses `enhance24-matching-genes.svg`
on 24C:37.1, 39.1, 40.1 and 78.1.
[OpenStax _Biology 2e_, section 16.4](https://openstax.org/books/biology-2e/pages/16-4-eukaryotic-transcription-gene-regulation).

The earlier `enhance24-gene-control-elements.svg`, `enhance24-liver-expression.svg`, and
`enhance24-lens-expression.svg` placements are retired.

### RNA processing and transcript endpoints

- **24C:43.1, Alternative Splicing.** `rna-exon-inclusion.drawn.svg` aligns the exon positions
  in DNA and pre-mRNA. Compare the 1-2 junction in the 1-2-3 product with 1-3 in the product
  that skips exon 2.
- **24C:65.1, Primary RNA Processing.** `rna-primary-to-mature.drawn.svg` aligns the DNA map
  and capped precursor. Its mature product shows joined exons and a poly(A) tail at the new
  3&prime; end. The RNA fragment downstream of the cut is separate.
- **24C:68.1, Troponin T.** `rna-troponin-splice-choice.drawn.svg` shows mature block choices
  1-2-3-5 and 1-2-4-5 in a five-exon region. Dots mark continuation past each end of the region.
  Ask students to compare the 2-3 and 2-4 junctions, then contrast mutually exclusive blocks
  with the generic exon-skipping example on 43. Exon choices follow Watson et al.,
  _Molecular Biology of the Gene_, 7th ed. (2013), Fig. 14-14, also used in Spring 2024 24C p. 55.
- **24C:74.1, Alternative Poly-A Tailing.** `rna-alternative-cleavage.drawn.svg` aligns two
  marked cuts in the precursor to the DNA map. Only the later cut retains the hatched sequence
  in exon 3. Both products keep the same exon junctions and receive a tail at the cleavage end.
- **24C:75.1, Alternative Start Sites.** `rna-alternative-start.drawn.svg` traces each DNA start
  to its RNA cap. The earlier start adds a hatched exon 1 extension. Both products share the
  downstream junctions and 3&prime; cleavage site.

Spring 2024 24C pp. 47-49 and 57-58 supplied context for primary processing and variable
endpoints. [OpenStax _Biology 2e_, section 16.5](https://openstax.org/books/biology-2e/pages/16-5-eukaryotic-post-transcriptional-gene-regulation).

The retired `splice24-alternative-isoforms.svg`, `splice24-rna-processing.svg`,
`splice24-troponin-t.svg`, `splice24-poly-a-sites.svg`, and `splice24-start-sites.svg`
were course artwork by Neil R. Voss, CC BY 4.0. The current troponin T model uses numbered
blocks within the displayed region.

## Protein structure studies

- **24B:34.1, LacI bound to operator DNA.** The
  [BIOL 301 drawing](assets/lect24b-prok_gene_expression/laci-operator.drawn.svg) shows two LacI
  heads contacting a synthetic operator and two separate regulatory pockets in the protein
  cores. The deposited construct is an engineered dimer. The purple rings mark the locations
  of the bound anti-inducer ONPF (PDB ligand NPF), which favors the operator-bound state.
  The helix follows the modeled bend with simplified backbones and rungs.
  [PDB 1EFA](https://www.rcsb.org/structure/1EFA),
  [wwPDB CC0 coordinate policy](https://www.wwpdb.org/about/usage-policies),
  [Goodsell Oxillustrate](https://github.com/vosslab/goodsell-oxillustrate-rs),
  [Bell and Lewis (2000)](https://doi.org/10.1038/78907).
- Students compare the pockets with the DNA-binding heads and predict how a ligand might
  reduce operator binding at a distance. Allolactose lowers LacI affinity for the operator.
  The structure depicts ONPF, and the next operon model explains induction by allolactose.
  The existing adjacent operon models still supply the repressed and induced states.
- The drawing replaces `regul24-lac-repressor-pdb.png`, the unchanged Rich0 image
  [Lac repressor protein bound to DNA](https://commons.wikimedia.org/wiki/File:Lac_repressor_protein_bound_to_DNA.png),
  [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/).

## Active artwork credit inventory

The 24B entries use current Djot slide numbers. The 24C entries use headings and filenames. Artwork
credits identify image sources; concept readings, activity data, and factual references remain
separate. Course diagrams without documented individual creator or license are credited as course
artwork only.

- **24B course diagrams:** Slides 10, 12, 19, 21-23, 30, 33, 36-37, 41-43, 45-46, 53-55, 57-60, and 66 use course artwork. The ten active 2026 trp/lac schematics were newly authored by OpenAI Codex for BIOL 301 with `svg-creative-tools/illustrations/biol301/operons.py` and `svg_tools/operons.py`; the legacy artwork remains in the asset folder. Their concepts follow [OpenStax section 16.2](https://openstax.org/books/biology-2e/pages/16-2-prokaryotic-gene-regulation) and [Brown](https://www.ncbi.nlm.nih.gov/sites/books/NBK21115/?report=classic), which are concept sources, not figure licenses. The reproducibility and comparison records are in `_temp/recording/operons/report.md`; no personal license grant is asserted. The diagrams use schematic geometry, a single operator, and relative RNA counts; the lac-on state leaves CAP and glucose unspecified. The prediction graphics leave answers unassigned; the lactose-cleavage and X-Gal reaction drawings were authored for the course refresh, with no personal byline or license grant asserted.
  - **24B:34.1** uses an original BIOL 301 drawing from coordinate data. See [Protein structure studies](#protein-structure-studies).
- **24B external artwork.** 24B:16.1 uses OpenStax Figure 16.4. 24B:31.1 uses Figure 16.6. Both are from OpenStax, *Biology 2e*, CC BY-NC-SA 4.0 (NonCommercial, with ShareAlike applying to adaptations). The slide credits identify this license. [OpenStax book page](https://openstax.org/details/books/biology-2e).
  - **24B:48.1** uses Stefan Walkowski's (Navaho) unchanged "Blue-white test," CC BY-SA 4.0. [Commons source](https://commons.wikimedia.org/wiki/File:Blue-white_test.jpg).
  - **24B:65.1** uses NEUROtiker's unchanged "X-Gal.svg," public domain as a formula ineligible for copyright. [Commons source](https://commons.wikimedia.org/wiki/File:X-Gal.svg).
- **24C course diagrams:** The active `splice24-*` drawings from the earlier set credit
  Neil R. Voss, CC BY 4.0.
  The original credit is recorded in `_temp/biol301_refresh/public/full/24Csplice/notes.md`.
  See [Content currency](#content-currency) for the new chromatin silencing drawing.
  The `enhance24-matching-genes.svg` geometry and labels were authored by OpenAI Codex for
  BIOL 301. Its exercise data credit Neil R. Voss, Biology Problems, CC BY 4.0.
  The original artwork and exercise-data credits are recorded in `_temp/biol301_refresh/public/full/24Cenhancer/notes.md`.
  [Biology Problems exercise source](https://biologyproblems.org/),
  [license](https://biologyproblems.org/license/).
- **24C chromatin diagrams:** *Euchromatin and Heterochromatin*, *Histone Acetylation*,
  *Chromatin Structure Regulation*, and *Histone Tails and Chromatin Acetylation* use
  original BIOL 301 vectors from
  `illustrations.biol301.chromatin` in `svg-creative-tools` (December 23, 2026). The blue rail
  represents duplex DNA. The core and DNA path simplify an oblique view of Davey et al.,
  [PDB 1KX5](https://www.rcsb.org/structure/1KX5). These are original drawings based on
  [CC0 coordinate data](https://www.rcsb.org/pages/usage-policy). The tails, chemical marks
  and packing are schematic. Ac labels appear only in the acetylated view. The other marks
  distinguish histone tails from DNA cytosine.
- **24C nucleosome illustration:** *Nucleosomes* uses `chrom24-goodsell-nucleosome.tif`. David S. Goodsell, RCSB PDB, [Nucleosome](https://pdb101.rcsb.org/motm/7), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Pearson credits on former slides 43-44 and legacy images on former slides 50-53 refer to the earlier source.


## [lect24b-prok_gene_expression.djot](lect24b-prok_gene_expression.djot)

OpenStax, *Biology 2e*, sections 16.1 and 16.2 supports regulation of gene expression, operons,
repressible and inducible control, and CAP-cAMP activation. Section 16.2, "Prokaryotic Gene
Regulation," is the main reading for the _trp_ and _lac_ models. It does not make the abstract
output values in the activity empirical measurements.

"Use Output as Evidence" asks students to classify an abstract 8-to-1 transcription pattern.
Students write a claim and evidence for 1 minute, compare with a partner for 1 minute, then revise
or defend. The following feedback identifies the repressible/corepressor pattern and says the output
relationship alone does not establish direct molecular binding.
[UNIT_3_STUDENT.md](../../practice/UNIT_3_STUDENT.md) and
[UNIT_3_KEY.md](../../practice/UNIT_3_KEY.md) contain the related transfer practice and instructor
key.

No close Biology Problems question matches this operon focus; no BPQ item is adapted. Current 24B image placements and source-specific credits are listed above. Earlier Pearson figure and Fig. 18-2 credit notes refer to the archived slide source and do not describe the active artwork inventory.

Slide 10 uses the [original BIOL 301 isoleucine drawing](../../LECT11/djot/assets/lect11b-enzymes/isoleucine-feedback.drawn.svg)
from Lecture 11B. Students have 25 seconds to locate the usual binding site and predict the immediate
effect before one click reveals the answer. In this case, threonine deaminase still uses threonine
but has lost the ability to bind isoleucine. The usual allosteric slowdown is lost. The following
operon comparison shifts from activity of existing enzymes to regulation of enzyme production.
Tryptophan is the signal in the _trp_ example.

The original isoleucine case takes its theme of sensing a pathway's end product from Lodish et al.,
_Molecular Cell Biology_, 9th ed. (2021), chapter 10, "Biomembrane Structure," Review the Concepts
question 16. That exercise asks how a cholesterol biosynthesis enzyme senses cellular cholesterol
levels. The isoleucine case uses a different molecule, pathway, and mechanism and adds a prediction
about a selective loss of binding. This reference documents the teaching inspiration. The
slide credits the original course artwork.

An earlier pass replaced the incomplete Pearson figure with an unchanged copy of OpenStax
Figure 6.21, credited to A. Rao, K. Ryan, A. Tag, J. Hawkins, and S. Fletcher of Texas A&M and
OpenStax, _Biology 2e_ (CC BY-NC-SA 4.0). The superseded `feedback-inhibition-openstax-6-21.jpg`
and the earlier `feedback-inhibition.svg` remain in the 24B assets.

The two compact comparisons at 24B:16.1 and 24B:31.1 use exact extractions from
`biol301/old/OpenStax/biology-2e/16-2-prokaryotic-gene-regulation.docx`, section 16.2 of OpenStax
_Biology 2e_. Slide 16 uses source Figure 16.4, extracted from `word/media/rId28.so`
(`a64c984eece547f6695c83d7e8ce6c4e0a16fba47d8d854db350094398d1a093`). Slide 31 uses source Figure
16.6, extracted from `word/media/rId51.so`
(`3d88f9902c6caa14bad246009f34f879d7dd569c31f1061f24cf9df4f0e041d8`). Both SHA-256 digests match
`_temp/biol301_refresh/book-contact/figure_index.tsv`. The local OpenStax 2026 PDF identifies the
textbook content as CC BY-NC-SA 4.0. Both slides retain a visible OpenStax attribution, license, and
free-access credit, plus an unchanged-extraction notice. The captions carry no separate third-party figure credit. The slide 16 guide
follows the source image's top-to-bottom order: tryptophan activates the repressor as a corepressor,
then its absence leaves the repressor inactive and transcription unblocked. The slide 31 guide
separates allolactose relief of repression from CAP-cAMP support for transcription, and notes that
CAP-cAMP does not remove the repressor block in the fourth panel.

## Objective check 24B

**Slide 12, One Promoter, Three Genes.** Students spend 15 seconds sketching new RNA and
marking functional protein products, 10 seconds comparing or rechecking what the shared
promoter controls, and 5 seconds revising after one click. If initiation fails at the common
promoter, no new operon RNA is made. If the coding change affects only the middle protein's
activity, RNA still spans all three genes. Ribosomes translate the three coding regions
separately, and products 1 and 3 remain functional.

Benjamin Lewin, *Genes IX* (2008), §12.3, "Structural Gene Clusters Are Coordinately Controlled,"
and Fig. 12.4 show coordinated initiation of one transcript and separate products for the
three *lac* structural genes. The two predictions use the original BIOL 301
`regul24-operon-overview-2026.drawn.svg` as the baseline. Students next trace the RNA span on
the active *trp* map and later distinguish reporter activity from transcription.

On slides 44-46, students choose the strongest _lac_ condition and predict all four outputs
before the cue comparison and one-click key. They use CAP and repressor binding in the
existing original BIOL 301 `regul24-lac-cues-2026.drawn.svg`, then revise one prediction
or reason. A and D are off because the repressor blocks transcription. B is basal because
the operator is clear and CAP is unbound. C is strongest because the operator is clear
and CAP helps recruit RNA polymerase. The following plate example shifts the measured
outcome to enzyme activity.

Concept source for slides 44-46: Jeremy W. Dale and Simon F. Park, _Molecular Genetics of
Bacteria_, 4th ed. (2004), chapter 3, section 3.2.3, "Induction and Repression: Regulatory
Proteins," including "The lac operon" and "Catabolite repression." The key uses the
off/basal/strong conventions in the deck's simplified model.

Slides 62-63 now match three RNA-output patterns to control models. Use the summary
diagrams on 53-60 as quick visual references and spend 30 seconds of their recap narration
on the expanded check. Students write a model and a binding prediction for each record
(45 seconds), compare or check solo (20 seconds), then use the key (15 seconds) and revise
one prediction (10 seconds). The 8-to-1 result from slides 3-4 fits greater repressor
occupancy, as illustrated in the _trp_ recap. The _lac_ comparisons reuse A to B and B to C
from slides 44-46. They both increase transcription. Induction predicts less LacI binding
while CAP stays unbound. Positive control predicts more CAP-cAMP binding and increased RNA
polymerase recruitment with LacI still off the operator. The RNA values alone leave all
three binding predictions untested. Comparing the two increases helps students distinguish
their causes. The Dale and Park passages above ground the _lac_ comparisons. Benjamin
Lewin, *Genes IX* (2008), chapter 12, "The Operon," discusses the tryptophan example
and corepressors after Figure 12.6. The response and revision sequence follows Barkley and Major,
*Interactive Lecturing* (2018), "Asking Students Questions."

## [lect24c-euk_gene_expression_1.djot](lect24c-euk_gene_expression_1.djot)

OpenStax, *Biology 2e*, sections 16.1 and 16.3-16.5 supports differential expression, chromatin
accessibility and epigenetic regulation, transcription factors, enhancers, promoters, mediator, and
regulation at other stages. Section 16.4 supports the enhancer-activator model. Promoter DNA
methylation is described as often associated with reduced transcription, with effects depending on
genomic context; this is not a universal on/off rule. Maternal mechanisms and specific histone-mark
effects rely on the additional sources cited in the slides, not on a broader claim from these
OpenStax sections.

The two in-class color-set prompts use the visible all-elements-must-match puzzle rule. Cell 1: 90
seconds individual, 60 seconds comparison, 30 seconds revision; Cell 2: 60 seconds individual, 60
seconds comparison, 30 seconds revision. Each has an answer reveal and feedback. The model
explicitly omits chromatin, repressors, and other regulation. The adapted BPQ source is
`~/nsh/PROBLEMS/biology-problems/problems/molecular_biology-problems/enhancer_gene_expression.py`
(Neil R. Voss, Biology Problems, CC BY 4.0); the randomized generator output and artwork were not
copied. The standalone transfer task and key are in
[UNIT_3_STUDENT.md](../../practice/UNIT_3_STUDENT.md) and
[UNIT_3_KEY.md](../../practice/UNIT_3_KEY.md).

Older archive comparisons traced some previous 24C figures to Pearson pages, but those source-page crops are not the active course diagrams documented above. Current active artwork and source gaps are described in the credit inventory.

The RNA-processing sequence uses `splice24-nuclear-stages.svg`, `splice24-mrna-fates.svg`, and `splice24-regulation-summary.svg`. They connect chromatin access, transcription, RNA processing, mRNA degradation or translation, protein processing, and protein degradation. The figures are schematic and the regulatory and molecular activities can overlap. Neil R. Voss authored these diagrams under CC BY 4.0.

The lead-in, the Cell 1 and Cell 2 tasks, and the study block reuse `enhance24-matching-genes.svg`. The pattern data come from the cited Biology Problems exercise under CC BY 4.0; the diagram geometry and labels were authored by OpenAI Codex for BIOL 301, with no additional license grant asserted. The RNA-processing sequence uses `splice24-splice-comparisons.svg` to compare exon skipping and intron retention. OpenStax section 16.5 supports the concept.

### Tomato mRNA graph exercise

"Which Gene Shows Higher Expression?" and "Same Genes, Different Expression" follow "Different
Cells, Different RNA" and precede "Differential Gene Expression." Students compare the left
DXS1 and middle DXS2 bar tops in leaves and isolated stem hairs. DXS1 is taller in leaves, and
DXS2 is taller in the hairs. The switch links the figure to differential expression of the same
genes across tissues. The authors measured bulk tomato samples with RT-qPCR, normalized to RCE1
mRNA, and show standard errors. The measurements leave individual-cell expression, protein
amount, and the regulatory mechanism open. Allow 30 seconds to orient, 60 seconds to write,
60 seconds to compare or recheck solo, and 60 seconds for feedback and revision.

Source: Johannes A. Hofberger, Aldana M. Ramirez, Erik van den Bergh, Xinguang Zhu,
Harro J. Bouwmeester, Robert C. Schuurink, and M. Eric Schranz (2015), *Large-Scale Evolutionary
Analysis of Genes and Supergene Clusters from Terpenoid Modular Pathways Provides Insights into
Metabolic Diversification in Flowering Plants*, *PLOS ONE*,
[DOI 10.1371/journal.pone.0128808](https://doi.org/10.1371/journal.pone.0128808).
[Figure 7](https://doi.org/10.1371/journal.pone.0128808.g007) presents the authors' own tomato
measurements and has no separate credit or rights notice. The article's copyright statement
links to [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Both slides use the
[complete 1429 x 769 publisher PNG](https://journals.plos.org/plosone/article/figure/image?download=&id=10.1371%2Fjournal.pone.0128808.g007&size=large)
unchanged at `assets/lect24c-euk_gene_expression_1/hofberger-2015-tomato-dxs-expression-fig7.png`.

## Teaching sources and scope

The question-discussion-revision sequence follows the individual response, peer explanation, and
second response pattern described in Barkley and Major, *Interactive Lecturing* (2018), "Asking
Students Questions." Read the slides for their stated scope: the enhancer puzzle is a simplified
prediction exercise, and the OpenStax readings do not document every legacy mechanism or
illustration.

The blue-white plate at 24B:48.1 uses the unchanged 800 x 800 direct Commons original, SHA-256 `bd744b4926647392277eecdb6691f9d95ccae97a99f304eca0bab25b1cb65327`, by Stefan Walkowski (Navaho), CC BY-SA 4.0. The former 1280-pixel local derivative is retained but is no longer placed because its transformation was not established. See `_temp/recording/2425/report.md`.

## Objective check 24C

Physical slide 41 follows the two BPQ rounds on slides 39-40 and the initiation mechanism on
slides 28-29 and 31. Give 20 seconds for a written prediction, 20 seconds to compare reasons or
recheck, and 10 seconds after feedback to revise. Students compare two accessible copies of the
same locus. The activator binds the enhancer in both. With the activator-Mediator contact lost,
the model predicts less Pol II recruitment and less new RNA. Ask which step they could identify
from RNA alone, then connect the alternative explanation of DNA access to slide 42 and the
inaccessible-enhancer case in [Unit 3 practice](../../practice/UNIT_3_STUDENT.md#24c---same-genes-different-activators).

Harvey Lodish et al., *Molecular Cell Biology*, 7th ed. (2013), section 7.5, "Molecular Mechanisms
of Transcription Repression and Activation," pp. 320-321, explains how activator contact with
Mediator can support preinitiation complex assembly. Figures 7-38 and 7-39 show Mediator with Pol II
and the model of DNA-bound activators interacting with Mediator. The activity assumes that this
contact drives activation at the illustrated gene. Basal transcription may persist. Slide 41's
speaker notes also explain that repressors can reduce expression and that regulators can affect
chromatin. The solo response and comparison follow Barkley and Major, *Interactive Lecturing*
(2018), "Think-Pair-Share."

OpenAI Codex drew [the original matched DNA loops](assets/lect24c-euk_gene_expression_1/bound-activator-contact.drawn.svg)
for BIOL 301. A shared drawing keeps the DNA geometry and activator binding identical in both
cases. The Mediator contour touches the activator in A. A gap separates the proteins in B.

## Day 24 course-pass placement and credits

The matching-gene diagram is reused in the live matching exercise and the study block. Its visible
credit now separates artwork by OpenAI Codex for BIOL 301 from Neil R. Voss, Biology Problems,
CC BY 4.0 exercise data. The matching-gene asset is unchanged. The earlier course pass retained
the five named Texas A&M authors and CC BY-NC-SA 4.0 credit on its OpenStax isoleucine figure.
The historical mRNA table moved near the opening and is revisited at the end. Berg et al., _Biochemistry_ (2019), Table 33.1 attributes pancreas to Velculescu et al. (1995), liver to Yamashita et al. (2000), and embryonic stem cells to Richards et al. (2004). The first two are tissue samples and the third is a stem-cell sample; these separate studies are not a controlled cross-sample experiment, same-person comparison, or replicates. The numbers are within-sample mRNA proportions, not protein quantities. The study-route enhancer figure looks back to the earlier matching tasks; it precedes the summary.
