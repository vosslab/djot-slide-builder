# Lecture 18 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

Practice materials: [UNIT_3_STUDENT.md](../../practice/UNIT_3_STUDENT.md) and
[UNIT_3_KEY.md](../../practice/UNIT_3_KEY.md). The revised cover and slide 2 in each deck, and
the final practice versions, define current scope and task wording.

## Content currency

- **18D5-7.** The primer and gap slides label the flush terminal primer as a simplified
  model for the missing 3&prime; OH. The original BIOL 301
  [telomere-daughter-ends.drawn.svg](assets/lect18d-telomeres_packaging/telomere-daughter-ends.drawn.svg)
  adds the leading-end trimming step and shows a lagging C strand that can end short of
  the parental duplex before primer removal. [End replication evidence](https://pubmed.ncbi.nlm.nih.gov/38418884/).
- **18D10.** The revised original BIOL 301
  [telomere-end-extension.drawn.svg](assets/lect18d-telomeres_packaging/telomere-end-extension.drawn.svg)
  shows four states. Telomerase extends the G-rich 3&prime; end in B. CST with polymerase
  alpha-primase fills in the C strand in C. The processed end in D keeps a G-rich
  3&prime; overhang. [End replication evidence](https://pubmed.ncbi.nlm.nih.gov/38418884/).

## December 24, 2026 course artwork

The BIOL 301 course team drew the following vector figures. Placement numbers follow the
current Djot decks.

### DNA structure

- **18B:15.1, Mixed Ring Sizes Fit the Width.** `dna-base-pair-width-test.drawn.svg` takes ring
  and sugar-attachment positions from A:DA5 and B:DT20 in Drew et al.'s
  [PDB 1BNA](https://doi.org/10.2210/pdb1bna/pdb) (CC0 structural data). The model aligns the
  left C1&prime; marks and holds the facing-edge spacing constant. At right, T-T falls short
  of the A-T guide and A-A extends beyond it. The model compares projected sugar spans of
  about 1 nm for standard pairs. The roughly 2 nm measurement refers to the entire double
  helix. Ask whether A-C and G-T would also pass the width test before checking donor and
  acceptor positions.
- **18B:16.1, How Do the Pairing Edges Line Up?** `dna-watson-crick-contact-atoms.drawn.svg`
  projects those same A-T residues and A:DG4/B:DC21 onto their fitted ring planes at the
  same scale. Modeled hydrogens point along two A-T and three G-C donor-to-acceptor contacts.
  Have students trace the solid N-H bonds to the donor bases before giving the counts.
  The speaker notes connect the standard keto forms to Donohue's historical role.

The earlier `dna18-slide27-width-classes.drawn.svg` and
`dna18-slide30-watson-crick-pairs.drawn.svg` placements drew on the Spring 2024 18B course
sequence (pp. 27 and 30) and are retired.

### Lagging-strand junction

The three close-ups hold one junction fixed on the lagging side of a rightward fork. Each
fragment has RNA at its own 5&prime; end. The Spring 2024 18C lecture (pp. 49, 50 and 58)
supplied sequence context.
[OpenStax _Biology 2e_, section 14.4](https://openstax.org/books/biology-2e/pages/14-4-dna-replication-in-prokaryotes).

- **18C:24.1, Grow a Fragment Away From the Fork.** `okazaki-junction-grow.drawn.svg` follows
  the newer fragment's 3&prime; OH as it grows left toward the older primer highlighted for
  replacement. The subdued primer belongs to the newer fragment and stays in all three views.
- **18C:25.1, Replace an Internal Primer With DNA.** `okazaki-junction-replace.drawn.svg`
  shows paired bases at the join and a backbone nick between the new 3&prime; OH and the old
  5&prime; phosphate. The inset compares the nick with an internal gap that has empty sites
  and an available 3&prime; OH. Bacterial DNA polymerase I can couple RNA removal and DNA addition.
- **18C:26.1, Seal the Nick.** `okazaki-junction-seal.drawn.svg` highlights the phosphodiester
  bond made by ligase. Base pairing and the newer primer stay as shown on the preceding slide.

The 18D terminal-gap activity at 5.1 and 6.1 keeps the same horizontal strand polarity.
The earlier junction figures `dna-fork-49-extend.drawn.svg`,
`dna-fork-52-replace-primer.drawn.svg`, and `dna-fork-53-ligated.drawn.svg` are retired.

### Chromosome copying and packaging

- **18D:18.1, S Phase and Condensation Are Separate.**
  `chromosome-copy-and-condensation.drawn.svg` uses matching locus marks to follow one G1
  duplex into two held-together G2 sisters and then the same two sisters at metaphase.
  Students distinguish DNA copying from later condensation. The preceding 1AOI animation
  shows DNA wrapped around the histone core. One click reveals the nested views from slide 25
  so students can trace packaging within one sister.
- **18D:24.1, DNA Packing in the Classic Model.** `chromatin-axis-continuity.drawn.svg` traces
  one chromatin chain out and back along a modeled protein axis. The regular 30 nm fiber is
  a proposal in that model. ChromEMT found irregular 5-24 nm chains in the cells studied.
  [Ou et al. (2017)](https://pubmed.ncbi.nlm.nih.gov/28751582/).
- **18D:25.1, Compare the Scales in the Classic Model.** `chromatin-nested-views.drawn.svg`
  uses dashed regions to follow one portion of a metaphase sister pair through a looped
  domain and a nucleosome chain to the double helix. The classic widths distinguish one
  condensed chromatid (700 nm) from the pair (1,400 nm). In the ordering check on 18D:26,
  choice C names the single condensed chromatid in the classic model. Widths are approximate
  and follow Spring 2024 18D pp. 18-19, Campbell Fig. 16-21 and
  [OpenStax _Biology 2e_, section 14.2](https://openstax.org/books/biology-2e/pages/14-2-dna-structure-and-sequencing).

The earlier `chrom18-cell-cycle-packaging.drawn.svg`, `chrom18-scaffold-loop-model.drawn.svg`,
and `chrom18-packing-pathway.drawn.svg` are retired.

## December 2026 redesign

- **18B.** "What Do the Base Counts Say?" retains the historical human, maize, and octopus
  measurements. The percentages agree with the historical compilation in [Genes Are DNA, chapter
  1](https://contents.kocw.net/KOCW/document/2015/chungnam/limhyounsub/1.pdf). The 1951 salmon-sperm
  article cited below is background for Chargaff's program and is not the source for all three
  table rows. Photo 51 appears once, beside "Franklin Had Mad Skills." Visible attribution links
  the Wellcome plate and license and identifies the square crop. The later-life Crick portrait
  credits Marc Lieberman, derivative creator Materialscientist, and cropper JB Hoang Tam with
  their Commons record and CC BY 2.5.
  The B-DNA lesson keeps the coordinate-based 1BNA motion, its virtual `.animated.gif` path, and
  the corresponding GIF fallback. Both video-assignment placeholders retain their hidden state.
- **18C.** The meeting stops at "Predict the New-Strand Directions" before the answer. It resumes
  at "Return: Fix the Growing-End Arrows." The band diagram on "Which Model Survives Each Round?"
  is course artwork representing the observations in [Meselson and Stahl
  (1958)](https://doi.org/10.1073/pnas.44.7.671). Round 1 rules out conservative copying. Round 2
  rules out dispersive copying. The live route omits the former 18C:75 raster, whose attribution
  remains unresolved below. Proofreading stays visible in the terminal-mismatch diagram.
- **18D.** "Where Are the Telomere Signals?" shows the unaltered `chrom18-telomere-fish.jpg`.
  The exact file SHA-256 is
  `ba56d5099fb146beaeccb7559470190a0fb4d9c14822cde12972a1bf97953ec3`. The 18D file,
  `c22e-telomere-fish.jpg`, and `rv23-telomere-fish.jpg` match the NIGMS downloadable JPEG
  byte for byte. Hesed Padilla-Nash and Thomas
  Ried (NCI) are credited on [NIGMS Image Gallery entry 2626](https://www.nigms.nih.gov/image-gallery/2626).
  The [gallery](https://www.nigms.nih.gov/image-gallery) states CC BY-NC-SA 3.0. The image shows
  where signals cluster on already copied human metaphase chromosomes. It has no scale bar or
  time series. The same-DNA compaction comparison keeps DNA amount, packing, and accessibility
  separate.

Historical production entries below keep original source-slide numbering. The sections above
identify the revised teaching route and the December 24 artwork.

## [lect18a-2027_biol301_announcements.djot](lect18a-2027_biol301_announcements.djot)

This is an announcements template. Agenda, observance, weather, icebreaker, next-class,
course-content, and announcement slides still contain `REPLACEME` instructions. It supplies no
settled OpenStax reading or content activity; do not treat template prompts as course facts.

## [lect18b-common_lecture-dna_structure_story.djot](lect18b-common_lecture-dna_structure_story.djot)

Slide 2 cites OpenStax *Biology 2e* section 14.1, [*Historical Basis of Modern Understanding*](https://openstax.org/books/biology-2e/pages/14-1-historical-basis-of-modern-understanding),
and section 14.2, [*DNA Structure and Sequencing*](https://openstax.org/books/biology-2e/pages/14-2-dna-structure-and-sequencing). Section 14.1 supports Chargaff's equalities and the
historical evidence sequence; section 14.2 supports complementary purine-pyrimidine pairing,
constant helix width, and DNA structure. OpenStax is CC BY-NC-SA 4.0; the NonCommercial condition
applies to the cited OpenStax material, not to original course artwork. These readings support
the stated concepts, not every disputed detail of the historical narrative.

The Chargaff calculation on slide 7 asks for an individual written commitment (60 seconds)
and partner comparison (45 seconds). Slide 8 gives the worked result and 30 seconds to revise. The
standalone practice asks students to calculate A, T, and C from G = 22% with arithmetic: work
alone 2 minutes, compare 2 minutes, revise 1 minute. Feedback checks A + T + G + C = 100%, A = T,
and G = C; the key gives 28%, 28%, 22%, and 22%. This adapted task comes from Biology Problems,
`problems/molecular_biology-problems/chargaff_dna_percent.py`, by Neil R. Voss, CC BY 4.0. The
lecture's historical values are from Chargaff et al. (1951), "The Composition of the
Desoxyribonucleic Acid of Salmon Sperm," *JBC* 192:223-230,
[doi:10.1016/S0021-9258(18)55924-X](https://doi.org/10.1016/S0021-9258(18)55924-X).
The historical record also draws on Watson and Crick (1953), [doi:10.1038/171737a0](https://doi.org/10.1038/171737a0),
Franklin and Gosling (1953), [doi:10.1038/171740a0](https://doi.org/10.1038/171740a0),
Donohue (1956), [doi:10.1073/pnas.42.2.60](https://doi.org/10.1073/pnas.42.2.60), and
Nature's 2023 [historical review](https://www.nature.com/articles/d41586-023-01313-5).

### Objective check 18B

On physical slide 3, **Evidence Constrains a Model**, use the opening recap to retrieve the
transformation result from 17C. Give 10 seconds to write one observation, 5 to compare or
recall the contrasting result, and 5 to revise after the reveal. Descendants made capsules
when protein or RNA was destroyed. They failed to make capsules when DNA was destroyed. If a
response names an investigator or molecule, ask what the descendants made under each condition.
Keep the 45 seconds for the two structural predictions. Slides 5-6 compare a prediction with
measured evidence. Unit 3 practice p. 38 returns to inheritance.

Robert F. Weaver, *Molecular Biology*, 5th ed. (2012), section 2.1, describes the inherited
change and the evidence identifying DNA. The original Neil Voss `dna18-evidence-path.drawn.svg`
traces the structural evidence that follows the recall.

### Photo 51 model check

Physical slide 11 replaces the open sketch discussion with 15 seconds to sketch the X and
commit to a shape. Reveal the separate classroom simulation and give students 20 seconds to
mark a vertical gap between spot rows and choose a model with a reason. Give 20 seconds to compare
both claims and 15 seconds to revise using slide 12. The X supports a helix. Model 1 predicts
the simulated 4 mm gap, and its closer rows indicate a longer repeat along the fiber than model 2
with its predicted 8 mm gap. The millimeter values describe the classroom simulation, while the
approximately 2 nm DNA width sets up the base-pairing comparison on slides 14-16.

James D. Watson et al., *Molecular Biology of the Gene*, 7th ed. (2013), chapter 4, Box 4-2,
identifies the X and horizontal layer lines and links layer-line spacing to the roughly 3.4 nm
B-form pitch. Stephen Neidle, *Principles of Nucleic Acid Structure* (2008), §3.1.1, explains
the reciprocal relationship and how fiber diffraction constrains the diameter. Barkley and
Major, *Interactive Lecturing* (2018), ALT 19, informs the solo response and peer comparison.

### Course-authored DNA structure diagrams

Original, transparent course diagrams are by Neil Voss. They use original shapes and labels,
not traced or copied third-party figures. The `dna_structure.py` recipe in
`~/nsh/svg-creative-tools/illustrations/biol301/` is the source for the grouped structure
schematics. Their molecular-site boxes and ring silhouettes are explanatory schematics, not
complete atom-by-atom structural formulas. The base diagrams do not claim atom-level hydrogen-
bond geometry. Slides 4-5, 15, 27-28, 30-31, 34-37, 44, 55, and 70 use original evidence-path,
X-ray method/clue, pair-width, tautomer, base-pair, complementary-strand, model, or dramatization
figures. The historical slide 5 X-shaped pattern is a conceptual illustration, not Photo 51.
The current deck contains one Photo 51 placement, beside "Franklin Had Mad Skills." Historical
slide 55 reuses the course-authored
A-T/G-C donor-and-acceptor diagram from `dna18-slide30-watson-crick-pairs.drawn.svg`; slide 63
uses a native evidence table, not an added figure. Slide 70 uses no film still, actor likeness,
or poster art. OpenStax and the historical papers are scientific concept references only for
these original drawings.

Slide 45 uses the actual-atom rendering source
`assets/lect18b-common_lecture-dna_structure_story/dna18-1bna-atoms.animated.webp`. The Djot's
`.animated.gif` reference is a virtual export path: the builder creates and embeds a GIF in
`Pictures/` from the WebP source. The animation uses the 486 deposited ATOM records for chains A
and B from PDB 1BNA; non-polymer records such as waters are excluded. The original coordinates
are rigidly rotated around their longitudinal axis. No atom, bond, or residue geometry was
invented. Chain A is sky blue and chain B teal; the source is 600 x 640 px, 60 frames at 200 ms
per frame, with transparency. The structure data are CC0. Cite [RCSB PDB 1BNA](https://www.rcsb.org/structure/1BNA)
and Drew et al. (1981), "Structure of a B-DNA dodecamer: conformation and dynamics," *PNAS*
78:2179-2183, [doi:10.1073/pnas.78.4.2179](https://doi.org/10.1073/pnas.78.4.2179). This
replaces the schematic-ladder animation; the rendered atom structure is not a schematic.

### Historical and licensed images

| Slide | Image and source | License and treatment |
| --- | --- | --- |
| 12, 17 (historical) | Rosalind Franklin in Paris, [CSHL](https://www.cshl.edu/archives-blog/rosalind-franklin-would-be-100-years-old-today/) credits photographer Vittorio Luzzati. | Retired from active slides: the [Commons file](https://commons.wikimedia.org/wiki/File:Rosalind-franklin-in-paris.jpg) asserts CC BY-SA 4.0 but does not establish the photographer's or rights holder's authorization. Preserved in `assets/lect18b-common_lecture-dna_structure_story/archive/`. Earlier slide numbers describe the former source. |
| Franklin and Wilkins | Maurice Wilkins with a molecular model, King's College London archive, digitized by [Wellcome Collection](https://wellcomecollection.org/works/anxechp8). The [IIIF manifest](https://iiif.wellcomecollection.org/presentation/v2/b2004933x) names Wilkins as a contributor but does not identify the photographer; it states copyright King's College London and attribution Wellcome Collection. | CC BY-NC 4.0; the NonCommercial term is stated in the visible slide credit. |
| Franklin Had Mad Skills | Photo 51, made by Rosalind Franklin and Raymond Gosling at King's College London in May 1952. The crop is from the Wellcome IIIF digitization of the glass plate, catalogued as work s2juwd5r. See [Wellcome record](https://wellcomecollection.org/works/s2juwd5r), [IIIF manifest](https://iiif.wellcomecollection.org/presentation/v2/b2006486x), and [King's College London history](https://www.kcl.ac.uk/the-story-behind-photograph-51). | CC BY-NC 4.0. The square crop removes most surrounding plate and scan background; orientation and grayscale tones are retained, and exposure content is unchanged. Visible credit identifies Franklin and Gosling, King's College London Archives / Wellcome, and CC BY-NC 4.0. |
| Watson and Crick | James D. Watson, National Cancer Institute / NIH, [Wikimedia file page](https://commons.wikimedia.org/wiki/File:James_Dewey_Watson.jpg); Francis Crick, photograph Marc Lieberman, derivative by Materialscientist, further crop by JB Hoang Tam, [Wikimedia file page](https://commons.wikimedia.org/wiki/File:Francis_Crick_crop_(cropped).jpg). | Watson is a U.S. federal-government work in the public domain in the United States, not CC0. Crick is CC BY 2.5. Both are later-life portraits, not period photographs; the on-slide credits name their respective sources and terms. |

Franklin and Gosling's X-ray findings appeared alongside the Watson-Crick model in *Nature* in
1953. Photo 51 supports a helix; other measurements and collaborators' evidence constrain
strand number and dimensions. Franklin's contributions received uneven recognition;
documented exchanges do not settle permission or consent. Do not repeat claims that her work
was uncredited for decades, first made known by the 1968 memoir, or shared without her knowledge.
King's history dates the Photo 51 camera setup to May 2, 1952, and development to May 6, 1952;
the Wellcome manifest lists March 1953 as the creation/catalogue date. Exact archival handoff and
submission dates remain unverified. The historical summaries distinguish measured
evidence from later model interpretation. Slide 48 states Franklin was not a 1962 Nobel laureate.

Slides 26 and 32-34 connect pairing specificity to the X-ray width constraint and Chargaff's
equalities. The earlier pair comparison showed A (left) with T (right) and two dotted hydrogen
bonds, then G (left) with C (right) and three. These counts are for each standard pair in
complete double-stranded DNA. Slides 37-38 retain the complementary-sequence problem and reveal
in their established order.

## [lect18c-dna_replication.djot](lect18c-dna_replication.djot)

Slide 2 cites OpenStax *Biology 2e* sections 14.3-14.6: [*Basics of DNA Replication*](https://openstax.org/books/biology-2e/pages/14-3-basics-of-dna-replication),
[*DNA Replication in Prokaryotes*](https://openstax.org/books/biology-2e/pages/14-4-dna-replication-in-prokaryotes),
[*DNA Replication in Eukaryotes*](https://openstax.org/books/biology-2e/pages/14-5-dna-replication-in-eukaryotes), and [*DNA Repair*](https://openstax.org/books/biology-2e/pages/14-6-dna-repair). They support replication models,
fork mechanics, bacterial and eukaryotic examples, telomere replication, proofreading, and DNA
repair. OpenStax is CC BY-NC-SA 4.0; the NonCommercial term applies to that source. Slide 2 and
figure citations preserve the course reading coverage.

The strand-direction activity on slide 18 gives 2 minutes to draw and label and 2 minutes to
compare and revise before the break. Slide 19 gives feedback after the break and traces 5' to 3'
polymerase extension. Standalone
practice uses a bacterial four-protein fork-triage case: match helicase, single-strand binding
protein, primase, and ligase to observations; work 3 minutes alone, compare 3 minutes, revise
and defend for 2 minutes. Feedback distinguishes opening the duplex, stabilizing open strands,
starting synthesis, and joining fragments. It adapts
`problems/matching_sets/molecular_biology/dna_replication_enzymes-biol_301.yml` from Biology
Problems and is credited to Neil R. Voss, *Biology Problems*, CC BY 4.0. The student task also
credits OpenStax *Biology 2e*, CC BY-NC-SA 4.0.

### Course-authored replication diagrams by recipe

The original course SVGs are authored by Neil Voss with Codex assistance. OpenStax figures are
not embedded in these diagrams; cited sections supply concepts and carry the CC BY-NC-SA 4.0
NonCommercial condition.

- `replication_models.py`: slides 8-10 show starting strands, separated templates, and daughter
  duplexes; slide 12 compares conservative, semiconservative, and dispersive models across two
  rounds; slide 83 summarizes the branching products. Original strands use blue/teal and new DNA
  orange. The schematics do not encode measured length or DNA fraction.
- `nucleotide_addition.py`: slides 31-34 show incoming T paired to template A, the dTTP
  identification prompt and reveal, and incorporation with pyrophosphate release. Slide 34 leaves
  a free 3' OH at the growing end. Structural groups and contacts are schematic; no atom-level
  geometry or distances are implied.
- `replication_fork.py`: slide 25's fork-protein diagram; slides 37-53's fork prediction,
  answer, leading/lagging strand and Okazaki-fragment sequence; slides 58-61's review; and slides
  65-66's replisome and trombone-loop figures. The slide 37 prompt leaves new strands blank; slide
  38 checks their direction and ends. At a rightward fork, the upper template is read 3' to 5'
  and the leading strand grows rightward; the lower template supports leftward Okazaki fragments.
  The looped replisome is a teaching model, not a claim that every organism uses the same protein
  arrangement.
- `dna_repair.py`: slides 68, 70-75, and 77-80. The repair-strand diagrams distinguish a
  terminal mismatch during copying (slides 72-73) from an internal mismatch repaired after
  copying (slides 68 and 71). Nucleotide excision repair removes a short region from one damaged
  strand, fills the gap using the intact strand, and seals the nick. Former slide 75 used the
  supplied `assets/lect18c-dna_replication/repair18-75-goodsell.png`, SHA-256
  `3d38f62237d3bfa30ddbd7e91e9d2904692dbe2c8fe7458a01eb853948063b47`. The local production
  notes identify a render of [PDB 1KLN](https://www.rcsb.org/structure/1KLN), the DNA-bound mutant
  *E. coli* Klenow fragment from [Beese, Derbyshire, and Steitz
  (1993)](https://doi.org/10.1126/science.8469987), and name Goodsell Oxillustrate. The 1122 x
  848 transparent PNG has pink protein and orange/coral DNA. The [PDB-101 DNA Polymerase
  page](https://pdb101.rcsb.org/motm/03) shows a different RasMol rendering, with gray protein and
  green/purple DNA in the upper-left image of its three-polymerase panel. The PDB coordinate data
  are CC0 1.0. That status and the separate MotM illustration license do not document the
  supplied PNG's authorship. The supplied raster remains stored and held until its renderer scene
  or original production evidence confirms authorship and the source coordinates.

### Initiation and fork motion on 18C

The two Voss Lab Protein Structure Animator previews use drawn parental DNA and Rust
`illustrate` projections. The virtual GIF references embed the WebP loops as GIFs
for Impress. The captions explain the process in the static PDF.

- Slide 11 asks how a ring could encircle a strand without a free end. Have students
  sketch, compare and revise after slide 12. Immediate visual feedback follows the
  prediction approach in James Lang, *Small Teaching* (2021), "Predicting",
  "Provide Fast Feedback".
- Slide 12 uses [the origin loop](assets/lect18c-dna_replication/replication-origin.animated.webp).
  The 18-second E. coli schematic distinguishes DnaA opening the origin from DnaC
  loading DnaB. The ring drawings give way to two views of a related bacterial DnaB.
  See the animator's `examples/replication_origin/README.md` for the simplifications.
- After the break, slide 21 asks what happens to twist if the ends cannot rotate.
  Give 30 seconds to think and compare. Slide 22 uses the revised
  [fork loop](assets/lect18c-dna_replication/replication-fork.animated.webp).
  Compare the one-turn bracket at 8.3 and 11 seconds. Slide 23 gives feedback.
  See the animator's `examples/replication_fork/README.md` for the cutaway and timing.

Both loops use [4ESV](https://www.rcsb.org/structure/4ESV), assembly 1 of
*Geobacillus stearothermophilus* DnaB. The second adds the *E. coli* gyrase core
from [6RKS](https://www.rcsb.org/structure/6RKS). Scale and timing are illustrative.
The two files come from `docs/screenshots/replication_{origin,fork}_demo.webp`
in the animator checkout. Credits identify Voss Lab, CC BY 4.0 and CC0 structural data.

The earlier December 23 reviewed edition is preserved for student comparison in
`biol301/practice/replication_fork/`. Its unmodified `animation.mp4` and `poster.webp` come from
`~/nsh/protein-structure-animator/output/fork_review/before_markup/`; `frame_154.png` and
`frame_208.png` come from that directory's `frames/` subdirectory. Their respective SHA-256
hashes are `ff9b918a01ca4412f7863f64e8fb83903759cbd84b7b29ff1721ea860233d3e0`,
`74251688d0768fc0b9cb3b43ceb14eafffeda8702143dc490c706ceeed08b721`,
`7cb93bbcce74ab7f470e67106c7281837376110b5f22eb3b4b09ca44c2607431`, and
`4c41893308942a9e8a4ff687fc4329aff0cfb5f8739dc087fe744544c8434cc3`. The frames correspond
to the 7.7- and 10.4-second comparison in the practice activity. Keep these files together: newer animator builds
use different timing, so their media and timestamps are not interchangeable with this edition.
Retain the original Voss Lab, CC BY 4.0 and CC0 PDB credits and the illustrative limits above.

### Meselson-Stahl predictions and feedback

Neil Voss's BIOL 301 course artwork, drawn with Codex assistance on December 23, 2026, is
generated by `illustrations/biol301/replication_density.py` in `~/nsh/svg-creative-tools/`.
The recipe reuses the DNA duplex drawing from `replication_models.py`. Both new figures are
original vector schematics. The lecture assets folder also contains the two earlier SVGs.

- **Read the Three Predictions.** `meselson-stahl-density-predictions.drawn.svg` puts all six
  predictions on the same light-to-heavy scale. The dispersive model has a single band after
  round two, between the light and halfway density positions. Thickness and intensity are
  qualitative. [OpenStax, _Biology 2e_, section 14.3](https://openstax.org/books/biology-2e/pages/14-3-basics-of-dna-replication)
  explains the competing models. [Meselson and Stahl's retrospective](https://explorebiology.org/summary/genetics/how-dna-replicates)
  confirms the predicted shift for dispersive copying.
- **Feedback: One Old Strand in Each First Copy.** `meselson-stahl-bands-and-duplexes.drawn.svg`
  shows simplified historical observations above a separate semiconservative strand model.
  The round labels summarize the data at 1.0 and 1.9 generations in Fig. 4. The two example
  duplexes show one heavy strand paired with one light strand and two light strands paired
  together. Blue marks heavy nitrogen and orange marks light nitrogen. Band positions are
  qualitative and the strand lengths are schematic. [Meselson and Stahl (1958), Figs. 4 and 6](https://doi.org/10.1073/pnas.44.7.671).

### Objective check 18C

On physical slide 9, keep the feedback on the two density-band comparisons. Replace the
walkthrough of strand inheritance with 30 seconds to draw the original paired A G and T C
strands and both first-round duplexes. Give 15 seconds to compare or trace each original strand
to its product and 15 seconds for the spoken key and revision. Old A G pairs with new T C.
Old T C pairs with new A G. The products share the same base pairs in this segment, and each
retains a different template strand. Show both duplexes side by side on the board. The slide's
figure continues to depict the round-two bands and examples.

Campbell *Biology*, 12th ed. (2020 local copy), Concept 16.2, "The Basic Principle: Base
Pairing to a Template Strand," gives the original duplex, strand separation, and production of
two new complements. Barkley and Major, *Interactive Lecturing* (2018), ALT 19, informs the
draw, compare, and revise sequence.

On physical slide 33, **Choose by Location and Timing**, use the repair comparison time.
Give 30 seconds to match the mechanisms and mark the clues, 15 to compare or explain, and 10
to revise after the key. A shows a G-T mismatch at the growing 3&prime; end, where
proofreading can remove the last base. B shows paired bases beyond the mismatch, so the growing
end has passed it and mismatch repair can act. C shows two covalently linked adjacent thymine
bases, a UV lesion addressed by nucleotide excision repair. The last reveal asks what a linear
chromosome end can lack. Keep that question open for the terminal primer task in 18D.

The [original course diagram](assets/lect18c-dna_replication/choose-dna-repair.drawn.svg) aligns
the base positions in all three cases. Watson et al., *Molecular Biology of the Gene*, 7th ed.
(2013), chapter 10, pp. 314-316 and 328, and OpenStax *Biology 2e*, section 14.6, support the
mechanisms. Barkley and Major, *Interactive Lecturing* (2018), ALT 19, informs the response cycle.

For an independent check, allow 1 minute to explain why the same G-T mismatch calls for
proofreading when G is the newest base and mismatch repair when paired bases follow it.
Take 30 seconds to check and revise. If students choose the same mechanism for both snapshots,
ask them to mark each growing tip.

## [lect18d-telomeres_packaging.djot](lect18d-telomeres_packaging.djot)

Slide 2 cites OpenStax *Biology 2e* section 14.2, [*DNA Structure and Sequencing*](https://openstax.org/books/biology-2e/pages/14-2-dna-structure-and-sequencing) (including *DNA Packaging
in Cells*), section 14.3, [*Basics of DNA Replication*](https://openstax.org/books/biology-2e/pages/14-3-basics-of-dna-replication), and section 14.5, [*DNA Replication in Eukaryotes*](https://openstax.org/books/biology-2e/pages/14-5-dna-replication-in-eukaryotes). Section 14.2
supports compaction and packaging levels; sections 14.3 and 14.5 support replication and
telomere replication. OpenStax is CC BY-NC-SA 4.0, and the NonCommercial condition applies to
that source. The claim that a chromosome contains no more DNA at the later observation depends
on the prompt's timing and no-synthesis condition.

*What Does Polymerase Need at the End?* asks where the gap remains. *Feedback: Why the Last
Gap Remains* shows a second diagram with the terminal primer removed. The telomere sequence
presents repeat DNA as a buffer against gene loss, then
explains that unmaintained shortening can eventually expose chromosome ends to damage,
instability, or cell-cycle arrest. Germline, early-development, cancer, and aging claims are
qualified. *Lymphocyte Telomere Length Across Ages* presents the cross-sectional human trend
and individual variation in the study section.

The "Same DNA, Tighter Packaging?" prompt gives 90 seconds for an individual claim and reason,
then 90 seconds to compare and revise before feedback. Standalone practice asks for a corrected
2-3 sentence caption using the timing evidence: 2 minutes alone, 3 minutes with a partner, then
1 minute to revise. No close BPQ match is listed for telomeres or chromatin packaging.

### Thursday graph activity

"Does an Older Parrot Always Have Shorter Telomeres?" and "An Older Bird Can Have Longer
Telomeres" follow "Telomeres and Cancer," before "Packaging of DNA" on the live April 1 route.
Students sketch or describe two filled dots where the older bird's dot sits higher. Give 1 minute
to respond, 1 minute to compare or recheck solo, and 1 minute to check the feedback and revise.
Two slide-authored red outlines on the feedback slide frame about 0.5 RTL at
age 10 and 1.0 RTL near age 17. The pair illustrates individual variation within the downward
group trends. Within-bird change requires measurements over time. Housing history was observed,
so the separation between the fitted curves supports an association within the sample.

Denise Aydinonat, Dustin J. Penn, Steve Smith, Yoshan Moodley, Franz Hoelzl, Felix Knauer, and
Franz Schwarzenberger (2014), \"Social Isolation Shortens Telomeres in African Grey Parrots
(*Psittacus erithacus erithacus*),\" *PLOS ONE* 9(4), e93839.
[Article DOI 10.1371/journal.pone.0093839](https://doi.org/10.1371/journal.pone.0093839).
[Figure 1 and legend](https://doi.org/10.1371/journal.pone.0093839.g001).
The [article copyright notice](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0093839#abstract0)
links [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Figure 1 plots the authors'
study data and carries no separate credit or exception. The local
`assets/lect18d-telomeres_packaging/aydinonat-2014-parrot-telomeres-fig1.png` is the complete,
byte-identical [publisher PNG](https://journals.plos.org/plosone/article/figure/image?download=&id=10.1371%2Fjournal.pone.0093839.g001&size=large).
Both slides use the full figure at its original proportions. The prompt identifies the filled
dots. The speaker notes give the full dot and curve key because the dashed curve is faint.

### Course-authored DNA-end and packaging diagrams by recipe

`dna_ends.py` in `~/nsh/svg-creative-tools/illustrations/biol301/` is the reusable source recipe
for DNA-end diagrams. Original drawings by Neil Voss show strand polarity and terminal
structures with schematic lengths and spacing. The active figures show the terminal primer
(`telomere18-06-primer.svg`), end gap (`telomere18-07-gap.svg`), telomere buffer
(`telomere18-09-gene-buffer.svg`). The earlier telomerase extension graphic
(`telomere18-13-telomerase.svg`) was replaced on what was then 18D slide 9.
The earlier later-rounds diagram and the strand-direction and nucleotide question/reveal
sequence (former slides 31-34, from `nucleotide_questions.py`) belong to the earlier source.

Other current course diagrams illustrate topology, telomeres in cancer, S phase and
condensation, and the classic packaging model. Earlier separate figures covered critical
shortening, cell-lineage trajectories, territory/loop organization, and a schematic 22-autosome-pair
and XY karyotype without diagnostic banding. OpenStax sections support the concepts. The
NonCommercial term applies to that source. *DNA Packing in the Classic Model* and *Compare the
Scales in the Classic Model* present the textbook sequence as a model. The qualification uses
OpenStax section 14.2 and ChromEMT: Ou et al., "ChromEMT: Visualizing 3D chromatin structure and compaction in
interphase and mitotic cells," *Science* (2017), [PMID 28751582](https://pubmed.ncbi.nlm.nih.gov/28751582/).

The other active third-party figures are:

- *Where Are the Telomere Signals?* uses the telomere FISH image by Hesed Padilla-Nash and Thomas Ried, NCI, [NIGMS Image Gallery](https://www.nigms.nih.gov/image-gallery/2626), under the gallery-wide [CC BY-NC-SA 3.0 terms](https://creativecommons.org/licenses/by-nc-sa/3.0/). Used unaltered for noncommercial teaching. The image shows bright signals at chromosome ends and has no scale bar.
- *Lymphocyte Telomere Length Across Ages* uses Aubert et al. (2012), Figure 2A,
  [doi:10.1371/journal.pgen.1002696.g002](https://doi.org/10.1371/journal.pgen.1002696.g002),
  CC BY 4.0. The standalone `chrom18-lymphocyte-panel.png` uses the same 830 × 810 crop as the
  former SVG viewport, starting at (110, 0) in the publisher's Figure 2 raster. The crop keeps
  the full lymphocyte data panel with its tick values and n=835. The slide supplies the shared axis
  titles and units as editable text. Its cross-sectional age association does not establish a person's age or a
  within-person rate.
- `DNA Wraps Around Histones` uses the original animator view of PDB 1AOI documented below.
  The former Goodsell still remains in the assets and is used in 24C.

*S Phase and Condensation Are Separate* distinguishes DNA amount doubling in S phase from
later chromosome condensation.

### 1AOI nucleosome on 18D

`DNA Wraps Around Histones` replaces `chrom18-goodsell-nucleosome.tif` with the full
Voss Lab Protein Structure Animator WebP `assets/lect18d-telomeres_packaging/1aoi-nucleosome.animated.webp`
(SHA-256 `3021ab02e3474b6049c48527b9d9836bc8502c31931ef562adff36ac3a848982`).
The virtual `.animated.gif` reference asks the slide build to convert the sibling WebP; no
GIF is stored. The visible credit identifies the CC BY 4.0 animation, GIF conversion, and
CC0 [PDB 1AOI](https://www.rcsb.org/structure/1AOI) data.

The solo cue directs attention to gold and orange DNA winding around the multicolored
histone core. The camera tips the disc to reveal the path; the atoms do not move. The first
frame already shows DNA around the core, allowing the PDF still to support the cue. This is
one nucleosome, a simplified first level of chromatin organization, not a fixed ladder of
higher-order packing. The model does not show a complete chromatin fiber.

The full 160-frame, 16 fps, approximately 10-second transparent animation is copied unchanged
from `protein-structure-animator/output/showcase/1AOI/animation.webp`, not the shortened
README preview. Its input `output/inputs/1AOI.cif` SHA-256 is
`24a18ac6c02cb4ac1bb455b59360b6d514a39dbc1e9f01b4be9a54533d0ea10d`; selected CIF
SHA-256 is `fcaa2212460937a4efffe192dbeb6549bb10fc13060ae2d9e7805a2f5e508ddb`
(12,366 atoms). The renderer executable SHA-256 was
`1ebc120a1fcd80ed35610c06551a857f15498c03a844b3362200bf74a59ec70f`.
The animator notes identify DNA chains I and J and eight histones; 31 residues across
A, B, C, and G are absent from the deposit, and waters and six manganese ions are omitted.
The pinned mmCIF flags an A7P entity mutation and sequence conflicts; this is a deposited
structure, not a claim of a wild-type sequence.
To regenerate from the animator root after its documented input download, set `illustrate` to
the native renderer executable and run
`source source_me.sh && python3 builders/build_nucleosome.py --illustrate "$illustrate"`.
Sampled frames 0, 40, 80, and 120 were inspected; assembled ODP and PDF remain for manager review.

## Objective check 18D

Physical slide 10 revisits the terminal gap from slides 5-6. Students trace the two directions
of DNA growth, identify the new primer as the source of a 3&prime; end, and revise after the
on-click feedback. The prompt uses 30 seconds for writing and revision within the existing
explanation. The germ cell and embryo examples stay on the slide. Slide 27 sends students back
to the final primer and asks them to explain how telomerase helps maintain chromosome ends.

The concept source is James D. Watson, Tania A. Baker, Stephen P. Bell, Alexander Gann, Michael
Levine, and Richard Losick, *Molecular Biology of the Gene*, 7th ed. (2013), ch. 9, "Finishing
Replication," Figs. 9-38 and 9-39, pp. 305-306. `telomere-end-extension.drawn.svg` is original
BIOL 301 vector artwork. It aligns the same right-hand chromosome end across four snapshots
and keeps the upper G-rich DNA and lower C-rich DNA orientations. See
[Content currency](#content-currency) for the revised extension and fill-in model.

### Packaging checks

On physical slide 16, **Both Kinds of Chromosomes Need Packing**, give 15 seconds to name
one step for each chromosome example, 10 to compare or check, and 5 to revise after the key.
Point back to the original topology schematic on slide 4. Bacterial DNA supercoils and proteins
help organize it in the nucleoid. Eukaryotic nuclear DNA wraps around histones to form
nucleosomes, and chromatin folds further. Ask students who describe shape to give a packing
step. The 1AOI animation on slide 17 follows DNA wrapping around histones.

In the existing slide 18 explanation, use the upper `chromosome-copy-and-condensation.drawn.svg`
to show when one DNA double helix becomes two copies. Point to the same two sisters in G2 and
metaphase. Click to show slide 25's `chromatin-nested-views.drawn.svg` in the lower row. Use it to
connect the double helix to nucleosomes, then explain the proposed regular fiber and folded
loops of the classic model. Each chromatid has its own packed loops. The two sisters were
already present before condensation. Both diagrams are existing original BIOL 301 artwork.
ChromEMT found irregular chromatin chains in the cells studied. [Ou et al. (2017)](https://pubmed.ncbi.nlm.nih.gov/28751582/).

On slide 19, **Same DNA, Tighter Packaging?**, retain 90 seconds to work, 60 to compare
or check, and 30 to reveal and revise. Slide 20 reinforces the compaction explanation.
At the marked locus, access may decrease if packing obscures the binding surface. The same
sisters condense and total DNA stays the same. Unit 3 practice p. 41 revisits the distinction
in a caption, and 24C returns to access and regulation.

T. A. Brown, *Genomes*, 2nd ed. (2002), section 2.3.1, supports the bacterial example.
Bruce Alberts et al., *Molecular Biology of the Cell*, 4th ed. (2002), chapter 4, "DNA and Its
Packaging in the Chromatin Fiber" and "The Global Structure of Chromosomes," covers the
classic folding model and how nucleosome arrangement affects access.

#### Two DNA packing models

Physical slide 16 gives students visual evidence before they match the mechanisms. In 15 seconds,
they trace each double helix, point to a crossing or wrap, and write each match. They have
10 seconds to compare or explain their evidence solo, then 5 seconds to revise after the reveal.
The key links A's over-under crossings to supercoiling and B's turns around the histone cores
to nucleosome formation. The 1AOI animation on slide 17 lets students trace that wrap from
another angle.

[Two DNA packing models](assets/lect18d-telomeres_packaging/two-dna-packing-models.drawn.svg)
is original BIOL 301 vector artwork. Each navy path traces a double helix. A simplifies a
typical circular bacterial chromosome to a closed loop with alternating over-under crossings
and representative DNA-binding proteins. B shows a segment of a linear nuclear chromosome with
two disc-shaped histone cores, each wrapped by about 1.65 turns of DNA, and linker DNA between
them. The panels are schematic and use independent scales.

Concept references are T. A. Brown, *Genomes*, 2nd ed. (2002), section 2.3.1, "The physical
structure of the prokaryotic genome," and Bruce Alberts et al., *Molecular Biology of the Cell*,
4th ed. (2002), chapter 4, "Chromosomal DNA and Its Packaging in the Chromatin Fiber."
