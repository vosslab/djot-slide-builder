# Lecture 03 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

OpenStax, *Biology 2e*, senior contributing authors Mary Ann Clark, Jung Choi, and Matthew
Douglas (2018), Section 2.3, "Carbon," supports the carbon-specific sequence below. Elizabeth F.
Barkley and Claire Howell Major (2018), *Interactive Lecturing: A Handbook for College Faculty*,
Chapter 2, "Integrating Lectures and Active Learning," subsection "Asking Students Questions,"
describes individual commitment, peer discussion, and a second response. The in-class sequence
uses this as an instructional design rationale, not as evidence of measured outcomes.

## [lect03a-2027_biol301_announcements.djot](lect03a-2027_biol301_announcements.djot)

The dated announcements deck remains a course and schedule deck, not chapter instruction.

## [lect03c-ch04-carbon.djot](lect03c-ch04-carbon.djot)

The carbon sequence covers four covalent bonds, organic molecules, carbon skeletons, isomers
including enantiomers, functional groups, ATP, and amino-acid groups. Its final review also
connects elements and water to OpenStax 2.1-2.3. The section supports these topics but does not
replace the lecture's examples and practice.

The C6H12O6 formula question gives students 30 seconds to choose and explain what the formula
determines, then 60 seconds to compare reasoning with a partner and revise or keep the answer
before the retained reveal. The functional-group BPQ on 03C25 gives 60 seconds
for an individual structure match and energy-transfer choice, followed by 60 seconds of pair
explanation and its reveal. It adapts
`problems/matching_sets/biochemistry/biochemical_functional_groups.yml`. The ambiguous methyl
compound-name clue was not used. The later functional-group transfer prompt in the study block
asks for an individual answer and reason (30 seconds), a 45-second comparison, and the existing
reveal with phosphate explanation.

### Active figure credits and new course artwork

