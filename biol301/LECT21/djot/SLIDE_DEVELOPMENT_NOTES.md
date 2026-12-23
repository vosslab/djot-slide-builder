# Lecture 21 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## December 2026 redesign

- **One case across 21B and 21C.** The ungrouped mature message is
  `5'-CCAUGCUAUAA-3'`. Students locate AUG and make their own triplet groups before comparing
  the expected Met-Leu with the hypothetical Met-Phe peptide. The former Met-Ala source
  problem remains in "Try a Different Message" with its own adjacent key. "Which Check Failed?"
  uncouples 5'-CUA-3' codon, 3'-GAU-5' anticodon, and attached phenylalanine. The prompt states that
  the tRNA is accepted and waits until the next slide to identify which check worked.
- **Standard Genetic Code.** The former NIH-derived raster at 21B:24 is inactive. The December
  2026 four-panel native Djot chart is original BIOL 301 layout work with Codex assistance.
  It presents all 64 standard assignments in four first-base blocks. Each block has four
  third-base rows and four second-base columns. The chart's 64 assignments were checked against
  Neil Voss's Biology Problems `data/genetic_code.html`, including row spans, and the standard
  RNA table in Biopython. [NCBI table 1](https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi)
  independently documents the assigned meanings using T. Neither the source chart nor its
  visual treatment was copied. The live prompt follows the editable reference with nearby feedback.
