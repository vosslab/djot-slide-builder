# Lecture 12 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## [lect12b-respiration.djot](lect12b-respiration.djot)

- Reading - OpenStax *Biology 2e*, Section 7.3, "Oxidation of Pyruvate and the Citric Acid
  Cycle," and Section 7.4, "Oxidative Phosphorylation." Clark, Choi, and Douglas (2018, local
  2026 edition). These sections support the pyruvate-to-acetyl-CoA sequence, cycle products,
  electron flow to oxygen, proton pumping, ATP synthase, and the distinction between
  substrate-level and oxidative phosphorylation.
- Teaching rationale - Barkley and Major (2018), *Interactive Lecturing*, section "Asking
  Students Questions." Students commit, explain to a peer, and revise. That sequence grounds
  the 45-second commitment, 60-second comparison, and 30-second revision.
- Compact route - At source slide 24, reused the existing citric acid cycle overview to show
  malate oxidation, NAD^+^ reduction, and oxaloacetate regeneration together. The prompt asks
  students to trace the last step and count NADH per turn; the speaker note keys one NADH at
  this step and three for the full turn. The existing later figure placement remains. No new
  asset or attribution was added; the figure's provenance remains unverified.
- Cycle-step bridge - Source slide 23 names step 7's hydration: water adds to fumarate to form
  malate, before step 8 oxidizes malate to oxaloacetate. The archived slide PDF jumps from step 6
  to step 8 (pp. 17-19); OpenStax Section 7.3 confirms the hydration step.
- BPQ match - `problems/matching_sets/biochemistry/respiration.yml`. The existing stage-to-
  location/product match is retained for the closing stage-identification question. Its
  chemiosmosis entry mislabels ATP formation as substrate-level phosphorylation. The deck
  clarifies that gradient-driven ATP synthesis is oxidative phosphorylation.
- Activity - "A Proton Leak Separates Electron Flow From ATP Synthesis" asks for predictions
  about the H+ gradient, electron flow/O2 use, and ATP, plus one evidence sentence. Students
  write for 45 seconds, compare causal reasoning for 60, and revise for 30. Adjacent feedback
  separates the leak's gradient loss, possible continued or increased electron flow, and lower
  ATP output. It does not promise a fixed oxygen-use change.
- Energy-yield evidence - the current slide estimates 10 pumped protons per NADH, 6 per FADH2,
  about 4 proton equivalents per ATP, and thus about 2.5 ATP/NADH and 1.5 ATP/FADH2. The note
  states these are approximate and coupling-dependent, not universal ratios. Section 7.3's
  cycle yield is 2 CO2, 1 ATP/GTP, 3 NADH, and 1 FADH2 per acetyl-CoA. Redox potentials are
  representative standard values from BioNumbers Table 2.2 at pH 7 and 30 C. The net NADH-to-
  oxygen difference is +1.138 V, not a claim that each intermediate makes a monotonic ladder.
- Figures and decisions - `biol301/old/Current-Unit_2-Spring_2024/lect12b-respiration.pdf`
  pages 4, 10, 12-19, 23-24, 31, and 45 support recovered
  pyruvate oxidation, cycle, electron-transport, and whole-respiration figures. The page-4
  pyruvate figure repeats at its original later placement. Legacy Campbell/Pearson identifiers
  9-10, 9-11, 9-12-1 through 9-12-8, 9-16, 9-17, and 9-UN6 were removed from visible text.
  Visible Pearson credits remain. The original 51-slide sequence and three hidden glycolysis
  practice slides remain, including their hidden state. The original final multiple-choice
  question and reveal remain. At source slide 37 (live slide 11), replaced the electron-transport
  overview with unchanged OpenStax Figure 7.14 (1800 x 1325), a clearer labeled diagram of the
  electron transport chain and intermembrane space. The legacy Pearson free-energy profile
  remains unchanged on source slide 53.
  `assets/lect12b-respiration/openstax-7-4-oxidative-phosphorylation.png`. Its source is
  `biol301/old/OpenStax/biology-2e/7-4-oxidative-phosphorylation.docx`, member
  `word/media/rId46.so` (SHA-256
  `525f58c1542452491affc59a648a33c59449b3745eebc4deac9ece2bff8eb7e5`). The local
  `biol301/old/OpenStax/Biology-2e_-_WEB.pdf`, page 222 (printed page 202), identifies it as
  Figure 7.14 and credits Rao, Ryan, Fletcher, and Tag of Texas A&M University; page 4 gives
  the CC BY-NC-SA 4.0 attribution terms.