03C:34 retains the OpenStax Figure 2.22 molecular models. On 03C:40, course Ferrum drawings show the four ring types from OpenStax Figure 2.23.
The slides credit CC BY-NC-SA 4.0 and include the OpenStax free-access line.
[OpenStax, *Biology 2e*, Section 2.3, Carbon](https://openstax.org/books/biology-2e/pages/2-3-carbon).
The adipose-tissue micrograph on 03C:42 (earlier slide 24) is Ganimedes' *Tejido adiposo*,
CC BY-SA 3.0. The image is scaled without cropping and its caption names stain and
magnification. [Wikimedia Commons source image](https://commons.wikimedia.org/wiki/File:Tejido_adiposo.JPG).

The former pie-chart jokes on earlier slides 10-11 were original course drawings. The
stereoisomer comparison, ATP diagrams, amino-acid formula, and other molecular SVGs
use Ferrum-rendered structures. The molecular inputs are recorded in the BIOL 301 chemistry catalog. The phosphate-transfer activity uses schematic markers.

The archived 2024 source `biol301/old/Current-Unit_1-Spring_2024/lect03c-ch04-carbon.pdf`
provides concept and sequence context: pages 6-7 for carbon models and valence, pages 12-15, 20,
and 22-27 for carbon skeletons, adipose, and isomers, page 31 and pages 34-40 for functional
groups, pages 43-44 for ATP, and page 45 for amino-acid structure. Figure 4.7c's teaching text
identifies L-alanine and D-alanine, their four substituents, formula C3H7NO2, and non-superimposable
mirror relationship without assigning unsupported R/S labels.

The current enantiomer comparison is a Ferrum drawing in `assets/lect03c-ch04-carbon/enantiomer-pairs.drawn.svg` at 03C:18 (earlier slide 30). The adjacent teaching text describes both activity patterns. S-ibuprofen is more directly active against inflammation and pain, with some R-to-S conversion in the body. R-albuterol relaxes airway muscles, while S-albuterol is less active for that effect. [Ibuprofen review](https://pubmed.ncbi.nlm.nih.gov/2207301/) and [DailyMed albuterol label](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=37c9da32-d2e0-35e0-e063-6394a90a1bba).
The six-carbon question keeps its choices, timing, and reveal, and now states that hydrogen count, rings, and multiple bonds may vary; its speaker-note key gives the five C6H14 skeletons plus cyclohexane and benzene as examples.

The C6H12O6 question now limits the answer to molecular mass: the formula alone does not establish
connectivity or three-dimensional arrangement, so it cannot determine solubility. The ATP labels
state ATP + water -> ADP + inorganic phosphate, with energy released. These repairs follow the
source figure and the Section 2.3 distinctions. Original question/reveal order is retained.

### Evidence-first teaching pass

The earlier slide numbers above refer to the pre-redesign order. The live deck starts
with carbon valence and three native, editable condensed C5H12 structures. The models represent
pentane, 2-methylbutane, and 2,2-dimethylpropane. They were written for this lecture from the
four-bond rule and have no imported art. The response uses the number of carbon neighbors at a
branch rather than the apparent outline of a particular drawing. The existing pentane and
2-methylbutane rendering remains a visual check after the written key. The 2-butene and
L-/D-alanine models follow separate short predictions about restricted rotation and mirror
superposition. The enantiomer drug models and their original evidence remain a comparison of
measured activity. The steroid comparison uses the existing models to inspect a hydroxyl group
and a ketone. It does not assign a biological effect to those groups alone.

An earlier version of Carbon and Functional Groups for Review used seven individual crops of
OpenStax Figure 2.27: hydroxyl, carbonyl, carboxyl, amino, sulfhydryl, phosphate, and methyl.
The assets share the stem `openstax-2.3-fig-2-27-`. Each former placement credited OpenStax,
*Biology 2e*, Figure 2.27, as an adapted crop under CC BY-NC-SA 4.0 and included "Access for
free at openstax.org." `_temp/recording/0203/evidence.tsv` lists the original placements. The source
section is [OpenStax Biology 2e 2.3](https://openstax.org/books/biology-2e/pages/2-3-carbon).
OpenStax 2.3 is the assigned section. Campbell Biology, 12th ed., Concepts 4.2 and 4.3 served
as a coverage benchmark. The redesign moves the organic chemistry jokes and examples to the
review block, removes one repeat of the urea drawing, and keeps its other placement.

Slide 29 uses the original ATP structure diagram. Slide 30 compares hydrolysis with transfer
to glucose. Class time and the Practice 3 cue appear in the Day 03 handoff.

### Original functional-group reference drawings

The seven current review slides use original BIOL 301 line drawings in
`assets/lect03c-ch04-carbon/group-*.drawn.svg`. The drawings use standard chemical
notation. The `openstax-2.3-fig-2-27-*.png` crops described in the earlier pass are
retained as historical assets. The current drawings were composed independently.

The hydroxyl, carbonyl, and carboxyl examples show an ethanol-water hydrogen bond,
two open-chain trioses, and proton loss from acetic acid. Acetate is shown in one
resonance form. The amino example holds the carboxylate constant as glycinate accepts
a proton. The sulfhydryl diagram follows the two cysteine sulfurs into a disulfide.
The phosphate diagram follows transfer from ATP to glycerol, and the methyl diagram
compares cytosine and 5-methylcytosine attached to DNA sugar.

## December 24, 2026 course artwork

### [lect03c-ch04-carbon.djot](lect03c-ch04-carbon.djot)

- **03C:38.1.** The BIOL 301 course team's `hexagon-notebook.drawn.svg` presents three
  freehand line-angle sketches of cyclohexane. Each outline has six corners and six single
  bonds. Students count the corners to see that all three sketches have the same connectivity.
- **03C:39.1.** The BIOL 301 course team's `one-line-ring-comparison.drawn.svg` pairs
  cyclohexane (C6H12) and cyclohexene (C6H10). Students count the attached hydrogens at
  both ends of the changed bond. Each endpoint carries two H at the single bond and one H
  at the double bond. The other four carbons each carry two H.
- **03C:40.1.** The speaking cue applies the corner and element-label conventions to
  the five-membered ring and the ring with a labeled nitrogen. `openstax-2.3-fig-2-23.png`
  retains the existing OpenStax *Biology 2e* Figure 2.23 credit, CC BY-NC-SA 4.0, and
  free-access attribution. [OpenStax section 2.3](https://openstax.org/books/biology-2e/pages/2-3-carbon).

The original course pie charts `organic-chemistry-pie.drawn.svg` and
`reaction-magic-pie.drawn.svg` formerly occupied 03C:38.1 and 03C:39.1. Pages 9-10 of
the archived 2024 carbon lecture supplied the hexagon and reaction jokes. The new sketches
carry those jokes into the line-angle exercise with independently drawn artwork.

## Live objective checks 03C

On physical slides 4-8, students count carbon bonds and use three C5H12 cards to distinguish a
chain and two branching patterns. Slide 12 revisits the unbranched card with a notebook claim
that ring closure keeps all 12 H. Students sketch or type the new bond and formula for 45 seconds,
compare H counts for 30 seconds, then spend 30 seconds revising from the reveal. The two end carbons
gain a carbon neighbor and each gives up one H in the sketch. Counting four bonds at every carbon
gives C5H10. This replaces the former skeleton overview and uses the four-bond rule and the
cyclopentane example from OpenStax, *Biology 2e* (2018), Section 2.3, Figure 2.23.

On 03C23 students retrieve seven names and seven properties from condensed structures and the
assigned reading before the key on 03C24. They write for 90 seconds, compare a tricky name and
property for 45 seconds, then revise an entry or mark structural evidence for 45 seconds. The key
uses the carbonyl and carboxyl cards to diagnose naming only part of a larger group. This replaces
the two table lectures and the separate carboxyl question. The BPQ and follow-up molecule examples
remain after the key. OpenStax, *Biology 2e* (2018), Section 2.3, "Functional Groups," and Figure
2.27 support the seven group patterns and chemical properties. Section 3.4, Figure 3.25 gives a
cysteine disulfide example. The slide 24 key connects phosphate charge to loss of H+. Slide 23
shows the protonated pattern and the BPQ on slide 25 shows a charged form.

The local OpenStax copies are `biol301/old/OpenStax/biology-2e/2-3-carbon.docx` and
`3-4-proteins.docx` in the same directory. The response sequence follows Barkley and Major
(2018), Chapter 2, "Asking Students Questions." The prompt before the visible key uses the
short retrieval routine in James M. Lang, *Small Teaching*, 2nd ed. (2021), Chapter 1,
"Retrieving," under "Opening Questions."

Physical slides 29-30 locate and trace ATP's terminal phosphate. On slide 30,
students trace the marked phosphate in hydrolysis, predict the product of transfer
to glucose, and explain the net free-energy drop. They commit individually for
30 seconds, compare or check solo for 30 seconds, then revise after the reveal.
In 04B, students use the same tracing strategy to follow H and OH from water to
the new ends of a cut polymer.

Geoffrey M. Cooper and Robert E. Hausman, *The Cell: A Molecular Approach*, 4th ed.
(2007), Chapter 3, "Free Energy and ATP" and "The Generation of ATP from Glucose,"
pp. 83-85, verified in `biol301/old/cell_biology/The_Cell_A_Molecular_Approach-2007.md`.
The free-energy comparison and reaction products follow those sections. Hexokinase
transfers ATP's terminal phosphate directly to glucose in the reaction that forms
ADP and glucose 6-phosphate.

`assets/lect03c-ch04-carbon/two-phosphate-destinations.drawn.svg` is original BIOL
301 course artwork. The two independent reaction rows use the same hexagonal
mark on ATP's terminal phosphate and the free phosphate in the hydrolysis row.
The glucose reaction leaves a blank for the student response.