- **21B figures.** The previously held transcription-stages raster at 21B:4 remains stored.
  "Follow Information From DNA to Protein" uses the already documented original CC BY-SA 4.0
  `code21-gene-expression.drawn.svg`, previously 21B:17. The Rao, Ryan, Fletcher, and Tag
  processing diagram from former 21B:10 remains in "From Pre-mRNA to the Message" on the study
  route. Its figure visually matches [OpenStax 15.4](https://openstax.org/books/biology-2e/pages/15-4-rna-processing-in-eukaryotes)
  and is reused by digest in 20C:17. The credit names the creators, book and license and
  documents local rasterization and resizing. "The Shared Code Behind GFP" retains the whole-protein
  course view `code21-38-gfp.webp`, identifies Goodsell Oxillustrate separately from the
  [1GFL coordinate data](https://www.rcsb.org/structure/1GFL), and openly states that the
  chromophore is mostly hidden by the barrel. It teaches whole-protein identity and the shared
  code. It does not ask students to identify the chromophore in this view.
- **21C cloverleaf.** Neil Voss created the original BIOL 301 `tr21-` SVG diagrams, as recorded in `_temp/biol301_refresh/public/full/21C/notes.md`. `tr21-cloverleaf-answer.drawn.svg` is original course artwork. Before the assembled review repair below, it carried an explicit
  CC BY 4.0 notice at both "Check the Two Working Ends" and "One tRNA, Two Ways to Draw
  It." The separate molecular view was rendered with Goodsell Oxillustrate from
  CC0 1.0 [PDB 1EHZ](https://www.rcsb.org/structure/1EHZ) data. No additional license is asserted
  for the other original course diagrams without asset-specific license notices.

Historical entries below use source-slide numbering from before the December 2026 redesign.

## [lect21b-translation_1-genetic_code.djot](lect21b-translation_1-genetic_code.djot)

OpenStax *Biology 2e* section 15.1, "The Genetic Code," supports codons, redundancy, and reading frames. Sections 15.2-15.4 are review context from earlier lectures, not this deck's new reading focus.

Repair: the opening genetic-code sequence identifies 20 standard amino acids, 64 possible codons, 61 sense codons, and 3 stop codons. The 64-codon slide pairs mRNA codon 5'-GAG-3' with tRNA anticodon 3'-CUC-5' and shows glutamate attached at the tRNA's 3' acceptor end; its speaker notes keep the coding DNA 5'-AGT-3' to mRNA 5'-AGU-3' serine example separate. The next slide contrasts mRNA codon 5'-CUC-3' (Leu) with tRNA anticodon 3'-GAG-5' and asks why GAG no longer specifies glutamate, directing students to identify both RNA strands. Both replacement drawings show the tRNA cloverleaf, amino acid at the 3' acceptor end, and antiparallel codon-anticodon pairing. The legacy raster assets remain. The legacy Spring 2024 ODP slides 13 and 14 are retained; the new matched drawings make the codon and anticodon roles explicit. Here, "no punctuation" means that codons have no gaps within one reading frame. Redundancy (also called degeneracy) means that several codons can specify the same amino acid; it is distinct from the code's near universality across organisms. These corrections follow the standard genetic code in OpenStax *Biology 2e*, section 15.1.

"Commit: Translate From The Start" takes 2.5 minutes: 60 seconds alone, 60 seconds with a partner, and 30 seconds to revise. Students locate AUG, translate from that start, and identify the stop codon; adjacent feedback follows. The prompt adapts the genetic-code pattern in `problems/molecular_biology-problems/translate_genetic_code.py` from Biology Problems. The slide credits Neil R. Voss, Biology Problems (CC BY 4.0). The matching transfer task and key are [21B - Follow the reading frame](../../practice/UNIT_3_STUDENT.md#21b---follow-the-reading-frame) and [UNIT_3_KEY.md](../../practice/UNIT_3_KEY.md#21b---follow-the-reading-frame).

Former source slides 4, 10, and 24 used OpenStax *Biology 2e* figures. Former slide 4 uses Figure 15.7 from section 15.2, "Prokaryotic Transcription"
([direct source](https://openstax.org/books/biology-2e/pages/15-2-prokaryotic-transcription));
slide 10 uses Figure 15.11 by Rao, Ryan, Fletcher, and Tag, Texas A&M University, from section
15.4, "RNA Processing in Eukaryotes"
([direct source](https://openstax.org/books/biology-2e/pages/15-4-rna-processing-in-eukaryotes));
slide 24 uses Figure 15.4, modified from NIH, from section 15.1, "The Genetic Code"
([direct source](https://openstax.org/books/biology-2e/pages/15-1-the-genetic-code)). The
transcription-stages raster has unresolved adaptation history. The codon chart has an
unresolved NIH base image and modifications. The active processing figure gives the
applicable CC BY-NC-SA 4.0 terms.

Course-authored original figures are grouped at slides 6-7, 14-18, 28-31, and 36-37, 39. These
cover expression context, codon/anticodon examples, translation, reading frames, frameshifts, and
fluorescent-organism examples. The course diagrams carry a visible CC BY-SA 4.0 credit and contain
no third-party visual material. For the genetic-code tables, slide 22 uses standard code counts
and slides 43-44 use NCBI genetic code tables 2, 5, 3, and 6 at
[NCBI](https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi); these are editable Djot content,
not figure images. The codon-pattern practice retains its separate Biology Problems attribution
described above.

Slide 38 is a Goodsell-style render of *Aequorea victoria* GFP chain A from RCSB PDB
[1GFL](https://www.rcsb.org/structure/1GFL), Yang, Moss, and Phillips (1996),
[DOI](https://doi.org/10.1038/nbt1096-1246). The deposited coordinates are CC0 1.0 under the
[wwPDB usage policy](https://www.rcsb.org/pages/usage-policy); Goodsell Oxillustrate renders the
coordinates, so the figure is a molecular illustration rather than a figure taken from the paper.
The orange selection marks Ser65-Tyr66-Gly67;
the space-filling exterior occludes most of the buried chromophore. The image adds no emission
effect. Scientific literature citations for the tobacco luciferase and GFP pig examples support
the examples, not the artwork: Ow et al. (1986), [DOI](https://doi.org/10.1126/science.234.4778.856),
and Kawarasaki et al. (2009), [DOI](https://doi.org/10.1117/1.3241985). No NonCommercial term
applies to the course art or PDB coordinates.

## [lect21c-translation_2-trna.djot](lect21c-translation_2-trna.djot)

OpenStax *Biology 2e* section 15.5, "Ribosomes and Protein Synthesis," supports tRNA adaptor function, charging, and the ATP-dependent amino-acid activation followed by transfer to tRNA. Section 15.1 supplies genetic-code context. The book's senior contributing authors are Mary Ann Clark, Jung Choi, and Matthew Douglas; the original publication year is 2018 (2026 PDF, pp. 3-4). These sections do not supply the deck's legacy figures.

"Commit: Pairing Is Not Charging" takes 4 minutes: 2 individual and 2 partner comparison, followed by feedback. Students distinguish codon-anticodon matching from amino-acid attachment. It adapts the translation-accuracy statement bank at `problems/multiple_choice_statements/molecular_biology/translation_accuracy.yml` in the Biology Problems project and visibly credits Neil R. Voss, Biology Problems (CC BY 4.0). The transfer case and key are [21C - Diagnose a translation error](../../practice/UNIT_3_STUDENT.md#21c---diagnose-a-translation-error) and [UNIT_3_KEY.md](../../practice/UNIT_3_KEY.md#21c---diagnose-a-translation-error).

Repairs: on original PDF p. 4, the imported A, C, C labels were detached from the cloverleaf. The slide now explains the single RNA strand, how it folds, and its 3' CCA tail in sequence order. On p. 6, figure labels had become orphan bullets; the answer slide now repeats the preceding cloverleaf image and locates both termini at the top of the acceptor stem (5' G at upper right; unpaired 3' CCA tail at upper left, ending in the amino-acid attachment site A). It also identifies paired stems, loops, and the anticodon opposite the acceptor stem. The repeated image keeps the question linked to its answer; no new figure was recovered. On the charging stages slide, stage numbers were removed because they made tRNA recognition look like a universal step in the same temporal sequence as the two chemical reactions. Synthetase recognition is now described as a specificity feature. The two chemical events remain ordered: ATP activation forms aminoacyl-AMP and pyrophosphate; transfer to the terminal A of the 3' CCA tail releases AMP and forms charged tRNA. The tyrosyl-tRNA example is specific to a synthetase that recognizes several features, including the anticodon. The wobble graphic remains, with an explanation that 3'-GCI-5' can pair with CGA, CGU, or CGC through inosine pairing to A, U, or C at the codon's third base. The codon-table slide gives a left/top/right reading cue in 5' to 3' order. On the proofreading slide, the synthetase removes the wrong amino acid by hydrolyzing the amino-acid-to-tRNA bond; the tRNA stays intact. Active 21C course diagrams are grouped at slides 4-10, 12, 14, 17-19, 24, and 28-33. They are
original course figures created by Neil Voss. The annotated cloverleaf has its own CC BY 4.0 notice; no additional license is asserted for the other diagrams.
The active RCSB PDB views on slides 11, 13, and 20-23 are distinct coordinate-based renderings
documented below; PDB supplies the structural data, while Goodsell Oxillustrate supplies the
rendered artwork. Retained legacy files are not active figures.

### Adaptor pairing illustration repair (December 23, 2026)

"Match a Codon and Carry an Amino Acid" now uses `tr21-adaptor-pairing-revised.drawn.svg`,
created by Codex as a course adaptation of Neil Voss's original `tr21-adaptor-pairing.drawn.svg`;
the original remains alongside it. The original rendered with a disconnected alanine and an
anticodon detached from the loop. The revised conceptual cloverleaf connects alanine to terminal A
of the 3' CCA tail and places 3' CGG 5' in the anticodon loop, paired antiparallel to mRNA
5' GCC 3'. The link indicates attachment rather than depicting atomic chemistry; the cloverleaf
is a secondary-structure model, not a three-dimensional or sequence-complete structure. OpenStax
*Biology 2e* 15.5 supports the adaptor and attachment relationships; the standard genetic code
assigns GCC to alanine. No separate license is asserted for this adapted course artwork. The
visible course-diagram credit remains. Source and normalized replacement were rendered and
compared with librsvg; assembled slide exports still require review.

### Assembled review repair (December 23, 2026)

- **21C slides 6-7.** OpenAI Codex drew `tr21-cloverleaf-sites.drawn.svg` for BIOL 301. The new
  course illustration uses original geometry and the deck's teal and navy visual language. It
  contains no third-party artwork. The model shows one continuous RNA backbone, three example
  base pairs in the acceptor stem, an unpaired 3&prime; CCA extension, and three exposed
  anticodon bases on the opposite loop. Dotted links represent pairing without specifying the
  number of hydrogen bonds. The model omits most bases and tertiary contacts. The new SVG is
  course artwork with no separate license notice. The older question and CC BY 4.0 answer artwork
  remain in the asset directory and have no active placements in these decks.
- **21C slides 8-9.** The PDB 1EHZ rendering occupies the right panel by itself. The visible
  text identifies it as yeast tRNA for phenylalanine. The cloverleaf exercise and the existing
  charged adaptor drawing use the alanine example. The language now returns explicitly to the
  same terminal A and antiparallel CGG/GCC pairing. The adaptor asset and 1EHZ rendering are
  unchanged.
- **21C slides 11-13.** The native tyrosyl-tRNA recognition example supersedes the older
  cartoon, which had placed the anticodon across the side lobes of the tRNA. Two editable text
  equations supersede the activation and transfer graphics. In the first reaction, amino acid
  and ATP yield aminoacyl-AMP plus pyrophosphate. In the second, aminoacyl-AMP and tRNA yield
  charged tRNA plus AMP. The notes retain ATP accounting as a connection to Lecture 22. The
  editing caption explains that some synthetases can hydrolyze the misattached amino acid's bond.
  Section 15.5 of OpenStax *Biology 2e* supports the adaptor and charging concepts. Cooper's
  *The Cell*, 2nd ed., gives both charging coproducts and the cloverleaf convention. [OpenStax
  15.5](https://openstax.org/books/biology-2e/pages/15-5-ribosomes-and-protein-synthesis),
  [Cooper, Translation of mRNA](https://www.ncbi.nlm.nih.gov/books/NBK9849/)
- **21C slide 13.** OpenAI Codex revised Neil Voss's original course artwork `tr21-editing-cycle.drawn.svg` to separate the labels, show both transition arrows, and show the released amino acid alongside intact tRNA. The X and tRNA shapes are simplified symbols; the central panel depicts bond hydrolysis at a synthetase editing site rather than a molecular structure. The original course artwork is documented in `_temp/biol301_refresh/public/full/21C/notes.md`.
- **21C slides 17-19.** The wobble introduction gives the orientation cue in native text and
  refers back to the alanine example. The earlier image had displayed the three CGN answers
  before the inosine prompt. The pairing-rule image and the answer image remain on their
  respective slides.
- **21B slide 24.** The course copy of OpenStax Figure 15.11 now gives the authors, book, license,
  change notice, and free-access notice in the visible citation. Its image bytes are unchanged.
  Djot single-asterisk strong emphasis restores the intended formatting in both decks.
