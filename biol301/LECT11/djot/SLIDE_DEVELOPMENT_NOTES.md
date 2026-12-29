# Lecture 11 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## Content currency

- **11B56.** The hidden B-complex supplement table preserves historical Daily Values and units.
  [FDA Daily Values](https://www.fda.gov/food/nutrition-facts-label/daily-value-nutrition-and-supplement-facts-labels).
- **11B58 and 60.** The binding key and revised original BIOL 301
  [inhibitor-comparison.drawn.svg](assets/lect11b-enzymes/inhibitor-comparison.drawn.svg) use
  *separate-site inhibition* for the pictured arrangement. The same generic enzyme contour
  across all three panels lets students compare occupancy of the active site and the
  separate pocket. 16C15 uses the same SVG via `repo:`. The OpenStax reading presents a
  separate-site model under the noncompetitive label.
  [OpenStax section 6.5](https://openstax.org/books/biology-2e/pages/6-5-enzymes).
- **11B61.** The original BIOL 301 [inhibition-kinetics.drawn.svg](assets/lect11b-enzymes/inhibition-kinetics.drawn.svg)
  uses ideal Michaelis-Menten curves. Explicit SVG stroke attributes restore the missing curves
  and guides. The control has a maximum rate of 100 &micro;M/min and an apparent K<sub>m</sub>
  of 1 &micro;M. Both inhibitor curves approach 60 &micro;M/min.
  The apparent K<sub>m</sub> is 1 &micro;M for pure noncompetitive inhibition and 2 &micro;M
  for the mixed example. Section 6.4 defines the pure case by equal inhibitor affinity for
  free enzyme and the enzyme-substrate complex. [IUB enzyme kinetics recommendations (1981)](https://iubmb.qmul.ac.uk/kinetics/ek4t6.html).

## [lect11b-enzymes.djot](lect11b-enzymes.djot)

- Two 90-second checks replace walkthroughs on 11B33 and 41. At 33, equal amounts of bound
  sucrose isolate the modeled effect of catalytic alignment. Students point to the active site
  and explain how an aligned catalytic group lowers the barrier. At 41, use the two illustrative
  pH curves to identify pepsin and chymotrypsin after a buffer swap, then predict each response
  for fresh samples in the reverse swap. OpenStax *Biology 2e*, section 6.5, under "Enzyme Active
  Site and Substrate Specificity" and "Induced Fit and Enzyme Function," supports the model and
  the effect of pH on the active site. The curve evidence comes from the two course-drawn
  peaks at approximately pH 2 and pH 8. The temperature work at 48-49 and 51 follows separately.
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
- Activity - "Diagnose The Inhibitor" (11B6-8) compares initial rates without X (60, 90) and
  with X (30, 78) at 1 and 10 mM substrate. Students write a claim using both rows for 1 minute,
  then compare or revise solo for 1 minute. X lowers the rate by 50% at 1 mM and about 13% at
  10 mM. This pattern fits competitive inhibition. Students propose separate evidence on slide 8
  to locate X. The rounded model rates use the same maximum rate (95.29 µmol product/min), with
  a Michaelis constant of 0.588 mM without X and an apparent value of 2.176 mM with X. The
  model predicts 78.26 µmol product/min with X at 10 mM substrate.
- Original Chapter 6 goals - the hidden "OpenStax Chapter 6 Goals" slide preserves the
  original five goal statements on distinguishing pathway and energy terms, thermodynamics,
  free energy and cellular work, ATP, activation energy, and allostery. Slide 2 has focused
  enzyme objectives.
- Figure provenance - source PDF pages 29, 31, and 44 support the recovered activation-energy and
  temperature/pH figures. The four progressive `cycle-owned-stage-{1,2,3,4}.drawn.svg` graphics
  are original course drawings retained as separate editable placements. Current course-authored
  SVGs replace earlier legacy raster placements.
- On 11B74, "Feedback Inhibition In A Pathway" gives students 25 seconds to point to E4, the first
  enzyme on the Q branch, and explain why slowing E3 also limits S. Show the feedback on a click.
  The question adapts the committed-step item in Neil R. Voss's *Biology Problems*,
  `problems/biochemistry-problems/enzymes/feedback_splitting_pathway.py`, lines 98-143
  ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). The simplified branch schematic
  `branched-feedback.drawn.svg` is an independent original BIOL 301 drawing.
- On 11B75, `isoleucine-feedback.drawn.svg` is an original BIOL 301 drawing of threonine deaminase
  with a catalytic site and a separate allosteric pocket. Use the binding arrow to explain why
  isoleucine reduces activity of existing enzyme. 24B10 and 16C16 use the same SVG via `repo:`.
  The previous placement used `feedback-inhibition-openstax-6-21.jpg` at what was then 11B74.
  It was OpenStax *Biology 2e* Figure 6.21 by Rao, Ryan, Tag, Hawkins, and Fletcher,
  Department of Biology, Texas A&M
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
  BIOL 301 semester-long sequencing project connection, and 20-30 seconds for ordering. The
  oral follow-through asks for the electron donor, acceptor, and carrier before the reveal.
- Activity - "Check the Glycolysis ATP Balance" gives a 3-glucose case. Students show ATP used,
  ATP formed, net ATP, NADH, and pyruvate and correct the claim that 6 invested plus 12 formed
  means 18 net ATP. They write for 3 minutes, compare for 3, and revise for 2. Adjacent
  "Glycolysis ATP Balance: Feedback" gives 6 ATP used, 12 formed, 6 net, 6 NADH, and 6
  pyruvate, explaining why investment is subtracted. On 11C20, let students predict the
  first-half accounting before the on-click reveal, then check that steps 1 and 3 spend 2 ATP,
  all six carbons are in two GAP, and no payoff ATP has yet been made. The slide's ledger is
  deliberately simplified to carbon and ATP/ADP accounting; it does not balance protons.
- Study route. The quiz cue on 11C29 assigns the detailed reaction figures and independent
  structure work. Slide 95 asks students to draw and label all 11 structures for study.
  They check the order with 96 and try the structure matches on 97-99 before checking the
  drawings on 100-102. The in-class sequence goes from 29 to 95 and 96, then to 105.
- Figures and decisions - the local 2024 PDF supports the original sequence and question/reveal order. Recovered legacy figures remain only where named below; replaced Pearson figures are not the provenance of current art. The molecule-order key retains the DHAP-to-GAP branch. PFK, not enolase, is named as the main rate-limiting control point. The cover maps to OpenStax Chapter 7.
- Step 9 figure. 11C86 uses `enolase_highlights.drawn.svg`, an original course Ferrum illustration
  of 2-phosphoglycerate dehydration. The 2024 lecture PDF, p. 72, documents the sequence and
  two-molecule-per-glucose stoichiometry. The drawing shows the net reaction, with phosphate
  remaining on PEP and one water released per 2-phosphoglycerate. Both molecules of PEP continue
  to step 10, where pyruvate kinase transfers phosphate to ADP.

### Active figure provenance by source slide

- "Glycolysis ATP Balance: Feedback" (11C27) pairs the class's three-glucose table with
  [an original BIOL 301 diagram](assets/lect11c-glycolysis/carbon-split-atp.drawn.svg) drawn
  from the one-glucose accounting in this deck. Each circle counts a carbon. The fork groups
  cleavage and the DHAP-to-GAP conversion. The two investment reactions together spend two ATP
  before the fork. Each GAP then yields two ATP. The drawing uses no external artwork.
- [Carbon oxidation](assets/lect11c-glycolysis/carbon-oxidation.drawn.svg) is an original BIOL 301
  drawing on source slides 41, 45, 47, and 49. It compares carbon oxidation numbers from methane
  to carbon dioxide with molecular structures at each position. Source slide 16C19 uses a wider
  layout with the same five structures and larger bond-count labels.
  [Glycolysis net yield](assets/lect11c-glycolysis/glycolysis-net-yield.drawn.svg)
  is an original BIOL 301 drawing on source slides 9, 57, 60, and 93. It tracks carbon through
  the split and accounts for ATP, NADH, and pyruvate per glucose. A copy appears on 16C20.
- Retained OpenStax artwork. Figure 7.3 is the NAD redox illustration at 11C13. Figures 7.8
  and 7.9 give phase context at 11C18 and 61 (investment) and 11C21 (payoff). Figure 7.19 is
  the respiration overview at 11C7, with hidden repeats at 11C31, 32, 58, and 59. The indexed
  captions give no separate figure artist for these assets. The live slides retain OpenStax
  credits and free-access attribution. [Section 7.1](https://openstax.org/books/biology-2e/pages/7-1-energy-in-living-systems),
  [section 7.2](https://openstax.org/books/biology-2e/pages/7-2-glycolysis),
  [section 7.6](https://openstax.org/books/biology-2e/pages/7-6-connections-of-carbohydrate-protein-and-lipid-metabolic-pathways),
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- The earlier OpenStax inventory used prior slide numbering. It recorded repeated, focused,
  or summary views on slides 4-5, 7-10, 22-23, 26-28, 30-34, 43, 45-46, 49-50, 52-53, 55-58,
  60-61, 63-64, 66, 68-69, 71, 73-75, 77-79, and 82. The archival SHA-256 matches for extracted
  Figures 7.2, 7.7, 7.8, and 7.9 are in `_temp/biol301_refresh/book-contact/figure_index.tsv`.
- Historical raster credits for the eight replaced placements: `openstax-figure7-2-redox.png`
  was Figure 7.2, credited to Ryan, Rao, and Fletcher, Texas A&M, from
  [OpenStax Biology 2e, section 7.1](https://openstax.org/books/biology-2e/pages/7-1-energy-in-living-systems).
  `openstax-figure7-7-glycolysis-summary.png` was Figure 7.7, credited to Rao and Ryan, Texas A&M,
  from [section 7.2](https://openstax.org/books/biology-2e/pages/7-2-glycolysis). Both carry
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- New course diagrams: `redox-leo.drawn.svg`, `sodium-chlorine-transfer.drawn.svg`, `isomerase-industry.drawn.svg`, `gap-energy-profile.drawn.svg`, and `thioester-coupling.drawn.svg` are original course drawings. They explain the redox mnemonic, ionic transfer, industry process, free-energy profile, and coupling, respectively; no third-party artwork is embedded. No license is claimed for a source concept alone.
- The practice at 11C24 and 97-102 uses the [verified glycolysis and redox structures](#verified-glycolysis-and-redox-structures).
  The earlier matching drawings used manually added stereobonds. The original nicotine and
  flavin panels used RDKit, and the earlier NAD panel marked the attachment point with R.
- The (2R) configurations in 2- and 3-phosphoglycerate agree with the *Oxford Dictionary
  of Biochemistry and Molecular Biology* (2000) entries "phosphoglycerate" and
  "phosphoglycerate mutase." Students infer omitted hydrogens on carbon from bonds and charges.
  [Molecule artwork notes](assets/lect11c-glycolysis/mol11-notes.md).
- The nine former `openstax-stageNN-focus.image.svg` wrappers for steps 1-8 and 10 embedded
  Figures 7.8-7.9 on transparent canvases and overlaid step-specific focus rings. Their
  placements are retired. The local source files preserve OpenStax's textbook artwork under
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- Step 7 and 10 comparisons are new course-authored prompts using only the relevant donor and ATP hydrolysis values from Lucien Bettendorff and Pierre Wins (2026), [Table 2](https://doi.org/10.3390/molecules31020242), *Molecules* 31, 242 ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). Values are standard biochemical hydrolysis free energies at pH 7 and 298 K, not actual cellular free energies. Reversing ATP hydrolysis and adding donor hydrolysis estimates standard transfer changes of -18.9 kJ/mol for step 7 and -31.4 kJ/mol for step 10; actual values depend on conditions. Each prompt precedes its step figure and answer. The familiar course practice and instructor key below provide the standalone transfer.

- Transfer - the 11C case and key are in [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md)
  and [UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md).

## Objective check 11C

- On physical slide 95, students number reactions 1-10 from a scrambled bank of 11 molecule
  types after tracing both phases on 18 and 21. They tag the two products of step 4, follow each
  set of carbons to pyruvate, and repeat the numbers for reactions shared by both paths. Codex
  drew the original, editable BIOL 301 [answer diagram](assets/lect11c-glycolysis/glycolysis-two-trioses.drawn.svg)
  on 96. It shows direct GAP and DHAP at the split, conversion of DHAP in step 5, and both
  copies taking steps 6-10. Dots show carbon counts and A/B tags carry each branch through its
  own pyruvate. The caption distinguishes reaction numbers from the molecule numbers in the
  structure keys on 100-102. OpenStax *Biology 2e*, section 7.2, Figures 7.8 and 7.9, supplies the
  reaction order and stoichiometry in the local `biol301/old/OpenStax/biology-2e/7-2-glycolysis.docx`.
  Use 90 seconds to trace, 60 to compare, and 90 for feedback and revision.
  Compress the respiration preview, redox review, and importance overview to give the trace
  four minutes within the 45-minute plan. The 8-minute three-glucose exercise and 2-minute
  debrief keep their full time.
- Physical slide 19 asks students to predict which cell has higher PFK activity. The ATP-rich
  cell has excess ATP. The high-demand cell has less ATP and more ADP. Both can supply catalytic
  ATP, and other conditions are held equal. Give 20 seconds to write, 15 to compare or check
  solo, and 10 to revise after the answer. Students explain the two roles of ATP in step 3.
  ATP donates a phosphate at the catalytic site. Excess ATP weakens fructose 6-phosphate
  binding by occupying the allosteric site. The pathway slows as ATP accumulates. The fourth
  objective on slide 2 and the takeaway on slide 105 use the same model.
- Concept source. Harvey Lodish et al., *Molecular Cell Biology*, 9th ed. (2021), Section
  12.2, "The Rate of Glycolysis Is Adjusted to Meet the Cell's Need for ATP," and Figure 12-4.
  The section explains ATP's two binding sites and describes the electron transfer that
  forms NADH in step 6. David P. Clark, Nanette J. Pazdernik, and Michelle R. McGehee,
  *Molecular Biology*, 3rd ed. (2019), chapter 14, "Allosteric Enzymes are Affected by Signal
  Molecules," describes rising AMP and ADP as low-energy cues. Both texts identify AMP as a
  positive allosteric effector. The classroom comparison uses ADP as a clue to ATP demand
  and asks students to explain the difference in PFK activity by the amount of inhibitory ATP.
- [PFK ATP roles](assets/lect11c-glycolysis/pfk-atp-roles.drawn.svg) is an original, editable
  BIOL 301 schematic with two pockets on a single enzyme outline. Matching ATP shapes mark
  the same molecule in both roles. The solid arrow marks phosphate transfer and the dashed
  arrow marks the allosteric effect on sugar binding. The diagram uses no external artwork.
- Physical slide 24 retains the BPQ prompt and reveal. Students identify GAP as the donor,
  NAD+ as the acceptor, and NADH as the carrier, then revise a label on their circled arrow.
  Allow 30 seconds for the added response, comparison or solo check, and revision. Lecture
  12B follows those electrons into respiration.
- Physical slide 27 keeps the three-glucose ledger and gives the net calculation in one line.
  The speaker notes explain that the 6 ATP are subtracted because the cell already spent them.


## Lecture 11 Course Pass, 2026-12-23

- Live route in 11B. Teach through "Feedback Inhibition In A Pathway" and the next isoleucine
  figure, then jump to "Key Takeaways." The intervening "Study Route: Enzyme Extensions" contains
  chemical-reaction review, cooperativity and caspase extensions, and additional summary figures.
- Live route in 11C. Teach the first-half ledger, PFK, GAPDH, the three-glucose exercise and its
  feedback, and the missing-branch transfer. The first-half prediction precedes the payoff figure.
  From the quiz cue on 29, jump to the ten-reaction trace and key at 95-96, then go to 105.
  Redox review, the individual reaction figures, and structure matching remain visible for study.
  The route timings are planning estimates.
- 11B course art: the four `cycle-owned-stage-{1,2,3,4}.drawn.svg` files are original course schematics. The prior figure was inspected for the sequence; the enzyme and substrate shapes are schematic, not molecular structures. `chemical-reaction.drawn.svg`, `isobutane.drawn.svg`, and `n-butane.drawn.svg` are course drawings based on the reaction concept and known connectivity; restored butane images were inspected for identity, not traced. `energy-lettered.drawn.svg` adapts the course `energy-paired` curve with axis titles and barrier/change arrows, without numeric values.
- The following December 23 inventory records SVGs created for the course or recovered from local
  course drafts. First-half files were normalized and the footer was removed from `maltase-cycle`
  so its caption stays editable. Recovered drafts have no separately recorded external license.
  Four listed placements were [retired on December 24](#december-24-2026-course-artwork).

  `maltase-cycle`, `substrate-approaches`, `competitive-inhibitor`, `sucrose-sucrase`, `energy-barrier`, `energy-paired`, `product-formation`, `temperature-ph`, `pepsin-chymotrypsin-ph`, `ph-optimum`, `temperature-optimum`, `temperature-denaturation`, `albumen-denaturation-sequence`, `protein-refolding`, `allosteric-site`, `inhibitor-comparison`, `pathway-regulation`, `metabolic-network-v2`, `protein-association-allosteric`, `allosteric-states`, `allosteric-cooperativity-source-labels`, `cooperative-binding`, `allosteric-regulator-states`, `caspase-states-v2`, `feedback-control`, `branched-feedback`, `metabolic-network-organisms-v2`, `metabolic-network-human-v2` (all `.drawn.svg` in `assets/lect11b-enzymes/`). Production records: `_temp/biol301_refresh/public/full/11Bfirst/notes.md`, `11Blast/notes.md`, and `11Bcycle/notes.md`. The records support course authorship, not an individual byline; some art predates this pass.
- The two cat placements use the unmodified photograph "Siames gata" by AnuPrieto, Wikimedia Commons, CC BY-SA 4.0, https://commons.wikimedia.org/wiki/File:Siam%C3%A9s_gata.jpg. It replaces the previously held schematic based on an unidentified source photo. The visible face, ears, forelimb and tail are described; not all paws are visible. See `_temp/recording/res11/report.md` for verified provenance.
- On 11C55, students find the FAD bound inside Complex II and trace electrons from succinate to
  coenzyme Q, the first carrier shared with the NADH route. The original BIOL 301 illustration
  `respiration-routes.drawn.svg` comes from 12B11 via `repo:` and also appears on 16C18.
  The former 11C55 image was OpenStax *Biology 2e* Figure 7.14 by A. Rao, K. Ryan, S. Fletcher,
  and A. Tag, Texas A&M. Its image and mask came from page 222 of the local official PDF and were
  combined without crop, redraw or label changes.
  [OpenStax section 7.4](https://openstax.org/books/biology-2e/pages/7-4-oxidative-phosphorylation),
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- Correction to the earlier Figure 7.19 note: the current 7.19 caption has no individual creator credit. Mikael Haggstrom is credited for Figure 7.18, not 7.19. The earlier caption corrections also credited Rao and Ryan for Figure 7.7, Ryan, Rao, and Fletcher for Figure 7.2, and Rao, Ryan, Tag, Hawkins, and Fletcher for the former Figure 6.21 placement, all Texas A&M. See `_temp/recording/OS69/report.md`.

## December 24, 2026 course artwork

### Enzyme regulation and structures

- 11B:66.1, 11B:88.1, and 11B:90.1 use original BIOL 301 course team models. At 11B66,
  `allosteric-regulators-fit.drawn.svg` lets students compare how one substrate fits two empty
  active sites when separate distal pockets are occupied. At 11B88,
  `cooperative-first-substrate.drawn.svg` shows the first binding event and the resulting contour
  change at the second, still empty site. The 11B87 curves illustrate qualitative initial-rate
  responses to substrate concentration. The cupincin dots at 11B48-49 come from measured assays.
  At 11B90, `allosteric-inhibitor-fit.drawn.svg` compares the 11B66 enzyme model with and without
  its distal inhibitor. The prompt leads from a change in the model's remote active-site contour
  to observed ligand positions in caspase-1 at 11B91. The 11B74-75 branch and isoleucine examples
  give feedback-inhibition context. [OpenStax, *Biology 2e*, section 6.5](https://openstax.org/books/biology-2e/pages/6-5-enzymes).
- 11B:91.1 uses the BIOL 301 course team's `caspase-inhibitor-sites.drawn.svg`. It aligns assembly 1
  of two inhibitor-bound human caspase-1 structures at the same scale and orientation. Deposited
  heavy atoms determine the smoothed protein outlines and the inhibitor footprints. 1ICE
  (K. P. Wilson, J. P. Griffith, E. E. Kim, and M. A. Navia) has Ac-Tyr-Val-Ala-Asp-aldehyde
  at the active sites. Engineered 2FQQ (J. M. Scheer, J. A. Wells, and M. J. Romanowski) has F1G
  in the dimer interface. The dashed guides transfer the aligned 1ICE ligand footprints into
  both views. The 2FQQ paper reports the
  interface cavity about 15 &Aring; from an active site. The notes mention 3E4C as procaspase-1
  zymogen-domain context. The two views use only 1ICE and 2FQQ coordinates under
  [wwPDB's CC0 1.0 data policy](https://www.wwpdb.org/about/usage-policies).
  [1ICE](https://www.rcsb.org/structure/1ICE), [Wilson et al.](https://doi.org/10.1038/370270a0),
  [2FQQ](https://www.rcsb.org/structure/2FQQ),
  [Scheer et al.](https://doi.org/10.1073/pnas.0602571103),
  [3E4C](https://www.rcsb.org/structure/3E4C).
- The December 23 placements of `allosteric-states.drawn.svg`, `cooperative-binding.drawn.svg`,
  `allosteric-regulator-states.drawn.svg`, and `caspase-states-v2.drawn.svg` at 11B65, 87, 89, and
  90 are retired. The former caspase panel used schematic states and referenced the PDB entries
  as context. The old assets and Spring 2024 lecture pages 71 and 73 document the teaching sequence.

### Verified glycolysis and redox structures

The 11C matching figures and 12B lettered cards use the same verified molecule records.
The 11C standalone 1,3-bisphosphoglycerate and 2-phosphoglycerate figures use heavier
bond strokes for legibility. The standalone figures identify the structures in SVG
accessibility text and give the structure record in metadata.
11C13 shows the full oxidized and reduced NAD structures, with the reactive ring highlighted.
11C52 magnifies the nicotinamide and flavin groups from the complete molecules. The structures
show the C4 hydrogens in NAD and the N1 and N5 hydrogens gained by FAD. The nicotine drawing
shows the S stereocenter. The current structure records and recipe are listed in the
[molecule artwork notes](assets/lect11c-glycolysis/mol11-notes.md).
The former 11C13 figure came from OpenStax *Biology 2e*, Figure 7.3, CC BY-NC-SA 4.0.
[OpenStax, *Biology 2e*, section 7.1](https://openstax.org/books/biology-2e/pages/7-1-energy-in-living-systems).

Run the chemistry recipes from the repository root with Ferrum 26.12.0.

```bash
source source_me.sh && python3 -m biol301.LECT11.chemistry.cycle
source source_me.sh && python3 -m biol301.LECT11.chemistry.respiration
```

[The cycle recipe](../chemistry/cycle.py) writes the butane isomers and the two carbon
oxidation layouts for 11C and 16C. It reads the verified expanded structures for methane,
methanol, formaldehyde and carbon dioxide from the [carbon catalog](../../LECT03/chemistry/carbon.yaml)
and formic acid from the [respiration catalog](../chemistry/respiration.yaml). Both layouts use
the Ferrum Rust CLI to validate and render the structures, then scale each drawing uniformly.
[The respiration recipe](../chemistry/respiration.py) writes the 11C glycolysis and cofactor
figures, the editable matching structures and the 12B lettered cards. Its focus figures
use the same step artwork as the active reaction slides and carry the OpenStax pathway credit.

### Glycolysis reactions and redox

Steps 1-8 and 10 use original BIOL 301 course team figures in `assets/lect11c-glycolysis/`.
The authors laid out molecules in Ferrum from chemical structures and added carbon numbering,
reaction cues, and stoichiometry. The open-chain Fischer views align carbon positions, while
the molecule quiz also shows cyclic forms. The payoff examples distinguish the chemistry of
one three-carbon molecule from yield per glucose. The new reaction illustrations retain a
textbook reading credit for the sequence. [OpenStax, *Biology 2e*, section 7.2](https://openstax.org/books/biology-2e/pages/7-2-glycolysis).

| Reaction figure | Source slots | What students can trace |
| --- | --- | --- |
| `glycolysis-step-01.drawn.svg` | 11C:17.1, 11C:63.1 | ATP phosphate becomes the C6 ester. |
| `glycolysis-step-02.drawn.svg` | 11C:65.1 | The carbonyl moves from C1 to C2. |
| `glycolysis-step-03.drawn.svg` | 11C:69.1 | ATP supplies the second phosphate at C1. |
| `glycolysis-step-04.drawn.svg` | 11C:71.1, 11C:72.1 | C1-C3 form DHAP and C4-C6 form GAP after cleavage. |
| `glycolysis-step-05.drawn.svg` | 11C:74.1 | DHAP becomes a second GAP. Both GAP enter the payoff phase. |
| `glycolysis-step-06.drawn.svg` | 11C:22.1, 11C:23.1, 11C:77.1 (hidden) | GAP oxidation reduces NAD+ while inorganic phosphate supplies the C1 acyl phosphate. |
| `glycolysis-step-07.drawn.svg` | 11C:82.1 | The C1 acyl phosphate supplies ATP. The C3 phosphate remains. |
| `glycolysis-step-08.drawn.svg` | 11C:84.1 | The phosphate position changes from C3 to C2 in the net reaction. |
| `enolase_highlights.drawn.svg` (retained) | 11C:86.1 | Water leaves. Phosphate stays on PEP. |
| `glycolysis-step-10.drawn.svg` | 11C:90.1 | PEP supplies phosphate for ATP. Pyruvate has a C2 ketone. |

- The new figures occupy 13 former focus-wrapper slots, including the hidden step 6 repeat.
  The 2024 lecture PDF, pp. 47, 60, and 72, and the former OpenStax wrappers document the earlier
  teaching sequence. The current phase overviews, BPQ molecule prompt at 11C24, accounting
  feedback at 11C27, and the step 7 and 10 standard free-energy comparisons retain their own
  provenance above.
- The annotated `nad-nicotinamide-pair.drawn.svg` is an original BIOL 301 course figure.
  Both nicotinamide rings have the carboxamide at C3. NAD+ gains a hydride at C4 and the ring
  nitrogen becomes neutral in NADH. The C4 callout points to the teal highlight.
  OpenStax Figure 7.3 at 11C13 and the PubChem structure references in the molecule notes
  corroborate the chemistry. The former `nad-ring-redox-pair-vector.drawn.svg` misplaced the
  NAD+ carboxamide at C4. The retired asset now uses the same verified Ferrum comparison.
  [OpenStax, *Biology 2e*, section 7.1](https://openstax.org/books/biology-2e/pages/7-1-energy-in-living-systems),
  [mol11-notes.md](assets/lect11c-glycolysis/mol11-notes.md).
