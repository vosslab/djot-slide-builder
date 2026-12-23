# Lecture 11 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## [lect11b-enzymes.djot](lect11b-enzymes.djot)

- Reading - OpenStax *Biology 2e*, Section 6.5, "Enzymes." Clark, Choi, and Douglas (2018,
  local 2026 edition). The section supports activation-energy reduction without changing
  reaction free energy, environmental effects, allostery, feedback, and inhibitor distinctions.
  Section 6.2 supports the distinction between the activation barrier and the net free-energy
  change: even exergonic reactions need activation energy. Slides 19-24 clarify that enzymes
  are usually proteins but can be catalytic RNA, distinguish reagents, reactants, products,
  and the transition state, and define coenzymes as organic cofactors. Slide 22 retains the
  maltose-to-glucose figure and asks students to track substrate binding, product release,
  and enzyme reuse; slide 25 gives sucrase hydrolysis of sucrose as another example. Slides
  28-29 distinguish the slow rate of uncatalyzed glucose oxidation from its negative Delta G.
- Glucose oxidation - Cooper, *The Cell*, "Metabolic Energy," gives a standard free-energy
  change of about -686 kcal/mol glucose for complete glucose oxidation
  (https://www.ncbi.nlm.nih.gov/sites/books/NBK9903/). This supports the numerical premise on
  slide 28.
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
- Original Chapter 6 goals - the live slide 3, "OpenStax Chapter 6 Goals," preserves the
  original five goal statements on distinguishing pathway and energy terms, thermodynamics,
  free energy and cellular work, ATP, activation energy, and allostery. Slide 2 has focused
  enzyme objectives. Slide 3 is the brief Chapter 6 bridge after Lecture 10B.
- Figures and decisions - `biol301/old/Current-Unit_2-Spring_2024/lect11b-enzymes.pdf`
  pages 29 and 31 support recovered activation-energy diagrams.
  page 44 supports paired temperature and pH graphs. Printed Pearson credits remain. Four
  progressive enzyme-cycle stages from pages 39-42 retain their order and legacy BIOL 301
  source credit. No publisher or license is inferred. The recovered
  `assets/lect11b-enzymes/sucrase-figure.svg` restores the missing label from page 24.
  `assets/lect11b-enzymes/feedback-inhibition-openstax-6-21.jpg`, OpenStax Figure 6.21,
  "Feedback Inhibition," replaces an
  incomplete placement. Its embedded Rao, Ryan, Tag, Hawkins, and Fletcher credit is retained,
  with standard OpenStax CC BY-NC-SA 4.0 attribution on the slide. Legacy source IDs 8.12,
  8-15, and 8.16-4 are documented in the source record, not live slide text. Original 93-slide
  order and 55 figure placements remain.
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
  proton accounting and reoxidation. Files `image_014.png` through `image_020.png` remain on disk;
  the first four are no longer placed, and `image_018.png` through `image_020.png` remain in the
  comparison slide. The replacement equations and prompts are course-authored; no source credit
  is inferred for the retained comparison images.
- Teaching rationale - Barkley and Major (2018), *Interactive Lecturing*, section "Asking
  Students Questions." Individual calculation, comparison, and revision structure the
  3-minute individual, 3-minute pair, and 2-minute revision sequence.
- BPQ decision - the match index assigns `problems/matching_sets/biochemistry/respiration.yml`
  to Lecture 12B for stage, location, and result matching. It is not a glycolysis arithmetic
  match. This prompt is instructor-written and makes no BPQ adaptation claim.
- Activity - "Check the Glycolysis ATP Balance" gives a 3-glucose case. Students show ATP used,
  ATP formed, net ATP, NADH, and pyruvate and correct the claim that 6 invested plus 12 formed
  means 18 net ATP. They write for 3 minutes, compare for 3, and revise for 2. Adjacent
  "Glycolysis ATP Balance: Feedback" gives 6 ATP used, 12 formed, 6 net, 6 NADH, and 6
  pyruvate, explaining why investment is subtracted. On slide 65, let students predict the
  first-half accounting before the on-click reveal, then check that steps 1 and 3 spend 2 ATP,
  all six carbons are in two GAP, and no payoff ATP has yet been made. The slide's ledger is
  deliberately simplified to carbon and ATP/ADP accounting; it does not balance protons.
- Figures and decisions - `biol301/old/Current-Unit_2-Spring_2024/lect11c-glycolysis.pdf`
  supports the original 86-slide sequence and question/reveal order, which remain.
  Labeled figures were recovered from the assigned 2024 PDF pages 4, 7, 8, 28, 43, 44, 47,
  49, 52, 54, 60, 68, 70, and 75, preserving Pearson credits. Page 44's art is credited on
  slide to *Biochemistry: A Short Course*, First Edition, copyright 2010 W.H. Freeman and
  Company. The molecule-order key retains the DHAP-to-GAP branch. PFK, not enolase, is named
  as the main rate-limiting control point. The cover maps to OpenStax Chapter 7.
- Step 9 figure - replaced only the missing-label `image_045.jpg` placement on source slide 80
  with `assets/lect11c-glycolysis/enolase_highlights.drawn.svg`, an exact byte copy of the
  course's Ferrum static still in `prototype/assets/biochem_reaction_motion/`. The still labels
  2-phosphoglycerate, phosphoenolpyruvate, enolase, and water, with a reaction arrow and the
  phosphate retained on PEP. The archived 2024 slide PDF, page 72 (Pearson Fig. 9-9-8), supports
  the step-9 sequence and two-molecule-per-glucose stoichiometry; no Pearson image was copied
  into the new figure, and the legacy `image_045.jpg` remains on disk. No license is inferred
  for the new course-authored static figure. The caption asks students to trace phosphate and
  identify what leaves and whether ATP is made. Answer for delivery: water leaves each
  2-phosphoglycerate while phosphate remains on PEP; per glucose, 2 PEP and 2 H2O form. ATP is
  made at step 10 when pyruvate kinase transfers phosphate from PEP to ADP. This is energetic
  bookkeeping, not an organic reaction mechanism; the slide remains static and has no dependency
  on `_temp/` or the prototype animation. Adjacent source slide 81 is unchanged.
- Transfer - the 11C case and key are in [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md)
  and [UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md).

