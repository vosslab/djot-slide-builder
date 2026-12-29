# Lecture 19 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## December 24, 2026 course artwork

### Gene spans and information transfer

**19B:30.1, Gene Size.** The BIOL 301 course team's
[gene19-human-locus-spans.drawn.svg](assets/lect19b-genes/gene19-human-locus-spans.drawn.svg)
uses three annotated human loci from NCBI RefSeq GRCh38.p14, release RS_2025_08. Each point
measures the entire annotated gene span, including any introns. The preceding slide's rough
mean refers to protein-coding sequence. The [published description of DMD's genomic structure](https://pmc.ncbi.nlm.nih.gov/articles/PMC7175933/)
supports the note that most of its span is intronic.

| Human locus | RefSeq accession | Inclusive coordinates | Strand | Span (bp) |
| --- | --- | --- | --- | ---: |
| [TRY-GTA1-1](https://www.ncbi.nlm.nih.gov/gene/100189272) | NC_000006.12 | 26,568,858-26,568,948 | Forward | 91 |
| [HBB](https://www.ncbi.nlm.nih.gov/gene/3043) | NC_000011.10 | 5,225,464-5,227,071 | Reverse | 1,608 |
| [DMD](https://www.ncbi.nlm.nih.gov/gene/1756) | NC_000023.11 | 31,119,222-33,339,388 | Reverse | 2,220,167 |

Subtract the smaller coordinate from the larger one and add one, regardless of strand.
The plot positions equal-size points at `x = 58 + 120 * (log10(bp) - 1)`, with equal spacing
between tenfold ticks. This replaces the example bars and unscoped 29 kb average from the
former `gene19-size-comparison.drawn.svg` placement.

**19B:31.1, The Central Dogma.** The BIOL 301 course team's
[gene19-information-transfers.drawn.svg](assets/lect19b-genes/gene19-information-transfers.drawn.svg)
draws four labeled routes from template to product. Students trace DNA replication, transcription,
reverse transcription, and translation from template to product. Retroviruses remain an
example in the speaker notes. This replaces `gene19-central-dogma-reverse.drawn.svg`.
The companion course `gene19-central-dogma-flow.drawn.svg` is still at 19B:32.1.
[Conceptual reference](https://www.ncbi.nlm.nih.gov/books/NBK9842/).

### Transcription and transcript release

The BIOL 301 course team drew the new models in
[assets/lect19c-rna_transcription/](assets/lect19c-rna_transcription/). At **19C:10.1-13.1**,
`tx19-promoter-map.drawn.svg`, `tx19-initiation-track.drawn.svg`, `tx19-elongation-track.drawn.svg`,
and `tx19-release-track.drawn.svg` follow one locus at fixed coordinates. Students first predict
the start and direction. The promoter stays upstream of +1, and the lower DNA strand templates
the growing 3&prime; RNA end. The released RNA aligns with the transcribed region, beneath the
re-paired DNA and detached polymerase. [OpenStax *Biology 2e*, section 15.2](https://openstax.org/books/biology-2e/pages/15-2-prokaryotic-transcription).

At **19C:15.1, A Bacterial Intrinsic Terminator**, `tx19-intrinsic-release.drawn.svg` models a bacterial
intrinsic terminator in three states. A short illustrative U-rich RNA tract pairs with template
DNA while an upstream hairpin forms. Students follow the same hairpin and tail into the free RNA
below the re-paired DNA. [You et al., *Nature* (2023)](https://doi.org/10.1038/s41586-022-05604-1).

The previous course drawings in these slots were `tx19-promoter.svg`, `tx19-begin-rna.svg`,
`tx19-elongation.svg`, `tx19-termination.svg`, and `tx19-terminator-rna.svg`. The separate
eukaryotic initiation model `tx19-euk-initiation.svg` remains at 19C:14.1. The archived
Spring 2024 lectures supply the teaching sequence (19B pp. 27 and 31, 19C pp. 24-27 and 62).

## Protein structure studies

- **19C:32.1, bacterial RNA polymerase during elongation.** The
  [BIOL 301 cutaway](assets/lect19c-rna_transcription/rna-polymerase-transcription.drawn.svg)
  locates the terminal RNA 3&prime; hydroxyl beside active-site magnesium in an *E. coli*
  elongation complex. The gold template DNA pairs with the rose RNA in the hybrid. The break
  in the teal coding DNA represents seven unresolved nucleotides in a continuous strand.
  The cutaway and dashed guide toward the older 5&prime; region are schematic. The model
  contains a nonhydrolyzable CTP analog beside template dG14, which the drawing omits.
  [PDB 7MKO](https://www.rcsb.org/structure/7MKO),
  [wwPDB CC0 coordinate policy](https://www.wwpdb.org/about/usage-policies),
  [Qayyum et al. (2021)](https://doi.org/10.1016/j.jbc.2021.101404).
- In Study Reference, students choose an incoming nucleotide for template G and identify its
  attachment site using the hybrid and magnesium markers, then click for feedback.
  The cutaway replaces `tx19-rnap-23.webp`, the earlier
  BIOL 301 rendering of the same complex. Both views credit
  [Goodsell Oxillustrate](https://github.com/vosslab/goodsell-oxillustrate-rs) as the rendering
  tool. Slide 31 still shows the bacterial open promoter complex, and slide 33 still compares
  transcription and translation rates alongside mammalian polymerase II.

## [lect19b-genes.djot](lect19b-genes.djot)

The deck's cover crosswalk lists OpenStax *Biology 2e* sections 14.3-14.5 and 15.1-15.5. Sections 14.3-14.5 are prior DNA-replication context; the gene-to-protein and transcription material here chiefly connects to 15.1-15.3. The broader 15.1-15.5 range is a course sequence, not a claim that this deck teaches every section in equal depth.

"Infer the Block from Rescue" gives 2 minutes for an individual response and 2 minutes for partner comparison or solo revision, followed immediately by feedback. It adapts the ordered-pathway rescue pattern in `problems/molecular_biology-problems/beadle_tatum-metabolic_pathway.py` from the Biology Problems project. The slide credits Neil R. Voss, Biology Problems (CC BY 4.0). The matching practice transfer is [19B - Trace a pigment pathway block](../../practice/UNIT_3_STUDENT.md#19b---trace-a-pigment-pathway-block); its teaching key is [UNIT_3_KEY.md](../../practice/UNIT_3_KEY.md#19b---trace-a-pigment-pathway-block).

In the earlier source, slides 6-22, 29, 32-33, 35-36, 38, 41-42, 45-49, and 51 used
original course diagrams replacing the recovered raster figures. They cover the flower cross,
pathway overview and rescue sequence, gene organization, central-dogma examples, and prokaryotic
and eukaryotic expression. They are not OpenStax or Pearson figures; no external figure is copied
or embedded, and no third-party license is claimed. Retained archival image files are not active
placements. The old Pearson credits were removed only where the corresponding figures were
replaced. The rescue table, teaching sequence, OpenStax reading citation, and Biology Problems
attribution remain as described above.

## [lect19c-rna_transcription.djot](lect19c-rna_transcription.djot)

OpenStax *Biology 2e* sections 15.2, "Prokaryotic Transcription," and 15.3, "Eukaryotic Transcription," support transcription, strand polarity, polymerases, and termination. The slide table gives the main roles of eukaryotic RNA polymerases I, II, and III. Additional examples in the speaker notes are optional detail, not required slide content. These sections do not serve as sources for the later RNA-processing lesson.

"Practice: Follow Strand Polarity" takes 5 minutes: 2 individual, 2 partner comparison, and 1 revision. Students identify the template and write RNA 5' to 3'; immediate feedback explains antiparallel reading and U-for-T. The prompt adapts the transcription pattern in `problems/molecular_biology-problems/rna_transcribe.py` and `rna_transcribe_lib.py` from Biology Problems, with visible Neil R. Voss, Biology Problems (CC BY 4.0) credit. The matching transfer is [19C - Identify the transcription template](../../practice/UNIT_3_STUDENT.md#19c---identify-the-transcription-template), with [instructor feedback](../../practice/UNIT_3_KEY.md#19c---identify-the-transcription-template).

The earlier source introduced the three stages of transcription at slide 27. Its diagram
prediction now precedes the orientation figure at 19C:10.1. Students sketch the start point
and transcription arrow, then compare with the diagram. The promoter lies upstream, the lower
template strand is read 3' to 5' toward the right, and RNA is made 5' to 3' in that direction.

The earlier source used original BIOL 301 concept diagrams on slides 4-22, 28-33, 35-48, 51,
and 53-55. The local recipes in
`~/nsh/svg-creative-tools/illustrations/biol301/` generate the promoter-map, transcription
initiation and stage, RNA-product, and RNA-release diagrams from that pass. OpenStax
*Biology 2e* sections 15.2 and 15.3 support the scientific concepts. The on-slide OpenStax
citations identify the reading and its CC BY-NC-SA 4.0 terms; that license, including its
noncommercial condition, applies to OpenStax material and does not license the separately made
course diagrams.

The retained structures on 19C:31.1 and 19C:33.1 use deposited coordinates from RCSB PDB
entries [6CA0](https://www.rcsb.org/structure/6CA0) and [5FLM](https://www.rcsb.org/structure/5FLM).
Deposited coordinates are CC0 1.0 under the [wwPDB usage policy](https://www.rcsb.org/pages/usage-policy).
These are BIOL 301 course renders made with Goodsell Oxillustrate; the renderer's software
license is not the license for the output. The slide credits identify each accession,
coordinate-data status, and renderer. They do not claim that the generated image itself is
CC BY 4.0.

Slides 57-60 have separate image sources. On slide 57, the death-cap photograph is Eli
Madmartigan's [Wikimedia Commons image](https://commons.wikimedia.org/wiki/File:Amanita_phalloides_95057837.jpg),
CC0 1.0, resized and re-encoded with location metadata removed. The alpha-amanitin illustration
is local BIOL 301 course artwork drawn from the isomeric compound record
[PubChem CID 9543442](https://pubchem.ncbi.nlm.nih.gov/compound/9543442); it is not a copied PubChem
image. Slide 60's rifampicin illustration is likewise local BIOL 301 course artwork drawn from
[PubChem CID 135398735](https://pubchem.ncbi.nlm.nih.gov/compound/135398735), not a copied PubChem
image. PubChem records are data sources for these authored drawings, not image-license claims.
Slides 58 and 59 are local BIOL 301 course renderings of yeast Pol II-alpha-amanitin coordinates
from PDB [1K83](https://www.rcsb.org/structure/1K83); slide 60 is a local course rendering of
bacterial RNAP-rifampicin coordinates from PDB [1I6V](https://www.rcsb.org/structure/1I6V).
Both deposited coordinate sets are CC0 1.0 under the wwPDB policy. The local evidence in
`_temp/biol301_refresh/public/full/19Clate/notes.md` identifies these authored drawings and
coordinate views. `_temp/biol301_refresh/public/full/19C/integrate_art.py` maps the named local
source art into the lecture, and `sources.tsv` records each source and change. The slide 58
active PNG is 728 by 506 pixels; its staged 1137 by 1137 source is documented in that mapping
but is not byte-identical, so no byte-identity claim is made for that asset. The PDB and PubChem
records and the cited structure papers support the scientific concepts; those concept sources
are separate from image authorship and license statements. These are simplified structure views
and do not show detailed binding chemistry. The OpenStax CC BY-NC-SA 4.0 notice identifies the
cited reading; it is not the license for these separate figures. No individual creator byline
is asserted.


## April 6 course-design pass

The deck-by-deck notes use the earlier art-integration source order. Find those topics by heading.

- **19B, Where Is the Block?** An editable display of the historical *Neurospora* rescue pattern
  replaces the staged matrix as the first live task. The compact interpretation assumes a linear
  path and one blocked interval per class. The historical arginine evidence comes from
  [Srb and Horowitz (1944)](https://authors.library.caltech.edu/records/p0r1d-b3g19), building on
  Beadle and Tatum. Multiple genes and reactions can fall within one landmark interval.
  The complete course rescue image and pathway illustrations remain live or in Study Reference.
  The BPQ problem and rationale remain in the teaching route with 2 minutes each for private
  work and comparison or solo revision.
- **19C, Practice: Follow Strand Polarity** retains the original rightward problem, credit,
  five-minute response cycle, and immediate answer. **Now Polymerase Moves Left** reverses travel
  on the same displayed duplex. Students place the growing 3-prime end and read the new RNA from
  its 5-prime end. The continuing promoter and transcription-stage pictures keep the sequence in
  view. The 6CA0, 7MKO, 5FLM, 1K83, 1I6V and compound images retain separate course and source-data
  credits in Study Reference. Compact clickable credits preserve attribution, authorship,
  accessions, and coordinate status. No art bytes or rights classifications changed.

## Objective check 19B

On physical slide 11, **How the Model Changed**, students use two examples to explain why
the unit changed from enzyme to polypeptide. The oxygen carrier extends the model to proteins
with other jobs. Two separately encoded chains make one working enzyme, so each gene maps to a
chain in that example. The reveal also names functional RNA as a product. Slides 12 and 13 ask
students to recognize the additional limit that one gene can specify more than one polypeptide.
Use 25 seconds to write, 5 to compare or recheck, and 5 to revise after the reveal. This fits
in the existing live slot in the 25-minute route.

Robert F. Weaver, _Molecular Biology_, 5th ed. (2012), section 1.2, "The Relationship Between
Genes and Proteins," pp. 6-7, explains the revision using separately encoded subunits, proteins
with jobs other than catalysis, and RNA products. The BIOL 301 course team's original
[genes-to-chains schematic](assets/lect19b-genes/gene19-genes-to-chains.drawn.svg) represents two
conceptual examples. The shapes show how many chains each product contains.

## Objective check 19C

On physical slide 15, **A Bacterial Intrinsic Terminator**, teach the promoter helpers and
trace the hairpin and U-rich tail into the released RNA. On slide 16, **Compare the Start,
Extension, and End**, students compare both cases before the reveal. Sigma helps bacterial
polymerase start, and general transcription factors help animal Pol II. Both extend the RNA at
its 3-prime end. The intrinsic example releases the RNA as transcription stops. The animal
example shows Pol II still on DNA beyond the cut that separates the pre-mRNA. Its later
departure is termination. Use 25 seconds to write, 5 to compare or recheck, and 5 to revise
after the reveal within the existing 20-minute route. In 20C, students return to the cut and
the new 3-prime end when they sketch the processed message.

Robert F. Weaver, _Molecular Biology_, 5th ed. (2012), sections 6.1 ("Sigma as a Specificity
Factor"), 6.5 ("Rho-Independent Termination"), 11.1 ("The Class II Preinitiation Complex"),
and 15.3 ("Coupling Transcription Termination with mRNA 3'-End Processing") support the
comparison. The two slides use the existing BIOL 301 course diagrams. The intrinsic example
is one bacterial route. The comparison holds the shared direction of RNA synthesis constant.

## Live checks for inheritance, information flow, and polymerase products

- **19B10, Did the Block Run in the Family?** The history recap becomes a model cross after the
  arginine and BPQ rescue work on slides 4-9. Students use the 4-4 split among haploid offspring
  to support inheritance and the different responses to ornithine and citrulline to locate the
  block. Use 30 seconds to write, 15 to compare or recheck, and 15 for the reveal and revision.
  Before writing, point out that the pea graphic shows a diploid cross and the mold offspring
  are haploid. Give the history in one sentence. Robert F. Weaver, *Molecular Biology*,
  5th ed. (2012), section 3.1, Figure 3.11 and its discussion,
  supports the haploid segregation model. Slides 5-7 use the simplified arginine findings from
  [Srb and Horowitz (1944)](https://authors.library.caltech.edu/records/p0r1d-b3g19). The cross
  combines those ideas as a fictional example.
  The [course-authored comparison](assets/lect19b-genes/gene19-punnett-cross.drawn.svg) pairs the
  diploid pea Punnett square with a set of eight haploid mold spores after one meiosis and one
  mitosis. The spore positions represent an unordered count.
- **19B19-20, Ribosomes on an Unfinished Message.** Pair each machine with its product on slides
  17-18 in one quick pass. Students have 40 seconds to trace DNA to a polypeptide in both cells
  and explain the ribosome observation, 10 to compare or check the places, and 25 to revise from
  the spoken key with the existing compartment diagram. *Campbell Biology*, 12th ed. (2020),
  Concept 17.4 and Figures 17.24-25, supports the comparison of bacterial coupling with nuclear
  transcription, mRNA export, and cytoplasmic translation.
- **19C16-18, Which Polymerase Went Quiet?** Spend 20 seconds on the three nuclear polymerases
  after the existing comparison at 16. Give 35 seconds for the sample matches and two predictions,
  10 for a check with a peer or alone, and 15 for the feedback and correction. Trace the preceding
  stage pictures in one pass. This replaces the single Pol II prompt and expanded toxin discussion.
  The three samples are fictional. A fall in new 5S rRNA points to Pol III and predicts an immediate
  fall in new tRNA. With Pol II loss, new pre-mRNA falls and existing messages support translation
  briefly. A drop in the shared precursor of the other three rRNAs points to Pol I. Weaver, section
  10.1, Figure 10.2 and Table 10.1, supports the locations and major products.

The individual response followed by comparison and a second response follows Barkley and Major,
*Interactive Lecturing* (2018), "Asking Students Questions." Each check asks for a small correction
students can make before continuing.
