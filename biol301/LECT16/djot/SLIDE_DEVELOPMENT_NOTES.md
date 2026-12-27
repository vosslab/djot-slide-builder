# Lecture 16 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

OpenStax passages below are from *Biology 2e* by Mary Ann Clark, Jung Choi, and Matthew Douglas
(2018). Barkley and Major (2018), *Interactive Lecturing: A Handbook for College Faculty*,
"Asking Students Questions," grounds individual commitment, peer explanation, and revision as
design rationale. The two Lecture 16B decks are distinct. Response covers section 9.3. Cell Death
centers on apoptosis in 9.3 and includes supplemental autophagy and necrosis.

## Content currency

- **16C15.** The review shares the revised BIOL 301
  [inhibitor-comparison.drawn.svg](../../LECT11/djot/assets/lect11b-enzymes/inhibitor-comparison.drawn.svg)
  from 11B60. Students identify separate-site binding and look for a lower maximum rate
  and unchanged apparent K<sub>m</sub> in pure noncompetitive inhibition.
  [IUB enzyme kinetics recommendations (1981)](https://iubmb.qmul.ac.uk/kinetics/ek4t6.html).
- **16C23.** The editable table uses the same rounded accounting as 12B14 and 12B39.
  The 4 H+ equivalents per exported ATP include ATP synthase, phosphate import and
  ADP/ATP exchange. The table gives about 2.5 ATP per electron pair entering at complex I
  and 1.5 per succinate electron pair entering at complex II.
  [Watt et al. (2010)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2947889/).

## December 24, 2026 course artwork

- **16C:5.1** uses `separate-cell-samples.drawn.svg`, an original BIOL 301 course
  illustration based on the fictional review observations. Compare the boundaries of the
  sealed fragments and ruptured cell, then use cargo recycling and survival in the third
  sample. The native prompts ask students to match processes and identify leakage before 16C6.
- **16B5:2.1 and 16B5:3.1** use the standalone `openstax-mouse-embryo-foot-marked.png`.
  The micrograph is OpenStax *Biology 2e* Figure 9.15, adapted from Michal Mañas,
  CC BY-NC-SA 4.0. The marked copy adds the BIOL 301 team's landmark A at the tissue bridge
  below the notch. Its dimensions and 500 &micro;m scale bar match
  `openstax-mouse-embryo-foot.png`, the unchanged source photograph.
- **16B5:2.2 and 16B5:3.2** use the original BIOL 301 `interdigital-webbing-model.drawn.svg`.
  Its three vector stages show local cell death and a deeper gap. The micrograph supplies one
  observed stage. Students compare it with the model and propose a time series that could
  distinguish cells dying in place from their moving elsewhere. The former
  `interdigital-marked-foot-model.image.svg` combined both panels.
  [OpenStax Figure 9.15](https://openstax.org/books/biology-2e/pages/9-3-response-to-the-signal),
  [interdigital apoptosis evidence](https://pubmed.ncbi.nlm.nih.gov/7604973/).
- **16C:30.1** uses the original BIOL 301 `photosynthesis-atom-routes.drawn.svg` by Codex,
  also used at 14D:18.1 and 14E:14.1. Independent paths trace water oxygen to O2 and the net
  carbon contribution from CO2 to G3P. Ask what happens to fixed-carbon reduction if NADPH
  delivery stops. The prior course model `carbon-and-carrier-routes.drawn.svg` served this slot.
  [Lecture 14 provenance](../../LECT14/djot/SLIDE_DEVELOPMENT_NOTES.md#december-24-2026-course-artwork).
- **16C:44.1** shares `rtk-model-recap.drawn.svg` with 15C:50.1. Follow the two bound receptors
  through pairing and phosphorylation of the opposite tails to adaptor docking. **16C:45.1**
  uses `lgic-model-recap.drawn.svg`, which reuses the closed, open and reset geometry from
  15C:20-22 in one strip. Follow ligand binding at its lateral pocket and ions through
  the open pore, then find the ions that remain below after closure. The original BIOL 301
  mechanism models replace `re16-slide112-refresh.svg` and `re16-slide114-refresh.svg`, respectively.
  OpenStax section 9.1 supplies concept context. The Spring 2024 review pp. 109 and 111 show
  the earlier Campbell receptor figures.
  [Lecture 15 provenance](../../LECT15/djot/SLIDE_DEVELOPMENT_NOTES.md#december-24-2026-course-artwork).

## [lect16b-cell_comm_4-response.djot](lect16b-cell_comm_4-response.djot)

Section 9.3, "Response to the Signal," supports response, amplification, and termination.
"Commit: Where Does Amplification Occur?" asks for an individual mechanism prediction before
adjacent feedback explains repeated catalytic action. "Apply: Same Signal, Different Cell"
tests how different proteins can yield different outcomes and has adjacent feedback. "Map the
Signal in 60 Seconds" asks students to place three stage labels and identify four molecular or
response features. Allow 45 seconds alone and 15 seconds for a partner check or revision before
the labeled answer.

The original BIOL 301 dot plot `assets/lect16b-cell_comm_4-response/response-time-to-baseline.drawn.svg`
appears on *Termination Requires Reversal or Removal*. It plots the six fictional times from the
preceding *Which Cell Responds Longer?* table, using one linear axis that starts when the pulse
ends. The marks show when each readout returns to baseline.

### Objective check 16B4

On physical slide 3, both receptor readouts return at 10 seconds. The first difference is
cytosolic cAMP at 20 versus 90 seconds, followed by glycogen breakdown at 30 versus 100 seconds.
Use the spoken prediction time in the 12-minute segment. After matching starting cAMP levels
and stopping production, give 10 seconds to choose a decay pattern and 5 seconds to compare or
check a reason. Reveal the key and ask students to revise one phrase. A slower drop in B
supports slower net removal and leaves its mechanism open. Matching drops leave longer
production possible in the original pulse.

Lodish et al., *Molecular Cell Biology*, 9th ed. (2021), section 15.4 and Figure 15-18,
distinguish adenylyl cyclase production from phosphodiesterase hydrolysis of cAMP. Section
15.1 explains how protein phosphatases remove target phosphates. The slide uses the dot plot
and text choices. [READ_SIGNAL_DECAY.md](../../practice/READ_SIGNAL_DECAY.md) extends the check
with original hypothetical decay curves, an equivalent text description, and a target
dephosphorylation case. Unit 2 practice p. 34 applies related reasoning to a pathway.

At physical slide 8, use the cascade narration time to revisit the lag between cAMP and glycogen
breakdown. Allow 20 seconds to select a phosphorylated target and explain its reset, 10 to compare,
and 15 to key and revise. A protein phosphatase removes an activating phosphate from glycogen
phosphorylase, so its activity and the breakdown rate fall. An upstream phosphatase can also
reduce new phosphorylation along the cascade. The slide 7 cAMP figure and slide 8 cascade figure
locate the messenger and target reactions. Compare the phosphodiesterase reaction in 15D12
with phosphatase hydrolysis in 15D4. The practice case and Lodish sections 15.1 and 15.4 above
support the same distinction. The one-to-many kinase mechanism remains visible in the cascade
figure and is checked separately at slides 9-10.

## [lect16b-cell_comm_5-cell_death.djot](lect16b-cell_comm_5-cell_death.djot)

Section 9.3, "Response to the Signal," supports apoptosis signaling and developmental digit
separation, not the autophagy classification correction. Galluzzi et al. (2018), NCCD
recommendations, *Cell Death & Differentiation* 25:486-541,
[terminology review](https://pmc.ncbi.nlm.nih.gov/articles/PMC5864239/) supports the distinctions
for autophagy-dependent death and necrosis. Sections 10.4 and 16.7 are context, not the basis for
defining autophagy.

The original vector schematic `assets/lect16b-cell_comm_5-cell_death/autophagy-evidence.drawn.svg`
shows intracellular cargo enclosure and lysosomal recycling. It is a new author-created summary
informed by Galluzzi et al. (2018), not recovered source artwork.

"Developmental Cell Death: Read the Evidence" takes 2 minutes individually and 3 minutes to
compare and revise. Students state what digit images establish and what they cannot establish
about the initiating signal. Adjacent feedback gives the bounded inference. The standalone
transfer task tests whether perturbation and restoration data support autophagy-dependent death.

Autophagy is recycling that often supports survival. Vacuole counts alone do not establish flux or causation. Necrosis is morphology that can follow accidental damage or regulated signaling.

### Objective check 16B5

- **Slide 7, Trace the Signal to the Fragments.** Use slide 6 to introduce the two relays, define
  caspases and leave both routes for students to build. In place of the trigger explanation,
  give 30 seconds to trace possible routes from severe DNA damage and an outside ligand binding
  a death receptor. Allow 10 seconds to check the starting links and mark what limits leakage.
  Reveal the key and give 20 seconds to revise. The DNA damage route can relay through
  mitochondria. A bound death receptor recruits relay proteins. Both routes activate caspases,
  which cut target proteins. Fragment membranes contain cell contents before clearance. The
  damage cue allows other outcomes, such as arrest and repair.
- **Slide 9, Recycling, Leakage, or Fragments?** In place of the terminology-table reading,
  give 10 seconds to match three fictional observations and underline the leakage clue, then
  5 seconds to compare or check. Reveal the matches and ask for one revision. Lysosomal delivery
  indicates autophagy, swelling and rupture indicate necrotic morphology with leakage, and
  shrinking and membrane-bound fragments point to apoptosis with containment. In a real sample,
  follow the cells over time and check pathway evidence. Slide 10 and Unit 2 practice p. 35
  ask what perturbation and restoration would show about autophagy's role. Slide 21 retrieves
  the containment step.

The original text checks fit in the 13-minute segment. Lodish et al., *Molecular Cell Biology*,
9th ed. (2021), section 22.4 and Figure 22-34, support the apoptosis trace. Section 14.6
supports lysosomal recycling. Slide 9 retains the Galluzzi et al. terminology citation.

## [lect16c-chapter_8-11-review.djot](lect16c-chapter_8-11-review.djot)

This selective review uses OpenStax *Biology 2e* (Clark, Choi, and Douglas, 2018), not full
chapter coverage. Selected content aligns with sections 6.1-6.5 on energy and metabolism,
potential, kinetic, free, and activation energy, thermodynamics, ATP, and enzymes. Cellular
respiration content aligns with sections 7.1-7.5 on energy in living systems, glycolysis, pyruvate
oxidation and the citric acid cycle, oxidative phosphorylation, and metabolism without oxygen.
Photosynthesis content aligns with sections 8.1-8.3, "Overview of Photosynthesis," "The
Light-Dependent Reactions of Photosynthesis," and "Using Light Energy to Make Organic Molecules."
The review traces Calvin-cycle carbon from CO2 fixation to two 3-PGA molecules, then through
ATP- and NADPH-supported reduction to G3P.
Cell signaling content aligns with sections 9.1-9.3, "Signaling Molecules and Cellular Receptors,"
"Propagation of the Signal," and "Response to the Signal." Sections 10.3, 10.4, and 16.7 provide
cell-cycle or cancer context only. This review does not cover section 9.4 or eukaryotic cell
division. Section 8.3 supports Calvin-cycle content and CAM carbon capture, not detailed C3/C4
comparisons or photorespiration. Autophagy and necrosis are supplemental. No new OpenStax
figure is copied.

The 9-minute "Four-Topic Diagnostic" gives 4 minutes for individual commitment, 3 minutes for
partner reasoning, and 2 minutes for revision. It samples energy, respiration, photosynthesis,
and signaling. Item D asks students to identify and justify first and second messengers. The
adapted BPQ item comes from
`problems/multiple_choice_statements/cell_biology/secondary_messenger.yml`, is visibly credited,
and asks which response requires active PKA. Adjacent feedback explains the answer and gives a
study move for each missed item. The individual response, peer explanation, and revision follow
the question sequence described by Barkley and Major (2018), *Interactive Lecturing: A Handbook
for College Faculty*, "Asking Students Questions."

The source PDF locator is `lect16c-Chapter_8-11-REVIEW.pdf` in
`biol301/old/Current-Unit_2-Spring_2024/`. It provides historical slide sequence and source
context. The Spring 2027 course pass below records the active OpenStax placements and credits.
Galluzzi et al. (2018), NCCD recommendations, *Cell Death & Differentiation* 25:486-541,
[terminology review](https://pmc.ncbi.nlm.nih.gov/articles/PMC5864239/), supports the cell-death
terminology. Autophagy is recycling that often supports survival; vacuole counts alone do not
establish flux or causation. Necrosis describes morphology that can follow accidental damage or
regulated signaling.

Slide 19 defines a ligand as a molecule or ion binding a target such as an enzyme or receptor.
Slide 74's chloroplast alt text names the lumen. Slide 121 replaces the mismatched cAMP/calcium
pathway art with a copy of Lecture 15D's new calcium-reset drawing; its prompt contrasts ATP use
with voltage-driven mitochondrial uptake and links the 2021
[Physiological Reviews calcium homeostasis article](https://journals.physiology.org/doi/10.1152/physrev.00041.2020).
Slide 125's title now describes its divergence, convergence, and crosstalk panels, with a speaker
note cue to identify them.

## Objective check 16C

Physical slide 3 asks students to use the case clues in A, B and D in their original
4-minute solo and 3-minute comparison or evidence check. In A, a hypothetical reaction reaches
the same equilibrium sooner with an enzyme. The two parts of that observation support different
judgments. Slide 4 ties the shorter time to a lower activation barrier and the unchanged
equilibrium to unchanged reaction free energy at a given composition. Students can revise their
explanation during the debrief. The energy profile with and without enzyme is available for
later practice at physical slide 10.
Bruce Alberts, Alexander Johnson, Julian Lewis, Martin Raff, Keith Roberts, and Peter Walter,
*Molecular Biology of the Cell*, 4th ed. (2002), chapter 2, "Catalysis and the Use of Energy by
Cells," Figure 2-53, compares the catalyzed and uncatalyzed rates and equilibrium compositions.

Physical slide 4, *Repair the Causal Links*, keeps the four claim repairs and adds a brief pump
check within the existing debrief. Students write the signed sum, predict the favored direction,
and trace the shared step. They compare or check their reasoning, consider a separate ATPase,
then revise after a click reveals the result. The model from 10B slides 18-19 uses one ATP per
cycle. Under the same conditions, adding -7.3 and +5.0 gives -2.3 kcal/mol of cycles.
ATP transfers phosphate to the pump, whose shape change moves ions uphill. For transport
without that coupling, the change is still +5.0 kcal/mol of cycles. The Unit 2 practice task
[*Is ATP coupling enough?*](../../practice/UNIT_2_STUDENT.md#10b---is-atp-coupling-enough)
uses the same reasoning for glutamine synthesis.

The BIOL 301 course drawing
[`pump-coupling-work.drawn.svg`](assets/lect16c-chapter_8-11-review/pump-coupling-work.drawn.svg)
is an original vector schematic by Codex. A diamond marks ATP's terminal phosphate in the two
membrane cross-sections. A single marked ion represents the transport work, and later reset
steps are described in the speaker notes. The model values come from 10B. The mechanism was
checked against *Molecular Biology of the Cell*, 4th ed. (Bruce Alberts, Alexander Johnson, Julian
Lewis, Martin Raff, Keith Roberts, and Peter Walter, 2002), chapter 11, "The Plasma Membrane
Na+-K+ Pump Is an ATPase," and *Biology 2e* (Mary Ann Clark, Jung Choi, and Matthew Douglas,
2018), sections [5.3, "Active Transport"](https://openstax.org/books/biology-2e/pages/5-3-active-transport)
and [6.4, "ATP: Adenosine Triphosphate"](https://openstax.org/books/biology-2e/pages/6-4-atp-adenosine-triphosphate).

Physical slides 5-6 replace the most-missed figure detour and one-choice study task with a shared
mechanism check. Keep 4 minutes solo and 3 minutes compare for the original claims. Tally, debrief
and run the pump check in minutes 7-11. At 11:00 elapsed, give all students 3 minutes for all
three cases. Suggest 45 seconds each for B and C and 90 for D with the death evidence. Use 90
seconds to compare missing links and leakage evidence or check the reasons alone. At 15:30,
show the keys. Give about a minute each to work through B, C and D. Use the final 90 seconds to
revise all three answers. Keep the topic figures for follow-up.

- **B. Fermentation.** Trace glycolysis to ATP by direct phosphate transfer and glucose-derived
  electrons to NADH. Pyruvate accepts the electrons and becomes lactate, restoring the NAD&#x207A;
  that glycolysis needs. The model uses lactate formation as the route for NAD&#x207A; regeneration.
  [Lecture 12C, Glycolysis Needs NAD&#x207A; and Lactate During Muscle Work](../../LECT12/djot/lect12c-fermentation.djot)
  states the chemistry and per-glucose accounting. See also the review's glycolysis and lactate
  figures at 16C20 and 16C26.
- **C. Photosynthesis.** Locate light reactions at the thylakoid membrane and the Calvin cycle in
  stroma. ATP and NADPH form on the stroma side and reach the cycle there. ATP transfers a
  phosphate during 3-PGA activation and NADPH supplies electrons for reduction to G3P.
  [Lecture 14D, Reduction Uses ATP And NADPH and Light Reactions Supply The Calvin Cycle](../../LECT14/djot/lect14d-photo6-dark_reactions.djot)
  locates these steps. The original atom-route diagram is available at 16C30.
- **D. Signaling and death evidence.** Students trace binding, Gs, cyclase, cAMP and PKA from
  [Lecture 15D slides 10-12](../../LECT15/djot/lect15d-cell_comm_3-transduction.djot).
  With PKA already active, students choose which downstream target to test. The model uses the
  named phosphorylase kinase and glycogen phosphorylase route for the cascade diagram from
  [16B4 slide 8](lect16b-cell_comm_4-response.djot). The morphology clues come from
  [16B5 slides 6-10](lect16b-cell_comm_5-cell_death.djot). Fragment membranes retain contents,
  ruptured cells leak, and cargo recycling in a surviving cell supports autophagy. The study
  bank revisits the distinctions at 16C50-52.

## Figure provenance before the course pass

- 16B4: Slides 4, 6-14, and 23-29 use original BIOL 301 vector diagrams; no external image files are embedded. Slide 13 is a labeled schematic based on Matheos et al. ([article](https://doi.org/10.1083/jcb.200309089)); this is a scientific source, not copied artwork. OpenStax section 9.3 is also a concept reference. OpenStax's [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) terms, including NonCommercial, apply to cited OpenStax content, not to the course diagrams.
- 16B5: Slides 4, 7-9, 12, 16-17, and 30 use original BIOL 301 diagrams. Slides 10, 13, and 14 use Balvan et al.'s TEM Figure 4 ([article](https://doi.org/10.1371/journal.pone.0121674), [figure file](https://journals.plos.org/plosone/article/figure/image?id=10.1371/journal.pone.0121674.g004&size=large)), CC BY 4.0; slide 10 keeps the six-panel figure, and slides 13-14 crop panels A and D while retaining arrows and scale bars. Slide 20 pairs an original labeled model with OpenStax Figure 9.15, credited to Michal Manas; source [section 9.3](https://openstax.org/books/biology/pages/9-3-response-to-the-signal), [image file](https://openstax.org/apps/image-cdn/v1/f%3Dwebp/apps/archive/20260604.144757/resources/cc7729e557c17ff2a004796b62750b279d562d70), CC BY-NC-SA 4.0 including NonCommercial and ShareAlike. Only placement/resizing changed for the photo; the adjacent course diagram is explicitly a model.
- 16C: Slides 6-25, 38, 40, 43-48, 51, 54, 57, 60-63, 68-98, 104, 110, 112, 114, 117, 119-126, and 130-132 use original BIOL 301 course artwork, same-course lecture art, or native editable equations. For sibling-course art, direct source slides are 12B39 for 16C54 (exact same SVG bytes, verified hash above), 15D20 for 16C121, and the listed 15C/16B source slides for the copied response diagrams. New diagrams use OpenStax biology as a concept reference; OpenStax is not their artwork source. External OpenStax figure placements in 16C are slides 26 (Figure 6.21; Rao et al.), 36 (Figure 7.2; Ryan, Rao, and Fletcher), 37 (section 7.1 image; figure-level creator credit not established), 43 (Figure 7.7; Rao and Ryan), 51 (Figure 7.14; Rao, Ryan, Fletcher, and Tag), 68 (Figure 8.6; figure-index credit not established), 69 (Figure 8.7; Rao, Ryan, Fletcher, Hawkins, and Tag), 78 (Figure 8.14; Rao, Ryan, Tag, Fletcher, and Hawkins), 81 (Figure 8.16; Rao, Ryan, Fletcher, and Hawkins), 87 (Figure 8.17; Rao, Ryan, and Fletcher), and 91 (Figure 8.19; Rao, Ryan, Tag, Fletcher, and Hawkins). These OpenStax figures are CC BY-NC-SA 4.0, including NonCommercial and ShareAlike; the cited source image files are unchanged at the pixel level, except slide 40 which places Figures 7.7-7.9 together. Check the figure-index row for each exact printed credit. The source artwork's printed creator is not resolved for Figures 7.8-7.9. Slide 128 uses the same cropped panel A from Balvan et al. Figure 4 (CC BY 4.0) described above; the crop retains the source arrow and scale bar. Source links: [6.5](https://openstax.org/books/biology-2e/pages/6-5-enzymes), [7.1](https://openstax.org/books/biology-2e/pages/7-1-energy-in-living-systems), [7.2](https://openstax.org/books/biology-2e/pages/7-2-glycolysis), [7.4](https://openstax.org/books/biology-2e/pages/7-4-oxidative-phosphorylation), [8.1](https://openstax.org/books/biology-2e/pages/8-1-overview-of-photosynthesis), [8.2](https://openstax.org/books/biology-2e/pages/8-2-the-light-dependent-reactions-of-photosynthesis), and [8.3](https://openstax.org/books/biology-2e/pages/8-3-using-light-energy-to-make-organic-molecules). The OpenStax section citations on course-original art identify concept sources, not copied figures.

## Spring 2027 course pass

- **16B4, Which Cell Responds Longer?** The receptor, cAMP and glycogen breakdown times
  are hypothetical data presented as the end of a same-duration pulse. Students identify the
  first divergent readout from the written table and compare ways a response can outlast an
  input. The existing 60-second map remains a separate prompt and answer. `Commit: Where Does
  Amplification Occur?` uses the enzyme examples without a fixed molecular yield. The two-cell
  transfer compares an enzyme response with a change in mRNA. `The Yeast Receptor Is Just the
  Start` returns to the 15B organism via the original Fus3/formin schematic. The cited primary
  article supplies the biological evidence. [Matheos et al. (2004)](https://doi.org/10.1083/jcb.200309089).
- **16B5, Developmental Cell Death: Read the Evidence.** The original BIOL 301 diagram sits beside
  the resized OpenStax photograph. The current attribution specifies that OpenStax adapted the
  image from Michal Manas and the course resized it and added a landmark marker. The
  500 &micro;m bar remains visible. The diagram
  summarizes an interpretation of tissue removal, and the light micrograph shows one stage.
  Slides ask for an additional observation, then address apoptosis, death triggers, the tumor
  example and autophagy. The original TEM Figure 4 remains with the two later crops. The A and D
  captions say "cropped," identify the panel, link CC BY 4.0 and retain the arrows and scale bars.
  [OpenStax Figure 9.15](https://openstax.org/books/biology-2e/pages/9-3-response-to-the-signal),
  [Balvan et al. Figure 4](https://doi.org/10.1371/journal.pone.0121674.g004),
  [interdigital apoptosis evidence](https://pubmed.ncbi.nlm.nih.gov/7604973/).
- **16C, Four Claims to Check and Study References by Topic.** The diagnostic leads the meeting.
  The original timing, correct photosynthesis claim and credited messenger question are retained.
  The electron transfer claim now requires a gradient prediction, and the messenger claim asks
  what happens when the measured response needs an inactive kinase. The reference section
  retains selected energy, pathway and update examples with exact figure credits from the
  current OpenStax captions. Active figures 8.6, 8.14, 8.17 and 8.19 carry linked
  CC BY-NC-SA 4.0 and access text. Figure 8.14's alt text now describes the
  pigment structures and absorption curves. The former 7.7-7.9 composite and uncited NAD redox
  screenshot are retired from this review. The diagnostic claims and timing data use editable
  Djot tables. The PLOS panel A appears in 16B5 only. Assets from the earlier review are
  retained locally. The assembled figure placements, including image captions and answer
  visibility, remain for joint ODP/PDF review.
- **16C16, Feedback Inhibition.** The original BIOL 301 drawing `isoleucine-feedback.drawn.svg`
  comes from 11B75 via `repo:`. Have students use the allosteric binding arrow to explain why
  the first reaction slows before the amount of enzyme changes. Return to claim A and connect
  enzyme activity to the activation barrier. The former image `re16-slide026-refresh.jpg` was
  OpenStax *Biology 2e* Figure 6.21 by Rao, Ryan, Tag, Hawkins, and Fletcher, Texas A&M.
  [OpenStax section 6.5](https://openstax.org/books/biology-2e/pages/6-5-enzymes),
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- **16C18, Electron Transport and the Proton Gradient.** The original BIOL 301 drawing
  `respiration-routes.drawn.svg` comes from 12B11 via `repo:`. To revisit claim B, ask students
  to trace the route through ATP synthase and predict ATP output if protons return through a
  leak while oxygen use continues. The former image `re16-slide051-refresh.png` was OpenStax
  *Biology 2e* Figure 7.14 by Rao, Ryan, Fletcher, and Tag, Texas A&M.
  [OpenStax section 7.4](https://openstax.org/books/biology-2e/pages/7-4-oxidative-phosphorylation),
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- **16C, Carbon Oxidation and Glycolysis.** Source slides 19 and 20 use original BIOL 301
  drawings shared with [Lecture 11C](../../LECT11/djot/SLIDE_DEVELOPMENT_NOTES.md).
  [Carbon oxidation](assets/lect16c-chapter_8-11-review/carbon-oxidation.drawn.svg) shows the
  five molecular structures and their carbon oxidation numbers. The slide asks students to
  compare the endpoints using a bond they can see. [Glycolysis net yield](assets/lect16c-chapter_8-11-review/glycolysis-net-yield.drawn.svg)
  shows the split and the per-glucose accounting for ATP, NADH, and pyruvate. Historical raster
  credits are Ryan, Rao, and Fletcher, Texas A&M, for `re16-slide036-refresh.png`
  ([OpenStax Figure 7.2](https://openstax.org/books/biology-2e/pages/7-1-energy-in-living-systems))
  and Rao and Ryan, Texas A&M, for `re16-slide043-refresh.png`
  ([OpenStax Figure 7.7](https://openstax.org/books/biology-2e/pages/7-2-glycolysis)). Both
  raster figures carry [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- **16C30, Two Stages of Photosynthesis.** The
  [December 24 artwork record](#december-24-2026-course-artwork) credits the current shared
  asset. In an earlier version of the review,
  `re16-slide069-refresh.jpg` was OpenStax *Biology 2e* Figure 8.7 by Rao, Ryan, Fletcher,
  Hawkins, and Tag, Texas A&M.
  [OpenStax section 8.1](https://openstax.org/books/biology-2e/pages/8-1-overview-of-photosynthesis),
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- **16C34, Photosystem II.** The original BIOL 301 drawing `psii-structural-context.drawn.svg`
  comes from 13D6 via `repo:` and also appears on 13D24. It shows one photon absorbed by an
  antenna pigment, a dashed excitation path to P680, and a solid electron transfer to the primary
  acceptor. Ask students to identify the step that would stop if the acceptor could not receive
  the electron, then connect that step to the source of NADPH in claim C. The former image
  `re16-slide081-refresh.png` was OpenStax *Biology 2e* Figure 8.16 by Rao, Ryan, Fletcher,
  and Hawkins, Texas A&M.
  [OpenStax section 8.2](https://openstax.org/books/biology-2e/pages/8-2-the-light-dependent-reactions-of-photosynthesis),
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

