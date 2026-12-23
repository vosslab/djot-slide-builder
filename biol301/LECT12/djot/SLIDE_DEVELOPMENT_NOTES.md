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
- Compact route - At source slide 24, the original course cycle overview shows malate oxidation,
  NAD^+^ reduction, and oxaloacetate regeneration together. The prompt asks students to trace
  the last step and count NADH per turn; the speaker note keys one NADH at this step and three
  for the full turn. The later cycle figure placement remains separate.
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
  was used to check the inherited sequence and historical image positions. The current
  pyruvate-processing and citric-acid-cycle placements are rebuilt with the named `tca_refresh`
  assets listed below; the archive crops are not the active figures. The cycle refresh evidence
  and reaction-by-reaction corrections are recorded in `_temp/biol301_refresh/public/full/12Btca/notes.md`.
  The deck retains its source slots, hidden glycolysis activity, prompts, and reveal. OpenStax
  Figure 7.14 remains at source slide 37. The free-energy profile was replaced by
  `assets/lect12b-respiration/drawn/free-energy-staircase.drawn.svg`.
  `assets/lect12b-respiration/openstax-7-4-oxidative-phosphorylation.png`. Its source is
  `biol301/old/OpenStax/biology-2e/7-4-oxidative-phosphorylation.docx`, member
  `word/media/rId46.so` (SHA-256
  `525f58c1542452491affc59a648a33c59449b3745eebc4deac9ece2bff8eb7e5`). The local
  `biol301/old/OpenStax/Biology-2e_-_WEB.pdf`, page 222 (printed page 202), identifies it as
  Figure 7.14 and credits Rao, Ryan, Fletcher, and Tag of Texas A&M University; page 4 gives
  the CC BY-NC-SA 4.0 attribution terms.
- Current Djot source references include the 11 active glycolysis cards under
  `assets/lect12b-respiration/original/`, pyruvate and cycle refresh diagrams under
  `assets/lect12b-respiration/tca_refresh/`, OpenStax Figure 7.14, electron transport and
  chemiosmosis diagrams under `drawn/`, and the ATP synthase structure under `original/`.
  The `12Btca` refresh inventory maps slide placements and files; the formerly recovered
  Pearson cycle and pyruvate figures are not the current active references.
- ATP synthase structure - The molecular view uses Goodsell `oxillustrate-rs` with bovine
  mitochondrial ATP synthase PDB 6ZPO, biological assembly 1. Source: [RCSB PDB 6ZPO](https://www.rcsb.org/structure/6ZPO).
  Rendered from the PDB-ID route with scene `assets/lect12b-respiration/original/atp-synthase-6zpo-goodsell.json`;
  output is `assets/lect12b-respiration/original/atp-synthase-6zpo-goodsell.webp`. The adjacent
  original schematic labels F0 in the membrane and the F1 catalytic head on the matrix side.
### Active artwork credits

- Current Djot source slide 37 uses `assets/lect12b-respiration/openstax-7-4-oxidative-phosphorylation.png`,
  unchanged OpenStax *Biology 2e* Figure 7.14, credited to Rao, Ryan, Fletcher, and Tag
  (Texas A&M University), CC BY-NC-SA 4.0 including NonCommercial. Source:
  [OpenStax section 7.4](https://openstax.org/books/biology-2e/pages/7-4-oxidative-phosphorylation).
- Current Djot source slides 9-15, 17-22, 24-26, and 28-30 use course diagrams including
  `assets/lect12b-respiration/tca_refresh/pyruvate-oxidation.drawn.svg`,
  `cycle-overview.drawn.svg`, `carbon-fate.drawn.svg`, `step-1.drawn.svg` through
  `step-6.drawn.svg`, and `step-8.drawn.svg`. `_temp/biol301_refresh/public/full/12Btca/notes.md`
  maps these current placements and records the new SVGs; the old Pearson crops are not active
  references. No art source, byline, or license is asserted for these replacement diagrams.
- Other current course diagrams appear at source slides 38-39, 43, 47-49, and 52-53; the 11
  glycolysis cards at slides 2-4 use course SMILES and Ferrum-generated coordinates. OpenStax
  section 7.4 is a scientific reference, not an art source. The source slide 49 molecular model
  uses Goodsell `oxillustrate-rs` with bovine mitochondrial ATP synthase PDB 6ZPO, biological
  assembly 1: [RCSB PDB 6ZPO](https://www.rcsb.org/structure/6ZPO).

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
- Figures and decisions - The Spring 2024 PDF was consulted for inherited teaching order and
  examples. Its recovered Pearson figures are not named in the active artwork inventory below;
  the current Djot instead references the listed course diagrams, two unchanged Wikimedia
  photographs, and OpenStax Figure 7.16. The earlier PDF page/crop descriptions do not describe
  current artwork. Running examples remain qualified as observations rather than proof of a
  group-wide genetic advantage.
### Active artwork credits

- Course-original fermentation and metabolism diagrams appear at current Djot slides 5-6, 27, 30-31, 34, 37, and 43-46. The current Djot references `metabolism-overview.svg`, `yeast-fermentation.svg`, `pyruvate-pathway-branches.svg`, `alcohol-reaction-scheme.svg`, `alcohol-fermentation-balance.svg`, `lactate-reaction-scheme.svg`, `hypothetical-bus-fermentation.svg`, `central-metabolism-map.svg`, `nutrient-entry-points.svg`, `pathway-network-overview.svg`, and `respiration-pathway-zoom.svg`; these are course artwork, with no personal byline asserted. Their diagrams replace the former course schematics and do not copy KEGG pathway artwork.
- Current Djot slide 16: Eliud Kipchoge photograph by Desitlicheresguruweil, used unchanged, [Wikimedia file](https://commons.wikimedia.org/wiki/File:Eliud_Kipchoge_in_Berlin_(cropped).jpg), CC BY-SA 4.0.
- Current Djot slide 21: Mamdouh Elssbiay ("Big Ramy") photograph by Hany Pink, used unchanged, [Wikimedia file](https://commons.wikimedia.org/wiki/File:Big_Ramy2.png), CC BY 3.0; the source video is linked in the slide.
- Current Djot slide 35: OpenStax *Biology 2e* Figure 7.16, Rao, Ryan, Tag, and Fletcher (Texas A&M University), CC BY-NC-SA 4.0 including NonCommercial. It is the unchanged chapter image; direct source: [OpenStax section 7.5](https://openstax.org/books/biology-2e/pages/7-5-metabolism-without-oxygen).

- Transfer - "12C - What fails when fermentation is blocked?" and its worked answer are in
  [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md) and
  [UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md). Its individual, comparison, and revision
  stages total 5 minutes.

