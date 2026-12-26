# Lecture 21 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## Objective check 21B

On physical slides 11-12, students group and translate two unsegmented model mRNA strips.
Slide 11 gives both sequences and a short code key for an individual prediction. Students
compare their triplet boundaries with a partner or on their own. On slide 12 they revise
from the grouped feedback. The reference gives `AUG | GAA | CCU | UGG | UAA`
(Met-Glu-Pro-Trp, then stop). With a C inserted after AUG, the strip gives
`AUG | CGA | ACC | UUG | GUA` (Met-Arg-Thr-Leu-Val) plus one trailing A. The original stop
spans a triplet boundary in the new frame. No in-frame stop is visible in the altered strip.

The sequences use the existing BIOL 301 classroom example. The insertion artwork on slide 12
is original BIOL 301 artwork under CC BY-SA 4.0. Its four codons per strip match the prompt,
and editable text completes the feedback. Slide 13 continues the same example with a later
deletion. Robert F. Weaver, *Molecular Biology*, 5th ed. (2012), section 18.2, "The Triplet
Code" and Figure 18.3, supports the frame shift and restoration. The prediction and comparison
follow Barkley and Major, *Interactive Lecturing* (2018), "Asking Students Questions."
Students apply the reasoning to a deletion in [Unit 3, page 46](../../practice/UNIT_3_STUDENT.md#21b---follow-the-reading-frame).

Slide 19 replaces the mitochondrial table walkthrough with a lookup card for UGA and UGG.
After the redundancy question on 14 and the fish and jellyfish prediction on 16-17, students
write for 30 seconds, check against the two columns for 20, and revise for 15 after the reveal.
The card shows that UGA has one assignment in each code and needs the code label. UGA and
UGG both give Trp in the vertebrate mitochondrial code. UGA is an exception to broad agreement.
The retained NCBI Genetic Code Table 2 gives the assignments. Weaver, *Molecular Biology*, 5th
ed. (2012), section 18.2, "The (Almost) Universal Code," and Table 18.1 supply the context.

## Objective check 21C

On 11, use 15 seconds to model the two charging reactions with the earlier alanine adaptor.
On 12, the stalled Tyr transfer replaces reading the equations aloud. Codex drew the original,
editable BIOL 301 [transfer-block schematic](assets/lect21c-translation_2-trna/tyrosine-transfer-stop.drawn.svg).
The enzyme outline and tRNA stems are schematic. The figure places ATP and Tyr at the pocket
alongside a bound tRNA and leaves the cause of the transfer block open. The prompt stipulates
normal activation. Students have 35 seconds to trace the usual products, 20 to compare or
check solo, and 15 to revise after the reveal. Both normal equations appear on the same click.
Activation yields enzyme-bound Tyr-AMP and releases pyrophosphate. The stall leaves the tRNA
uncharged immediately after activation. In normal transfer, the synthetase puts Tyr onto the
terminal A of the matching tRNA's 3&prime; CCA tail and releases AMP. The earlier model supplies the
mechanism, and the stalled reaction makes students trace which step has occurred. Editing on
13 and the wrong-cargo comparison on 14-15 keep proofreading and codon pairing distinct.
Weaver, *Molecular Biology*, 5th ed. (2012), Figure 17.2, supports the two reaction products and
attachment site. Berg et al., *Biochemistry*, 10th ed. (2023), section 30.1 and Figure 30.3 show
the paired tRNA stems and opposing ends. Section 30.2 under "Amino acids are first activated by
adenylation" gives the order and intermediate. The local source is
`LOCAL_ONLY/MARKDOWN_BOOKS/biochemistry/Biochemistry_Berg_et_al-2023.md`. Barkley and Major,
*Interactive Lecturing* (2018), "Asking Students Questions," supports the individual response
and comparison used in both new checks.

## Practice pointer 21C

Physical slide 23 describes [Unit 3, page 47](../../practice/UNIT_3_STUDENT.md#21c---diagnose-a-translation-error)
as a comparison of two tRNAs with the same anticodon. Only the reference tRNA carries
glutamine. The [key](../../practice/UNIT_3_KEY.md#21c---diagnose-a-translation-error) places the
observed difference at charging. The table leaves open whether the altered tRNA failed to bind
the synthetase or failed to retain glutamine. Weaver, *Molecular Biology*, 5th ed. (2012),
section 19.2, "Recognition of tRNAs by Aminoacyl-tRNA Synthetase: The Second Genetic Code,"
distinguishes codon recognition from amino acid attachment.

## Protein structure studies

**21C:21.1 (Study the Adaptor).** The BIOL 301 drawing
[`valrs-editing-charging.drawn.svg`](assets/lect21c-translation_2-trna/valrs-editing-charging.drawn.svg)
replaces the earlier `tr21-pdb-class-i-editing.webp` view of the same Class I complex.
The separate Class II aspartyl-tRNA synthetase render from
[PDB 1ASY](https://www.rcsb.org/structure/1ASY) stays on the right. Both coordinate sets are
CC0 1.0. Goodsell Oxillustrate produced the right-side render and the outlines for the drawing.

The Class I drawing uses a *Thermus thermophilus* ValRS complex. The terminal A76 sits in
the editing domain and a separate Val-AMP analog marks the charging site. Fukai et al. report
37 &Aring; between the two sites. The exposed outlines of the tRNA tip and analog preserve their
projected positions. The structure captures one pose with uncharged A76. The transfer and
hydrolysis steps are taught with the earlier reaction and editing slides.
[PDB 1GAX](https://www.rcsb.org/structure/1GAX),
[Fukai et al. (2000)](https://doi.org/10.1016/S0092-8674(00)00182-3).

Students predict what happens when editing fails while charging still works. Give 20 seconds
to commit, then 15 seconds to compare or recheck the two pockets. The reveal gives the outcome
for self-study too. The oral feedback connects the two pockets to the risk of sending a tRNA
with a misattached amino acid to the ribosome. Ask students to revise using that mechanism.
The decision, comparison, and revision sequence adapts Barkley and Major,
*Interactive Lecturing* (2018), "Asking Students Questions."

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
  documents local rasterization and resizing. "The Shared Code Behind GFP" formerly used the whole-protein course view
  `code21-38-gfp.webp`; the motion adoption below replaces its placement and retains the still.
- **21C cloverleaf.** Neil Voss created the original BIOL 301 `tr21-` SVG diagrams, as recorded in `_temp/biol301_refresh/public/full/21C/notes.md`. `tr21-cloverleaf-answer.drawn.svg` is original course artwork. Before the assembled review repair below, it carried an explicit
  CC BY 4.0 notice at both "Check the Two Working Ends" and "One tRNA, Two Ways to Draw
  It." The earlier separate molecular view was rendered with Goodsell Oxillustrate from
  CC0 1.0 [PDB 1EHZ](https://www.rcsb.org/structure/1EHZ) data; its replacement is recorded below. No additional license is asserted
  for the other original course diagrams without asset-specific license notices.

## December 2026 molecular motion adoption

Each replacement occupies the same single image slot as the preceding still, which remains in
assets. Full transparent WebPs come unchanged from `~/nsh/protein-structure-animator/`:
Djot references a matching absent `.animated.gif`; the builder converts its WebP sibling to GIF
for Impress. PDF uses the opening frame. Visible credit names Voss Lab, the CC BY 4.0 animation,
the GIF conversion, and CC0 PDB data. Both clips have 160 frames at 16 fps (about 10 seconds).
The animator's showcase record reports decoded media, sampled fresh renders and transparent
margins; its Impress check concerns MP4, not these GIFs. The assembled slide and its playback
remain to be checked by the manager.

- **21B, The Shared Code Behind GFP:** `code21-38-gfp.webp` ->
  `1gfl-barrel.animated.webp`, SHA-256
  `9bf51c95eb8d3f94eccc3e64a48391da3af6d4dc20e45e8105f309c0f142ca59`.
  Source `output/showcase/1GFL/animation.webp`; builder `builders/build_gfp.py`.
  Input `output/inputs/1GFL.cif` SHA-256
  `5d5a7ce2dd7be9228907902d5cd41ec162c569234bb8bd119eb48874e1dac90b`;
  selected CIF SHA-256 `f47455e4a4902208713aa3c77b1c69035d9073e45083b59b772047ca9930aea0`.
  Q80R construct, assembly 1 chain A; residues 231-238 are unobserved. Residues 65-67
  are pink within gold 57-74. The barrel fades visually to expose the central segment as the
  camera turns; coordinates are fixed, and neither emission nor chromophore chemistry is modeled.
  The opaque green opening frame supports the exterior view and the slide text gives the site's
  interior location. Ask for a prediction before the reveal; the site is inside the barrel.
- **21C, tRNA Folds Into an L Shape:** `tr21-pdb-free-front.webp` ->
  `1ehz-two-sites.animated.webp`, SHA-256
  `625da18c013d88ad00a89fbc7e2bb12a3b745c034511e4c4cb085d019e8a8a2d`.
  Source `output/showcase/1EHZ/animation.webp`; builder `builders/build_trna.py`.
  Input `output/inputs/1EHZ.cif` SHA-256
  `3021dd2b6461f850bb66d6748d3c22a5e1bb6cc891c625c15d793f38215b28ab`;
  selected CIF SHA-256 `56c1ec8c3fe5083a369d7ab9d41a63131e7f4af5c1c57d18d05eea48cd1be1d6`.
  Yeast phenylalanine tRNA, assembly 1, retains modified nucleotides; six Mg and three Mn ions
  and waters are omitted. Pink anticodon 34-36 and gold CCA 74-76 occupy opposite tips of the
  L. The opening frame shows both sites; camera motion changes the view, not the RNA. The nearby
  alanine schematic is a different tRNA, so its anticodon sequence is not assigned to 1EHZ.

Animator render records give the same native renderer SHA-256 for both:
`1ebc120a1fcd80ed35610c06551a857f15498c03a844b3362200bf74a59ec70f`. From that project root,
after its documented input download and renderer setup, rebuild each with
`source source_me.sh && python3 builders/build_gfp.py --illustrate "$illustrate"` or
`source source_me.sh && python3 builders/build_trna.py --illustrate "$illustrate"`. Showcase
selection and verification details are in its `examples/showcase/README.md`. Visual review here
compared the original first and midpoint frames; export and application playback are pending.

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

"Which Check Failed?" takes 4 minutes of response time, with 2 individual and 2 for partner or solo comparison, followed by feedback. Students distinguish codon-anticodon matching from amino-acid attachment. It adapts the translation-accuracy statement bank at `problems/multiple_choice_statements/molecular_biology/translation_accuracy.yml` in the Biology Problems project and visibly credits Neil R. Voss, Biology Problems (CC BY 4.0). The transfer case and key are [21C - Diagnose a translation error](../../practice/UNIT_3_STUDENT.md#21c---diagnose-a-translation-error) and [UNIT_3_KEY.md](../../practice/UNIT_3_KEY.md#21c---diagnose-a-translation-error).

Repairs: on original PDF p. 4, the imported A, C, C labels were detached from the cloverleaf. The slide now explains the single RNA strand, how it folds, and its 3' CCA tail in sequence order. On p. 6, figure labels had become orphan bullets; the answer slide now repeats the preceding cloverleaf image and locates both termini at the top of the acceptor stem (5' G at upper right; unpaired 3' CCA tail at upper left, ending in the amino-acid attachment site A). It also identifies paired stems, loops, and the anticodon opposite the acceptor stem. The repeated image keeps the question linked to its answer; no new figure was recovered. On the charging stages slide, stage numbers were removed because they made tRNA recognition look like a universal step in the same temporal sequence as the two chemical reactions. Synthetase recognition is now described as a specificity feature. The two chemical events remain ordered: ATP activation forms aminoacyl-AMP and pyrophosphate; transfer to the terminal A of the 3' CCA tail releases AMP and forms charged tRNA. The tyrosyl-tRNA example is specific to a synthetase that recognizes several features, including the anticodon. The wobble graphic remains, with an explanation that 3'-GCI-5' can pair with CGA, CGU, or CGC through inosine pairing to A, U, or C at the codon's third base. The codon-table slide gives a left/top/right reading cue in 5' to 3' order. On the proofreading slide, the synthetase removes the wrong amino acid by hydrolyzing the amino-acid-to-tRNA bond; the tRNA stays intact. Active 21C course diagrams are grouped at slides 4-10, 12, 14, 17-19, 24, and 28-33. They are
original course figures created by Neil Voss. The annotated cloverleaf has its own CC BY 4.0 notice; no additional license is asserted for the other diagrams.
The active coordinate-based views are the PDB 1EHZ animation on slide 8 and the PDB 1GAX
study and PDB 1ASY render on slide 21. See the molecular motion and protein structure study
records above.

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
- **21C slide 13.** The production notes for the 21C tRNA refresh credit Neil Voss for the
  original course schematic, then on source slide 24. On December 23, 2026, OpenAI Codex
  revised `tr21-editing-cycle.drawn.svg` to separate the labels, show the attached bond,
  and show hydrolysis at the synthetase editing site and the released amino acid alongside
  intact tRNA. The revised SVG keeps both transitions and the original three stages. The
  X and tRNA shapes are simplified symbols. The review compared the preceding SVG (SHA-256
  `2f495dda1c345e1d7ae45342797954b023e219af9de9fdfc05255d63359308cc`) and a 680 px render
  of the revision with the maintained artwork.
- **21C slides 17-19.** The wobble introduction gives the orientation cue in native text and
  refers back to the alanine example. The earlier image had displayed the three CGN answers
  before the inosine prompt. The pairing-rule image and the answer image remain on their
  respective slides.
- **21B slide 24.** The course copy of OpenStax Figure 15.11 now gives the authors, book, license,
  change notice, and free-access notice in the visible citation. Its image bytes are unchanged.
  Djot single-asterisk strong emphasis restores the intended formatting in both decks.