- Transfer - "12B - When electron flow and ATP separate" and its worked answer are in
  [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md) and
  [UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md). Its individual, comparison, and revision
  stages total 6 minutes.

## [lect12c-fermentation.djot](lect12c-fermentation.djot)

- Reading - OpenStax *Biology 2e*, Section 7.5, "Metabolism without Oxygen." Clark, Choi, and
  Douglas (2018, local 2026 edition). The section distinguishes fermentation from anaerobic
  respiration, explains NAD+ regeneration, and locates glycolytic ATP production.
- Teaching rationale - Barkley and Major (2018), *Interactive Lecturing*, Active Learning
  Technique 19, "Think-Pair-Share," sections "Description and Purpose" and "Procedures."
  The prompt uses an individual model, peer comparison, and revision. Timings are a local
  design choice.
- BPQ decision - `problems/multiple_choice_statements/biotechnology/fermentation.yml` concerns
  fermentation-product classification, not the NAD+/ATP mechanism, so no BPQ question was
  adapted.
- Activity - "Where Does ATP Come From?" asks students to sketch glucose -> pyruvate -> lactate
  and label where ATP is made and how NAD^+^ and NADH cycle. Students commit individually for
  1 minute, compare ATP source and electron-transfer explanations with a partner for 1 minute,
  then revise for 1 minute (or self-check when working alone). Adjacent "Check The Balance"
  gives 2 net ATP per glucose from glycolysis, its reduction of 2 NAD^+^ to 2 NADH, and
  regeneration of 2 NAD^+^ as pyruvate is reduced to lactate; fermentation reactions add no
  ATP. The speaker note distinguishes NADH donating electrons to pyruvate or acetaldehyde in
  lactate or alcohol fermentation, respectively.
- Food and muscle examples - Food fermentation is a broad food-science term that can include
  aerobic stages such as vinegar production, and some foods are acidified directly rather than
  fermented ([ISAPP consensus](https://www.nature.com/articles/s41575-020-00390-5)). During
  intense exercise, lactate production can support high glycolytic rates without implying that
  the whole muscle lacks oxygen ([review](https://pmc.ncbi.nlm.nih.gov/articles/PMC3005844/));
  lactate retains usable chemical energy ([review](https://pmc.ncbi.nlm.nih.gov/articles/PMC7983055/)).
- Slide 9 replaces an inherited scheme that grouped vinegar's oxygen-dependent acetic-acid step
  with anaerobic fermentation and omitted the historical industrial context for solvent products.
  Its editable comparison uses independent examples drawn from [OpenStax, _Microbiology_ 8.4](https://openstax.org/books/microbiology/pages/8-4-fermentation) and distinguishes vinegar's oxygen requirement using [Harvard's vinegar overview](https://nutritionsource.hsph.harvard.edu/food-features/vinegar/).
- Figures and decisions - `biol301/old/Current-Unit_2-Spring_2024/lect12c-fermentation.pdf`
  supports the 43 original slides, which remain in order, and 17 retained image assets
  remain. PDF page 14 shows glucose-to-lactate and glucose-to-CO2 free-energy values.
  Both the imported PNG and the recovered, masked
  `assets/lect12c-fermentation/inefficient-metabolism.svg` rendered as a black bar in the
  actual exported PDF. Replaced that image slot with a native editable table of the rounded
  teaching values, their carbon endpoints, a comparison question, and speaker notes; the
  original image assets remain. Recovered Pearson figures
  from pages 4, 26, 30, and 36 as `assets/lect12c-fermentation/figure-9-19.svg`,
  `assets/lect12c-fermentation/alcohol-fermentation.svg`,
  `assets/lect12c-fermentation/lactic-fermentation.svg`, and
  `assets/lect12c-fermentation/metabolic-pathways.svg`. Their visible Pearson credit is
  `Copyright 2008 Pearson Education, Inc., publishing as Pearson Benjamin Cummings.` Figure
  IDs were removed. Corrected page 26 to the alcohol-fermentation sequence and page 30 to the
  lactic-acid sequence. No OpenStax figure or BPQ question was added. Running examples are
  qualified as observations rather than proof of a group-wide genetic advantage.
- Transfer - "12C - What fails when fermentation is blocked?" and its worked answer are in
  [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md) and
  [UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md). Its individual, comparison, and revision
  stages total 5 minutes.

