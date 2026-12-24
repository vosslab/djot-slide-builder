# Lecture 11 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## [lect11b-enzymes.djot](lect11b-enzymes.djot)

- Cupincin graph exercise. After the temperature and denaturation setup, \"Did They Measure
  Cupincin's Activity at the Curve's Peak?\" and \"The 60 °C Dot Is Highest\" come immediately
  before \"Effects on Enzymes.\" At pH 4, the highest measured activity in Fig. 5B is the dot at
  60 °C. The smooth curve peaks between the 50 and 60 °C dots. One editable arrow on the
  feedback slide points toward the 60 °C dot. The 60/60/60-second sequence adapts Barkley
  and Major (2018), *Interactive Lecturing*, ALT 19, \"Think-Pair-Share.\"
- Figure source. Roopesh Sreedhar and Purnima Kaul Tiku (2016),
  [\"Cupincin: A Unique Protease Purified from Rice (Oryza sativa L.) Bran Is a New Member of the Cupin Superfamily\"](https://doi.org/10.1371/journal.pone.0152819),
  *PLOS ONE* 11(4), e0152819, [Fig. 5](https://doi.org/10.1371/journal.pone.0152819.g005).
  Both panels show the authors' assays, as identified in the legend. The
  [publisher copyright notice](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0152819)
  links to [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
  `assets/lect11b-enzymes/sreedhar-2016-cupincin-activity-fig5.png` is the full, unchanged
  [publisher PNG](https://journals.plos.org/plosone/article/figure/image?download=&id=10.1371%2Fjournal.pone.0152819.g005&size=large).
- Standalone follow-up. [READ_A_FIGURE.md](../../practice/READ_A_FIGURE.md) uses Fig. 5A,
  the pH series measured at 60 °C. Students use the highest dot and a lower dot on either side
  to test the claim that acid always improves cupincin activity. The task gives 2 minutes for
  a private response, 1 minute to check with a partner or solo, and 1 minute to revise. It
  includes a text version of the figure and an instructor key.
- Reading - OpenStax *Biology 2e*, Section 6.5, "Enzymes." Clark, Choi, and Douglas (2018,
  local 2026 edition). The section supports activation-energy reduction without changing
  reaction free energy, environmental effects, allostery, feedback, and inhibitor distinctions.
  Section 6.2 supports the distinction between the activation barrier and the net free-energy
  change: even exergonic reactions need activation energy. The definitions explain that
  enzymes are usually proteins and include catalytic RNA. They distinguish reagents, reactants,
  products, and the transition state and define coenzymes as organic cofactors. After
  "Where Does Maltose Bind?", the `maltase-cycle.drawn.svg` slide asks students to track
  substrate binding, product release, and enzyme reuse. `sucrose-sucrase.drawn.svg` gives
  hydrolysis of sucrose as another example. The glucose oxidation question and
  "Activation Barrier vs. Net Free-Energy Change" distinguish slow oxidation from negative Delta G.
- Glucose oxidation - Cooper, *The Cell*, "Metabolic Energy," gives a standard free-energy
  change of about -686 kcal/mol glucose for complete glucose oxidation
  (https://www.ncbi.nlm.nih.gov/sites/books/NBK9903/). This supports the numerical premise on
  the question about complete glucose oxidation.
- Teaching rationale - Barkley and Major (2018), *Interactive Lecturing*, section "Asking
  Students Questions." A private first response, peer comparison, and revision motivate the
  1-minute written commitment and 1-minute pair discussion or solo revision.
- BPQ match - `problems/multiple_choice_statements/biochemistry/enzyme_inhibitors.yml`.
  The prompt adapts its competitive-inhibitor claim as evidence interpretation, without
  treating rate data as direct proof of binding location.
- Activity - "Diagnose The Inhibitor" asks students to compare low- and high-substrate product
  rates for no inhibitor (60, 90) and inhibitor X (30, 90). They record a claim and compare
  both pairs for 1 minute, then explain the high-substrate result in a 1-minute pair discussion
  or solo revision. The next slide identifies the pattern as consistent with competitive
  inhibition and distinguishes the pattern from binding-site evidence.
- Original Chapter 6 goals - the hidden "OpenStax Chapter 6 Goals" slide preserves the
  original five goal statements on distinguishing pathway and energy terms, thermodynamics,
  free energy and cellular work, ATP, activation energy, and allostery. Slide 2 has focused
  enzyme objectives.
- Figure provenance - source PDF pages 29, 31, and 44 support the recovered activation-energy and
  temperature/pH figures. The four progressive `cycle-owned-stage-{1,2,3,4}.drawn.svg` graphics
  are original course drawings retained as separate editable placements. Current course-authored
  SVGs replace earlier legacy raster placements.
- On 11B73, "Feedback Inhibition In A Pathway" gives students 25 seconds to point to E4, the first
  enzyme on the Q branch, and explain why slowing E3 also limits S. Show the feedback on a click.
  The question adapts the committed-step item in Neil R. Voss's *Biology Problems*,
  `problems/biochemistry-problems/enzymes/feedback_splitting_pathway.py`, lines 98-143
  ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The simplified branch schematic
  `branched-feedback.drawn.svg` is an independent original BIOL 301 drawing.
- On 11B74, `isoleucine-feedback.drawn.svg` is an original BIOL 301 drawing of threonine deaminase
  with a catalytic site and a separate allosteric pocket. Use the binding arrow to explain why
  isoleucine reduces activity of existing enzyme. 24B10 and 16C16 use the same SVG via `repo:`.
  The former 11B74 image, `feedback-inhibition-openstax-6-21.jpg`, was OpenStax *Biology 2e*
  Figure 6.21, by Rao, Ryan, Tag, Hawkins, and Fletcher, Department of Biology, Texas A&M
  University. [OpenStax section 6.5](https://openstax.org/books/biology-2e/pages/6-5-enzymes),
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- Transfer - the 11B case and key are in [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md)
  and [UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md).

## [lect11c-glycolysis.djot](lect11c-glycolysis.djot)

- Reading - OpenStax *Biology 2e*, Section 7.2, "Glycolysis," and supporting Sections 7.1,
  "Energy in Living Systems," 7.3, "Oxidation of Pyruvate and the Citric Acid Cycle," and
  7.7, "Regulation of Cellular Respiration." Clark, Choi, and Douglas (2018, local 2026
  edition). Section 7.2 supports the ten steps, ATP and NADH yields, and phosphofructokinase
  regulation. Section 7.3 supports the pyruvate oxidation bridge.
- Redox bridge - the X/Y prompt preserves LEO and GER while making the transferred electron
  visible before students identify X as the reducing agent and Y as the oxidizing agent.
  OpenStax Section 7.1 describes oxidation as electron removal, reduction as electron addition,
  and NADH as reduced NAD after accepting two electrons and a proton; the NAD reaction caption
  identifies substrate oxidation and NAD+ reduction. In the pictured reaction, NAD+ accepts a
  hydride equivalent (two electrons and one proton); a second proton is released as H+.
- Carrier slides - replaced the four old cartoon blocks with an editable substrate/NAD redox
  equation and hydrogen-destination prompt, a native NAD/FAD/NADP carrier table, the three
  structural-comparison images, and a FAD electron-pair question. The corrected equation avoids
  `FAD+`: FAD accepts two protons and two electrons to form FADH2. The answer notes give carrier
  proton accounting and reoxidation. The former `image_014.png` through `image_020.png` files are
  inactive. The comparison slide now uses original course molecule drawings (`mol11-*.drawn.svg`),
  which are first-party vector redraws rather than retained raster crops. Their chemical inputs
  and drawing checks are documented in the linked molecule notes below.
- Teaching rationale - Barkley and Major (2018), *Interactive Lecturing*, section "Asking
  Students Questions." Individual calculation, comparison, and revision structure the
  3-minute individual, 3-minute pair, and 2-minute revision sequence.
- BPQ decision - the match index assigns `problems/matching_sets/biochemistry/respiration.yml`
  to Lecture 12B for stage, location, and result matching. It is not a glycolysis arithmetic
  match. This prompt is instructor-written and makes no BPQ adaptation claim.
- BPQ adaptation - `GAPDH in BIOL 301` (11C24) follows the step-6 image. Its four-panel task
  places original BIOL 301 structure drawings for 3-PG, GAP, and 1,3-BPG around an editable
  lower-right prompt. It asks students to write their abbreviations in pathway order with
  arrows and circle the arrow where NADH forms. This adapts the glycolysis structure-order
  task in
  `problems/ordering/biochemistry/glycolysis.yml`. The key orders GAP -> 1,3-BPG -> 3-PG and
  identifies the first arrow as the step where NADH forms. At this step, GAPDH oxidizes GAP to
  1,3-BPG as NAD+ is reduced to NADH. The question adaptation credits Neil R. Voss and Biology
  Problems under CC BY 4.0. The structure references and drawing checks are recorded in
  `assets/lect11c-glycolysis/mol11-notes.md`. Speaker notes retain the GAPDH expansion, its
  BIOL 301 semester-long sequencing project connection, and a 20-30-second timing.
- Activity - "Check the Glycolysis ATP Balance" gives a 3-glucose case. Students show ATP used,
  ATP formed, net ATP, NADH, and pyruvate and correct the claim that 6 invested plus 12 formed
  means 18 net ATP. They write for 3 minutes, compare for 3, and revise for 2. Adjacent
  "Glycolysis ATP Balance: Feedback" gives 6 ATP used, 12 formed, 6 net, 6 NADH, and 6
  pyruvate, explaining why investment is subtracted. On slide 65, let students predict the
  first-half accounting before the on-click reveal, then check that steps 1 and 3 spend 2 ATP,
  all six carbons are in two GAP, and no payoff ATP has yet been made. The slide's ledger is
  deliberately simplified to carbon and ATP/ADP accounting; it does not balance protons.
- Figures and decisions - the local 2024 PDF supports the original sequence and question/reveal order. Recovered legacy figures remain only where named below; replaced Pearson figures are not the provenance of current art. The molecule-order key retains the DHAP-to-GAP branch. PFK, not enolase, is named as the main rate-limiting control point. The cover maps to OpenStax Chapter 7.
- Step 9 figure - source slide 80 uses `enolase_highlights.drawn.svg`, a course-original Ferrum static still, labeling 2-phosphoglycerate, phosphoenolpyruvate, enolase, water, and the reaction arrow. The source PDF page 72 supports the step-9 sequence and two-molecule-per-glucose stoichiometry. No Pearson image pixels are in the new figure and no external art license is claimed. Water leaves each 2-phosphoglycerate while phosphate remains on PEP; per glucose, 2 PEP and 2 H2O form. ATP is made at step 10 when pyruvate kinase transfers phosphate from PEP to ADP. This is energetic bookkeeping, not an organic reaction mechanism.

### Active figure provenance by source slide

- “Glycolysis ATP Balance: Feedback” pairs the class's three-glucose table with
  [an original BIOL 301 diagram](assets/lect11c-glycolysis/carbon-split-atp.drawn.svg) drawn
  from the one-glucose accounting in this deck. Each circle counts a carbon. The fork groups
  cleavage and the DHAP-to-GAP conversion. The two investment reactions together spend two ATP
  before the fork. Each GAP then yields two ATP. The drawing uses no external artwork.
- [Carbon oxidation](assets/lect11c-glycolysis/carbon-oxidation.drawn.svg) is an original BIOL 301
  drawing on source slides 41, 45, 47, and 49. It compares carbon oxidation numbers from methane
  to carbon dioxide with molecular structures at each position. [Glycolysis net yield](assets/lect11c-glycolysis/glycolysis-net-yield.drawn.svg)
  is an original BIOL 301 drawing on source slides 9, 57, 60, and 93. It tracks carbon through
  the split and accounts for ATP, NADH, and pyruvate per glucose. The drawings use no external
  artwork. Lecture 16C reuses both drawings.
- Earlier OpenStax inventory: source slides 4-5, 7-10, 22-23, 26-28, 30-34, 43, 45-46, 49-50, 52-53, 55-58, 60-61, 63-64, 66, 68-69, 71, 73-75, 77-79, and 82 were recorded as repeated, focused, or summary views of OpenStax Chapter 7 artwork. Identified figure sources include Figure 7.19 (respiration-stage overview; no individual creator credit in the current caption) and Figures 7.8-7.9 (step pathway figures; no separate art credit in indexed captions). The direct source for glycolysis figures is [OpenStax Biology 2e, section 7.2](https://openstax.org/books/biology-2e/pages/7-2-glycolysis), and for Figure 7.19 it is [section 7.6](https://openstax.org/books/biology-2e/pages/7-6-connections-of-carbohydrate-protein-and-lipid-metabolic-pathways). SHA-256 values for extracted 7.2, 7.7, 7.8, and 7.9 match `_temp/biol301_refresh/book-contact/figure_index.tsv`. The extracted source media are textbook art with CC BY-NC-SA 4.0 attribution, including NonCommercial and OpenStax access attribution. Focus wrappers add step-specific focus rings to the underlying OpenStax artwork.
- Historical raster credits for the eight replaced placements: `openstax-figure7-2-redox.png`
  was Figure 7.2, credited to Ryan, Rao, and Fletcher, Texas A&M, from
  [OpenStax Biology 2e, section 7.1](https://openstax.org/books/biology-2e/pages/7-1-energy-in-living-systems).
  `openstax-figure7-7-glycolysis-summary.png` was Figure 7.7, credited to Rao and Ryan, Texas A&M,
  from [section 7.2](https://openstax.org/books/biology-2e/pages/7-2-glycolysis). Both carry
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- New course diagrams: `redox-leo.drawn.svg`, `sodium-chlorine-transfer.drawn.svg`, `isomerase-industry.drawn.svg`, `gap-energy-profile.drawn.svg`, and `thioester-coupling.drawn.svg` are original course drawings. They explain the redox mnemonic, ionic transfer, industry process, free-energy profile, and coupling, respectively; no third-party artwork is embedded. No license is claimed for a source concept alone.
- Molecule figures on slides 36 and 95-97: first-party vector renderings, not published figure art. Quiz intermediates were rendered from exact SMILES chemistry inputs in Ferrum and saved as CDML; stereobonds were added from SMILES stereochemistry. The structures preserve near-neutral carboxylates/phosphate oxyanions, the 1,3-bisphosphoglycerate acyl phosphate, and matching alpha anomers. Nicotine, NAD+/NADH, and FAD/FADH2 use RDKit renderings; only the redox-active cofactor ring is shown for NAD and FAD, with R indicating the attached ribose/ribityl remainder. No PubChem image pixels were copied. PubChem CIDs are structure references; source-specific terms for cached records were not verified, so these redraws are not described as CC licensed. Exact direct links and each CID are in `assets/lect11c-glycolysis/mol11-notes.md` and `mol11-redox-notes.md`.
- The remaining focus views, Figures 7.8-7.9 step panels, respiration-stage view, and NAD redox
  view use OpenStax-derived raster or vector wrapper media with on-slide citations. The nine
  embedded-image SVG wrappers retain source media and transparent canvas. Steps 1-8 and 10 carry
  OpenStax attribution. Step 9 remains the course drawing.
- Step 7 and 10 comparisons are new course-authored prompts using only the relevant donor and ATP hydrolysis values from Lucien Bettendorff and Pierre Wins (2026), [Table 2](https://doi.org/10.3390/molecules31020242), *Molecules* 31, 242 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Values are standard biochemical hydrolysis free energies at pH 7 and 298 K, not actual cellular free energies. Reversing ATP hydrolysis and adding donor hydrolysis estimates standard transfer changes of -18.9 kJ/mol for step 7 and -31.4 kJ/mol for step 10; actual values depend on conditions. Each prompt precedes its step figure and answer. The familiar course practice and instructor key below provide the standalone transfer.

- Transfer - the 11C case and key are in [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md)
  and [UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md).


## Lecture 11 Course Pass, 2026-12-23

- Live route: in 11B, teach through "Feedback Inhibition In A Pathway" and the next isoleucine figure, then jump to "Key Takeaways." The intervening "Study Route: Enzyme Extensions" contains chemical-reaction review, cooperativity and caspase extensions, and additional summary figures. In 11C, teach through the quiz-preparation cue, then jump over "Study Route: Redox and Glycolysis Steps" to "Summary." That block retains redox review, all ten individual reaction-step figures and the molecule-matching activity for independent study. The live sequence retains the first-half ledger, PFK, GAPDH, the three-glucose exercise and its feedback, and the missing-branch transfer. The initial first-half prediction precedes the payoff figure. These routes are planning estimates, not observed delivery times; the study block is still visible in distributed slides.
- 11B course art: the four `cycle-owned-stage-{1,2,3,4}.drawn.svg` files are original course schematics. The prior figure was inspected for the sequence; the enzyme and substrate shapes are schematic, not molecular structures. `chemical-reaction.drawn.svg`, `isobutane.drawn.svg`, and `n-butane.drawn.svg` are course drawings based on the reaction concept and known connectivity; restored butane images were inspected for identity, not traced. `energy-lettered.drawn.svg` adapts the course `energy-paired` curve with axis titles and barrier/change arrows, without numeric values.
- The following other SVGs were created for the course or recovered from local course drafts, informed by the slide text and restored course illustrations. First-half files were normalized and the footer was removed from `maltase-cycle` so its caption stays editable. Recovered drafts have no separately recorded external license. The list does not include the historical cat schematic. The allosteric cooperativity graph uses source-style V0 and S labels without numeric ticks; the caspase-state drawing is schematic, not an atomic rendering, and identifies PDB entries 3E4C, 1ICE, and 2FQQ.

  `maltase-cycle`, `substrate-approaches`, `competitive-inhibitor`, `sucrose-sucrase`, `energy-barrier`, `energy-paired`, `product-formation`, `temperature-ph`, `pepsin-chymotrypsin-ph`, `ph-optimum`, `temperature-optimum`, `temperature-denaturation`, `albumen-denaturation-sequence`, `protein-refolding`, `allosteric-site`, `inhibitor-comparison`, `pathway-regulation`, `metabolic-network-v2`, `protein-association-allosteric`, `allosteric-states`, `allosteric-cooperativity-source-labels`, `cooperative-binding`, `allosteric-regulator-states`, `caspase-states-v2`, `feedback-control`, `branched-feedback`, `metabolic-network-organisms-v2`, `metabolic-network-human-v2` (all `.drawn.svg` in `assets/lect11b-enzymes/`). Production records: `_temp/biol301_refresh/public/full/11Bfirst/notes.md`, `11Blast/notes.md`, and `11Bcycle/notes.md`. The records support course authorship, not an individual byline; some art predates this pass.
- The two cat placements use the unmodified photograph "Siamés gata" by AnuPrieto, Wikimedia Commons, CC BY-SA 4.0, https://commons.wikimedia.org/wiki/File:Siam%C3%A9s_gata.jpg. It replaces the previously held schematic based on an unidentified source photo. The visible face, ears, forelimb and tail are described; not all paws are visible. See `_temp/recording/res11/report.md` for verified provenance.
- On 11C55, students find the FAD bound inside Complex II and trace electrons from succinate to
  coenzyme Q, the first carrier shared with the NADH route. The original BIOL 301 illustration
  `respiration-routes.drawn.svg` comes from 12B11 via `repo:` and also appears on 16C18.
  The former 11C55 image was OpenStax *Biology 2e* Figure 7.14 by A. Rao, K. Ryan, S. Fletcher,
  and A. Tag, Texas A&M. Its image and mask came from page 222 of the local official PDF and were
  combined without crop, redraw or label changes.
  [OpenStax section 7.4](https://openstax.org/books/biology-2e/pages/7-4-oxidative-phosphorylation),
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- Correction to the earlier Figure 7.19 note: the current 7.19 caption has no individual creator credit. Mikael Häggström is credited for Figure 7.18, not 7.19. The earlier caption corrections also credited Rao and Ryan for Figure 7.7, Ryan, Rao, and Fletcher for Figure 7.2, and Rao, Ryan, Tag, Hawkins, and Fletcher for the former Figure 6.21 placement, all Texas A&M. See `_temp/recording/OS69/report.md`.
