# Lecture 12 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## Respiration reaction artwork

The [Lecture 12 Ferrum recipe](../chemistry/respiration.py) records the anionic
structures and their sources in `CATALOG`. The recipe checks the CDML-to-SMILES
round trip for stereochemistry, connectivity and charge. It draws the complete acyl-CoA
graph and abbreviates the coenzyme at sulfur using Ferrum's reaction entity renderer.
The carbon counts refer to the acyl groups.

The reaction labels follow the charge-balanced species in Rhea. Pyruvate oxidation and
cycle steps 3 and 4 produce NADH. Step 8 produces NADH and H&#x207A;. The step 6 card follows
the reduction of enzyme-bound FAD before its electrons pass to ubiquinone.
[Pyruvate oxidation](https://www.rhea-db.org/rhea/28042),
[citrate synthase](https://www.rhea-db.org/rhea/16848),
[isocitrate dehydrogenase](https://www.rhea-db.org/rhea/23632),
[2-oxoglutarate dehydrogenase](https://www.rhea-db.org/rhea/27786),
[malate dehydrogenase](https://www.rhea-db.org/rhea/21432).

Regenerate the molecular panels with Ferrum 26.12.0 from the repository root.

```bash
source source_me.sh && python3 -m biol301.LECT12.chemistry.respiration
```

The command writes editable CDML, standalone SVGs, and the CoA reaction JSON under
`_temp/lect12-respiration-chemistry/`.
Use the `structure` function with `hydroxyl`, `carbonyl`, `single`, or `double` on the
supported molecule to get the highlighted panels. For CoA compounds the recipe runs
`ferrum reaction validate` and `ferrum reaction render --at-ms 0`. The compositor fits
the rendered structures uniformly.

Steps 7 and 8 orient L-malate along atoms 8 and 4 of the catalog SMILES. Ferrum's
20-unit atom labels and 1.9-unit bonds keep the two central hydrogen labels clear of
the C-C bond. Steps 6 and 7 use a static Ferrum reaction frame for fumarate. The two
carboxylates lie on opposite sides of the highlighted alkene. The editable CDML keeps
its E descriptor and both directional carrier records.

To reproduce the fitted panels, pass the complete `structure('malate', 'hydroxyl')` or
`structure('fumarate', 'double')` SVG to `biol301.chemistry.ferrum.panel`. The step 8
substrate uses `(708, 126, 420, 123)` and the step 6 product uses `(708, 366, 420, 132)`
for the panel's x, y, width, and height in the existing cycle-wheel SVG.

Regenerate the five standalone study cards with a separate call from the repository root.

```bash
source source_me.sh && python3 -c \
  'from biol301.LECT12.chemistry import respiration; respiration.reaction_details()'
```

`REACTION_DETAILS` selects the molecule panels, highlights, and text for steps 2, 4, 5, 7, and 8.
The call writes the 600 x 365 `step-{2,4,5,7,8}.drawn.svg` study cards under
`assets/lect12b-respiration/tca_refresh/` and places their molecular panels and editable inputs in
`_temp/lect12-respiration-chemistry/`. Each study SVG records its input isomeric SMILES
and sources. The [12B deck](lect12b-respiration.djot) uses the fitted cycle-wheel cards
`step-{2,4,5,8}-fit.drawn.svg` and covers step 7 in the "Closing the Cycle" section text.

## Content currency

- **12B14 (live) and 12B39 (study).** Both use the original BIOL 301
  [atp-accounting.drawn.svg](assets/lect12b-respiration/drawn/atp-accounting.drawn.svg).
  Grouping the 10 protons pumped per NADH electron pair and 6 per succinate electron pair
  illustrates average yields of about 2.5 and 1.5 ATP, respectively. The model rounds the
  cost to 4 H+ equivalents per exported ATP. In vertebrate mitochondria, 8/3 H+ pass
  through ATP synthase per ATP and phosphate import plus ADP/ATP exchange cost about one
  additional H+ equivalent. [Watt et al. (2010)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2947889/).

## Protein structure studies

- **12B:38.1, ATP synthase.** One full-width [BIOL 301 cutaway](assets/lect12b-respiration/atp-synthase.drawn.svg)
  replaces `drawn/atp-synthase-parts.drawn.svg` and `original/atp-synthase-6zpo-goodsell.webp` at
  this site. The former schematic and molecular rendering stay in the asset archive. The cutaway
  uses the same bovine mitochondrial complex and combines membrane orientation, proton flow and
  mechanical coupling. In the study route, students predict the effect of losing coupling
  between the c-ring and shaft, then compare their prediction with the cutaway or with a partner.
  One advance reveals why shaft rotation is needed to drive shape changes in the catalytic head.
  Students revise using both half-channels, the rotor, the peripheral stalk and the matrix-facing
  catalytic head. The next slide gives approximate proton costs and ATP yields.
- The Goodsell `oxillustrate-rs` projection uses bovine ATP synthase assembly 1 in rotational
  state 1 with IF1 bound. The cutaway hides IF1. Modeled glutamates anchor the c-ring ends of the
  separate inlet and outlet half-channel paths, and a deposited ADP position anchors the gold
  catalytic-site marker. The membrane placement follows OPM orientation. The bilayer, proton
  paths, rotation arrow and marker shape are schematic.
  [PDB 6ZPO](https://www.rcsb.org/structure/6ZPO),
  [Spikes, Montgomery and Walker (2020), Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7519299/#fig02),
  [OPM-oriented coordinates](https://opm-assets.storage.googleapis.com/pdb/6zpo.pdb).

## December 24, 2026 course artwork

- **12B:31.1** uses the original BIOL 301 course model `glycolysis-carbon-tally.drawn.svg`.
  Six glucose carbon marks and three per pyruvate support the yield prediction. Students
  write the pyruvate, net ATP and NADH counts, then reveal the three yields together.
  The speaker notes distinguish net ATP from the four ATP produced in the payoff.
- **12B:32.1** uses the original BIOL 301 course model `citric-cycle-carbon-tally.drawn.svg`.
  Two acetyl diamonds and four oxaloacetate circles combine in citrate. Two oxaloacetate-derived
  circles leave as CO2 on the first turn, and both diamonds remain in the regenerated
  acceptor. Students predict the carrier and ATP or GTP yields and their step numbers
  before the reveal. The marks model carbon balance and origin. The current reaction cards
  and OpenStax section 7.3 support the yield accounting. The first-turn carbon comparison
  follows *Plant Systems Biology* (Baginsky and Fernie, eds., 2007), "Carbon inputs into the
  TCA cycle," fig. 4.
  [OpenStax, *Biology 2e*, section 7.3](https://openstax.org/books/biology-2e/pages/7-3-oxidation-of-pyruvate-and-the-citric-acid-cycle).

The two figures use the `tca_refresh/` asset folder. They replace the former course retrieval
drawings `glycolysis-retrieval.drawn.svg` at 12B:31.1 and `turn-retrieval.drawn.svg` at 12B:32.1.
Spring 2024 12B pp. 22 and 24-26 documents the earlier per-glucose ledgers. The current pair
starts with a yield per glucose and then asks for a yield per single cycle turn.

## [lect12b-respiration.djot](lect12b-respiration.djot)

### Live carbon and yield checks

- Physical slide 6 keeps the two-pyruvate tally. On 12B7, students follow one pyruvate into
  citrate, mark the CO2 releases, and predict which reaction fails without regenerated
  oxaloacetate. They draw before the oral key and revise the return arrow. This replaces the
  enzyme-complex aside and the spoken cycle walk-through. The first turn releases carbons from
  the starting oxaloacetate. The incoming acetyl carbons stay in the regenerated acceptor.
- Physical slide 8 supplies yields per glucose, per pyruvate, and per turn. Students work out
  which rows double and calculate four totals before advancing. The calculation replaces reading
  a completed ledger. The feedback identifies direct ATP or GTP yield before the carrier electrons
  enter the chain. The chain route and proton-leak BPQ still follow the ledger.
- Clark, Choi, and Douglas, *Biology 2e*, sections 7.2 and 7.3, support the glycolysis payoff,
  pyruvate oxidation, and cycle stoichiometry. See Figures 7.9-7.11. Berg, Tymoczko, and Stryer,
  *Biochemistry*, 5th ed. (2002), section 17.1.9, presents the label evidence about carbon origin.
  Individual work before comparison follows Barkley and Major, *Interactive Lecturing* (2018),
  Activity 19, "Think-Pair-Share," Description and Purpose and Procedures.

### December 2026 fresh course pass

- The course drawings `electron-transport.drawn.svg` and `redox-route.drawn.svg`
  show Complexes I and II feeding coenzyme Q independently. The membrane map
  shows proton pumping at Complexes I, III and IV. The free-energy diagram
  shows the overall descent from each donor to oxygen. Its point heights are
  schematic. The adjacent table gives representative reduction potentials.
- "Which Sample Uses More Oxygen Than the Control?" and the timed BPQ-adapted prompt use authored
  relative model values for matched preparations. Oxygen use is a proxy for
  electron flow to oxygen in this model. The 45/60/30-second commitment,
  comparison and revision are unchanged. The new feedback names both model
  faults. Additional measurements are needed to establish heat output.
- "Feedback: The Gradient Couples Both Processes" uses
  `assets/lect12b-respiration/drawn/proton-return-routes.drawn.svg`, SHA-256
  `7256a5a4ff00191ad6e26f984d9bd98536e121607209855d7dfa01473e9c98d4`.
  The course's own recording artwork was reproducibly generated by
  `_temp/biol301_refresh/public/jobs/12/build_day12.py`, function `leak_model()`
  (lines 208-229). Its generated draft has SHA-256
  `58818b00f41fe81dd38196edbec41205b25158cdfece50b6980c214b74abe175`.
  The feedback variant extends the ATP synthase arrow into the matrix, raises
  the upper compartment label away from the arrow, and removes the draft's
  outcome badges and redundant footer. The native slide supplies conditional
  outcomes. The historical 1000-by-560 SVG `proton-leak.drawn.svg` is inactive and
  its different bytes were not established by this recipe. The Biology Problems
  credit on the prompt credits the text exercise. It supplies no figure license.
- "Brown Fat Uses The Bypass" cites the cold-sensitivity result in UCP1-deficient
  mice from [Enerback et al. (1997)](https://pubmed.ncbi.nlm.nih.gov/9139827/)
  and the separate adult-human brown-fat oxygen-use readout from [Porter et al.
  (2016)](https://pubmed.ncbi.nlm.nih.gov/27508873/). Porter's follow-up
  ["Do humans have functional UCP1 in BAT mitochondria?" section (2017)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5477712/)
  supplies context for the assay.

### Electron routes at 12B11

- "Where Do The Electrons Go?" gives students 25 seconds to trace equal electron
  pairs from NADH and succinate to coenzyme Q. They identify which route drives
  less proton pumping and point to the pump it skips. The click reveals that
  succinate enters at II and skips pump I. Both routes use III and IV. The proton
  leak case comes next.
- The prompt takes its learning goal from Lodish et al. (2021), *Molecular Cell
  Biology*, 9th ed., chapter 12, "Cellular Energetics," Review the Concepts,
  question 10. The course question asks for qualitative evidence from the new
  diagram. Sections 12.6 and 12.7 support the route and coupling. The question
  uses original wording and omits the textbook exercise's ATP yield estimates.
- The diagram separates solid electron-transfer arrows from dashed proton
  arrows. FAD stays inside Complex II. Both inputs feed membrane-soluble Q.
  Cytochrome c sits on the intermembrane-space side, and ATP forms at the
  matrix-facing head of ATP synthase. The schematic shows directions and
  compartments. Arrow counts carry no stoichiometric information.

### Pre-redesign reference and provenance

Older slide numbers below refer to the pre-redesign source. Named-asset evidence
continues to apply where the figures are used in the new sequence.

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
  assets listed below. The [active artwork credits](#active-artwork-credits) record the cycle
  drawings' scientific reference and the fitted cards' current placements.
  The deck retains its source slots, hidden glycolysis activity, prompts, and reveal.
  OpenStax Figure 7.14 appeared at historical source slide 37 and then at 12B11
  before the course's electron-route drawing replaced it. The file remains at
  `assets/lect12b-respiration/openstax-7-4-oxidative-phosphorylation.png`. Its source is
  `biol301/old/OpenStax/biology-2e/7-4-oxidative-phosphorylation.docx`, member
  `word/media/rId46.so` (SHA-256
  `525f58c1542452491affc59a648a33c59449b3745eebc4deac9ece2bff8eb7e5`). The local
  `biol301/old/OpenStax/Biology-2e_-_WEB.pdf`, page 222 (printed page 202), identifies it as
  Figure 7.14 and credits Rao, Ryan, Fletcher, and Tag of Texas A&M University; page 4 gives
  the CC BY-NC-SA 4.0 attribution terms. Access for free at
  https://openstax.org/books/biology-2e/pages/1-introduction.
  The free-energy profile was replaced by
  `assets/lect12b-respiration/drawn/free-energy-staircase.drawn.svg`.
- Current Djot source references include the 11 active glycolysis cards under
  `assets/lect12b-respiration/original/`, pyruvate and cycle refresh diagrams under
  `assets/lect12b-respiration/tca_refresh/`, electron transport and
  chemiosmosis diagrams under `drawn/`, and the ATP synthase cutaway described in
  [Protein structure studies](#protein-structure-studies).
  The `12Btca` refresh inventory maps slide placements and files; the formerly recovered
  Pearson cycle and pyruvate figures are not the current active references.
- Earlier ATP synthase molecular view at pre-redesign source slide 49 - Goodsell
  `oxillustrate-rs` rendered bovine mitochondrial ATP synthase assembly 1. The scene and WebP
  are archived as `atp-synthase-6zpo-goodsell.json` and `atp-synthase-6zpo-goodsell.webp` under
  `assets/lect12b-respiration/original/`. Its companion schematic labeled F0 in the membrane
  and the F1 catalytic head on the matrix side. [RCSB PDB 6ZPO](https://www.rcsb.org/structure/6ZPO).

### Active artwork credits

- The 11 hidden glycolysis matching cards reuse the corresponding Ferrum structures from 11C.
  Letters A-L identify the cards on slide 21. The exact charged forms and stereochemistry
  are documented in the [11C molecule artwork notes](../../LECT11/djot/assets/lect11c-glycolysis/mol11-notes.md).

- Current Djot source slide 11 uses the original BIOL 301 illustration
  [respiration-routes.drawn.svg](assets/lect12b-respiration/drawn/respiration-routes.drawn.svg).
  SHA-256 `b19c09b245dad982f2b2f124093b2d3f1d3e196739b9675fe766b3fb6d64b943`.
  The diagram develops the course's electron transport and gradient schematics.
  All marks are original vectors and editable SVG text. The figure was inspected
  at 759 and 1160 pixels wide with librsvg. The course credit covers this drawing.
- Current physical slides 6-7, 22-28, and 30 use course diagrams including
  `assets/lect12b-respiration/tca_refresh/pyruvate-oxidation.drawn.svg`,
  `cycle-overview.drawn.svg`, `carbon-fate.drawn.svg`, `step-{1,3,6}.drawn.svg`,
  and `step-{2,4,5,8}-fit.drawn.svg`. The December 23, 2026 cycle refresh composed the
  diagrams for BIOL 301 from the reaction descriptions in [OpenStax *Biology 2e*, section 7.3](https://openstax.org/books/biology-2e/pages/7-3-oxidation-of-pyruvate-and-the-citric-acid-cycle).
  The reaction cards show before-and-after carbon skeletons as condensed structural formulas.
  The course drew the artwork independently of the OpenStax figures and the archived Pearson
  crops. No external artwork byline or license is asserted for the replacement diagrams.
  See [TCA annotation fit](#tca-annotation-fit-december-23-2026) for the revised step cards.
- Other current course diagrams appear at physical slides 10, 13, 31-33, 37-38, and 40-41. The 11
  glycolysis cards on hidden slide 21 use course SMILES and Ferrum-generated coordinates. OpenStax
  section 7.4 is a scientific reference. See [Protein structure studies](#protein-structure-studies)
  for the active ATP synthase artwork credit.

- Transfer - "12B - When electron flow and ATP separate" and its worked answer are in
  [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md) and
  [UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md). Its individual, comparison, and revision
  stages total 6 minutes.

## [lect12c-fermentation.djot](lect12c-fermentation.djot)

### Live carrier and carbon checks

- Physical slides 8-9 keep the three one-minute phases for the lactate and ATP question.
  Students use slide 9's initial table for revision. They then choose an addition for GAP
  oxidation after pyruvate reduction stops and predict what happens to glycolytic ATP without
  it. This replaces reading the carrier-shortage explanation. The reveal links NAD+ depletion
  to the glycolytic payoff.
- Physical slide 10 replaces the alcohol pathway narration with a one-turnover NADH donation
  block. Students trace both normal carbon paths from pyruvate, then predict what still forms.
  Give 30 seconds to draw and predict, 10 to compare, 20 for the oral key and 10 to revise.
  They mark pyruvate and acetaldehyde as the blocked acceptors. Both reductions and NAD+
  recycling stop, while pyruvate can still release CO2 and form acetaldehyde in the alcohol
  branch. The pathway drawing supplies the normal sequence for this prediction.
- Clark, Choi, and Douglas, *Biology 2e*, section 7.2, step 6, supports the need for NAD+ to oxidize
  GAP and the effect of running out. Section 7.5, Figures 7.16-7.17 and their reaction descriptions,
  supports the two branches. The temporary addition of NAD+ is a thought experiment with no
  other recycling reaction. The commitment, comparison, and revision sequence uses Barkley and
  Major's "Think-Pair-Share" procedure with timings chosen for this route.

### December 2026 fresh course pass

- The opening compares dough rise with gas release from sparkling water, then
  separates that observation from evidence of cell-free fermentation.
  [Buchner's 1907 Nobel
  lecture, pages 10-11 of the PDF](https://www.nobelprize.org/uploads/2018/06/buchner-lecture.pdf#page=10)
  describes ethanol and carbon dioxide production and the controls for intact
  yeast. The slide does not reproduce the lecture's artwork or wording.
- The lactate model retains 1 minute each for commitment, comparison and revision.
  The course figure in "What Can Form Without NADH Donation?" shows carbon separately from
  NADH donation. "Lactate During Muscle Work" uses
  [an original BIOL 301 diagram](assets/lect12c-fermentation/lactate-carrier-cycle.drawn.svg)
  drawn from the "Check the Balance" table. Its carbon counts match the 11C feedback diagram.
  A separate pair of arrows shows where NADH delivers electrons and where regenerated
  NAD+ returns. The drawing uses no external artwork. The previous OpenStax Figure 7.16
  is retained in assets with its provenance below. The two old athletics photo placements
  are inactive.

### Gas in dough and sparkling water

- Slide 4 uses the course-original schematic
  [gas-in-dough-and-water.drawn.svg](assets/lect12c-fermentation/gas-in-dough-and-water.drawn.svg).
  It compares gas pockets trapped in risen yeast dough with CO2 bubbles escaping sparkling
  water. The starting height is a visual reference, not measured data. The schematic shows
  gas retention and release; it does not identify how yeast produced the gas.
- The slide adapts the fermentation classification bank at
  `problems/multiple_choice_statements/biotechnology/fermentation.yml`. Students identify the
  sample that traps gas and rises, then judge whether bubbles establish alcoholic fermentation
  and name another supporting product. Yeast respiration can also yield CO2, while ethanol
  provides additional evidence for alcoholic fermentation. The slide's Biology Problems
  adaptation credit is separate from this course-original figure.

### Pre-redesign reference and provenance

Older slide numbers below refer to the pre-redesign source.

- Reading - OpenStax *Biology 2e*, Section 7.5, "Metabolism without Oxygen." Clark, Choi, and
  Douglas (2018, local 2026 edition). The section distinguishes fermentation from anaerobic
  respiration, explains NAD+ regeneration, and locates glycolytic ATP production.
- Teaching rationale - Barkley and Major (2018), *Interactive Lecturing*, Active Learning
  Technique 19, "Think-Pair-Share," sections "Description and Purpose" and "Procedures."
  The prompt uses an individual model, peer comparison, and revision. Timings are a local
  design choice.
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
- Figures and decisions - The Spring 2024 PDF records the inherited teaching order and examples.
  The inventory below documents pre-redesign artwork. The current Djot deck uses course diagrams.

### Pre-redesign artwork credits

- Course-original fermentation and metabolism diagrams appeared at pre-redesign slides 5-6, 27,
  30-31, 34, 37, and 43-46. The pre-redesign inventory includes `metabolism-overview.svg`,
  `yeast-fermentation.svg`, `pyruvate-pathway-branches.svg`, `alcohol-reaction-scheme.svg`,
  `alcohol-fermentation-balance.svg`, `lactate-reaction-scheme.svg`,
  `hypothetical-bus-fermentation.svg`, `central-metabolism-map.svg`, `nutrient-entry-points.svg`,
  `pathway-network-overview.svg`, and `respiration-pathway-zoom.svg`. The course diagrams have no
  personal byline. `alcohol-reaction-scheme.svg`, `metabolism-overview.svg`, and
  `central-metabolism-map.svg` remain active on physical slides 10, 16, and 17, respectively.
- Pre-redesign slide 16 used the Eliud Kipchoge photograph by Desitlicheresguruweil, CC BY-SA 4.0.
  [Wikimedia file](https://commons.wikimedia.org/wiki/File:Eliud_Kipchoge_in_Berlin_(cropped).jpg)
- Pre-redesign slide 21 used the Mamdouh Elssbiay ("Big Ramy") photograph by Hany Pink, CC BY 3.0.
  [Wikimedia file](https://commons.wikimedia.org/wiki/File:Big_Ramy2.png)
- Pre-redesign slide 35 used OpenStax *Biology 2e* Figure 7.16, Rao, Ryan, Tag, and Fletcher
  (Texas A&M University), CC BY-NC-SA 4.0. [OpenStax section 7.5](https://openstax.org/books/biology-2e/pages/7-5-metabolism-without-oxygen)

- Transfer - "12C - What fails when fermentation is blocked?" and its worked answer are in
  [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md) and
  [UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md). Its individual, comparison, and revision
  stages total 5 minutes.


### TCA annotation fit (December 23, 2026)

The December 23 fit split the What Changes statements across centered lines in the
original 1200 x 650 diagrams. The current 1200 x 647 `tca_refresh/step-{2,4,5,8}-fit.drawn.svg`
files pair cycle wheels with Ferrum molecular panels. Steps 2, 4, 5 and 8 occupy 12B source
slides 24, 26, 27 and 30, respectively. See the [artwork catalog](../../artwork_evidence.tsv) and
the [original BIOL 301 authorship and scientific source](#active-artwork-credits).

## Objective check 12C

- Physical slide 13 asks students to classify two oxygen-free electron routes, cite an arrow in
  each, and locate ATP production. They write individually for 20 seconds, compare reasons with a
  partner or trace the routes alone for 20 seconds, and revise after the click reveal. The reveal
  names direct transfer from NADH to acetaldehyde in A and chain-to-nitrate transfer in B. It
  distinguishes glycolytic ATP in A from ATP synthase in B and names oxygen as the terminal
  acceptor in aerobic respiration. Physical slide 14 applies ATP accounting to a switch from
  lactate to ethanol. The page 23 practice asks students to predict the effect of blocked NAD+
  recycling.
- Concept sources verified in George Johnson, *The Living World*, 3rd ed. (2002), sections 5.11,
  "An Overview of Cellular Respiration" (nitrate as a terminal acceptor), 5.12, "Using Coupled
  Reactions to Make ATP" ("Fermentation" and Figure 5.28), and 5.14, "Using Electrons to Make
  ATP" (chemiosmosis). The local text is
  `biol301/old/general_biology/Johnson_The_Living_World-2002.md`. The comparison and revision draw
  on Barkley and Major, *Interactive Lecturing* (2018), Active Learning Technique 19,
  "Think-Pair-Share," specifically "Description and Purpose" and "Procedures."
- [two-electron-routes.drawn.svg](assets/lect12c-fermentation/two-electron-routes.drawn.svg) is an
  original BIOL 301 vector schematic with independently drawn routes, carrier forms, and membrane
  geometry. Solid rust arrows trace electrons. Dashed blue arrows trace protons. The chain groups
  carriers and illustrates a qualitative gradient. The figure uses editable vector shapes and
  text and contains no imported artwork.
