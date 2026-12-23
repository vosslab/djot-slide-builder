# Lecture 14 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

OpenStax passages below are by Mary Ann Clark, Jung Choi, and Matthew Douglas (2018), *Biology
2e*. Barkley and Major (2018), *Interactive Lecturing: A Handbook for College Faculty*, section
"Asking Students Questions," grounds individual commitment, peer explanation, and revision as
design rationale. It does not evaluate these activities.

## [lect14b-photo4-electron_flow.djot](lect14b-photo4-electron_flow.djot)

Section 8.2, "The Light-Dependent Reactions of Photosynthesis," supports PS II water splitting,
PS I, and carrier flow. It does not cover this deck's cyclic-flow product comparison in full.
The BPQ match list has no close ready-to-use photosynthesis item. None was used.

"Commit to a prediction" takes 45 seconds individually, 60 seconds in pairs, and 30 seconds to
revise or defend. Its PS I electron-loop scenario asks which products the route can sustain.
Adjacent feedback identifies ATP only because cyclic flow supports a proton gradient but bypasses
water splitting and NADP+ reduction. This differs from the retained oxygen-source question.
"14B - What route fits these products?" and its worked answer are in
[UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md) and
[UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md). Its individual, comparison, and revision stages
total 4 minutes.

The sequence preserves every slide and original image position. Five vector schematics replace the
electron-flow art at the existing positions: PS II water oxidation, carrier relay, PS I re-excitation,
complete linear flow, and cyclic return. The later linear panel adds Fd, NADP+ reductase, and NADPH.
No ATP is drawn at the cytochrome complex. Cyclic flow shows only PSI, its acceptor, Fd, and the
return through Pq, cytochrome complex, and Pc. It omits water oxidation and NADP+ reduction. Each
SVG is a schematic flow, not a physical map or quantitative energy scale. Electron-flow captions
now state that water supplies replacement electrons to P680 and releases O~2~; the linear-flow
caption follows electrons through the second light excitation and Fd to stromal NADP+ reductase.
Water oxidation text also identifies H^+^ release to the lumen. Pq (plastoquinone), Pc
(plastocyanin), and Fd (ferredoxin) are expanded at first visible use. The cyclic-flow text links
carrier recycling to ATP production and the H^+^ gradient, while the instructor note limits the
fermentation analogy to carrier recycling: photosynthetic electron carriers and gradient-driven ATP
synthesis differ from fermentation's NAD+ recycling and glycolytic ATP production.

The water explanation now says oxidation of water supplies replacement electrons to P680+;
electrons do not come from hydrogen atoms as donors. The panels are schematic and avoid claims
about detailed stoichiometry. Section 8.2 of local OpenStax *Biology 2e* supports water as the
electron source, the PS II-to-PS I carrier sequence, proton movement by the cytochrome complex,
PS I re-excitation, and NADP+ reduction. Pages 4, 6, 8, 11, and 17 of the original Spring 2024
PDF were checked for figure positions and teaching order. The replaced archive images remain on
disk with their printed Pearson credits; the new diagrams do not reuse their artwork. Original
images outside these five placements, including image_004 and image_006-007, remain in order.
No OpenStax figure was borrowed. The P700 and PSII multiple-choice items were shortened while
preserving answer letters and concepts. Source PDF pages 3-18 support the retained sequence.

## [lect14c-photo5-chemiosmosis.djot](lect14c-photo5-chemiosmosis.djot)

Sections 7.4, "Oxidative Phosphorylation," and 8.2, "The Light-Dependent Reactions of
Photosynthesis," support contrasting proton routes and ATP synthase compartments.
"Infer The Proton Route Backward" asks students to draw both routes from ATP locations, label
the high-proton compartment, check with a peer, and revise (45, 60, and 30 seconds). The next
slide gives the two routes. The standalone "14C - How does a proton leak reduce ATP?" case and
its worked answer are in [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md) and
[UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md). The nearby BPQ is respiration-focused and
unsuitable.

Original images 001-006 remain in order. New `fig-10-16-chemiosmosis.image.svg` recovers the
instructor figure from 2024 PDF page 5 and retains its printed 2008 Pearson credit. OpenStax
Fig. 8.17 replaces source Fig. 10-17 at its original position. Its slide credit names A. Rao,
K. Ryan, and S. Fletcher, and OpenStax *Biology 2e*, CC BY-NC-SA 4.0. Native numbered text
restores the legacy three-step explanation because Fig. 8.17 has no numbered markers. Source
pages 5-9 support the table and retained figures.

## [lect14d-photo6-dark_reactions.djot](lect14d-photo6-dark_reactions.djot)

Section 8.3, "Using Light Energy to Make Organic Molecules," supports fixation, reduction, and
regeneration. The local OpenStax passage was checked for carbon accounting and cycle stages.

Three original vector panels replace the imported art at the existing left-panel positions on
slides 12, 14, and 15. Their original assets are retained and now use the `.drawn.svg` suffix:
`calvin-fixation.drawn.svg` isolates one event (5 C RuBP + 1 C CO2 -> a
short-lived 6 C intermediate -> two 3 C 3-PGA); the slide's native text retains the three-turn
scale. `calvin-reduction.drawn.svg` shows six 3-PGA becoming six G3P with 6 ATP and 6 NADPH,
yielding 6 ADP and 6 NADP+, then distinguishes the one net G3P exported from the five retained.
`calvin-regeneration.drawn.svg` counts five retained 3-C G3P (15 C) regrouped as three 5-C RuBP
(15 C) with 3 ATP becoming 3 ADP. Beads count carbon atoms within each displayed molecule;
aggregate arrows do not claim atom-by-atom trajectories. The mechanism, labels, and layout are
new vector work rather than traced or copied archive artwork. The 2024 archive PDF,
`biol301/old/Current-Unit_2-Spring_2024/lect14d-photo6-dark_reactions.pdf`, pages 11, 13, and
14, was consulted to check the teaching sequence and figure scale. Its visible © 2008 Pearson
footer remains a credit to the archive artwork and is not attributed to these new panels. No
license or artwork origin is asserted for the archive figures. No borrowed art appears in the
new panels.

Slide 25 replaces the former unlabeled chloroplast overview with the unmodified OpenStax Figure
8.7 image from `8-1-overview-of-photosynthesis.docx`, `word/media/rId65.so` (SHA-256
`287fdce8a789d3ff19b55eb082feac4710f45b341c24491d6ffc69609f92cdc6`). The visible credit names
Rao, Ryan, Fletcher, Hawkins, and Tag of Texas A&M and OpenStax *Biology 2e*, CC BY-NC-SA 4.0.
Native slide text links light-reaction inputs and products to Calvin-cycle location and inputs.
The source diagram labels its exported compound generically as sugar; adjacent native text
specifies one net G3P as product after three turns.

Slide 26 reuses `assets/lect14b-photo4-electron_flow/electron-linear.drawn.svg`, retaining the
four numbered electron-flow facts. Slides 27 and 28 replace their image_015.jpg references with
matched original vector loop diagrams: a blank five-label diagram for student annotation, then
its labeled carbon-balance answer. The original image_015.jpg remains on disk. Slide 27 asks
students to draw the loop and label 3 RuBP (5 C each), 3 CO2, and 6 G3P (3 C each) after fixation
and reduction, with one G3P exported and five retained. Allow 60 seconds to write, 45 to compare,
and 30 to revise. Slide 28 gives feedback: one G3P (3 C) leaves; five G3P (15 C) rebuild three
RuBP (15 C), using 3 ATP. Slide 29 retains the existing full-map `calvin_cycle_carbon_balance.svg`,
recovered from source PDF page 27. Its redundant caption is replaced by a transfer question about
reduction. Speaker notes explain that six three-carbon 3-PGA become six three-carbon G3P using
ATP and NADPH, and preserve the 18-C total before branching. The printed Pearson credit remains
and its old textbook ID is removed. All legacy raster image files and original slide dates stay
in place.

The separate "14D - Balance a Calvin-cycle carbon budget" practice case gives the one-batch
carbon and energy values, then asks students to scale the carbon ledger to four batches and
check a hypothetical supply of 34 ATP and 24 NADPH against the 36 ATP and 24 NADPH required.
Students determine how many complete batches the supply supports: three, with 7 ATP and 6 NADPH
left. Allow 3 minutes for the ledger and budget check, 2 for comparison, and 1 for revision or
defense. The case and worked answer are in [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md) and
[UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md).

## [lect14e-photo7-c3_c4_plants.djot](lect14e-photo7-c3_c4_plants.djot)

Section 8.3 supports the Calvin-cycle overview and CAM night carbon capture and daytime use.
It does not detail C3/C4 pathways or photorespiration, or verify the legacy 50% photorespiration
estimate. Those topics remain supplemental. The activity uses conditional predictions and makes
no universal yield ranking. No close, ready-to-use photosynthesis BPQ match was found.

"Choose a Strategy for Each Garden Plot" takes 60 seconds for individual written commitment
and 90 seconds for partner comparison, followed by revision or defense. Adjacent "Worked
Prediction" feedback preserves conditional reasoning about water and temperature rather than
implying a universal C3/C4 yield ranking. Barkley and Major's question sequence grounds
individual commitment, discussion, and revision.

Original assets and placements remain in order, including repeated `image_001.png` and
`image_003_recovered.png`. Recovered `image_004_recovered.svg`, `image_005_recovered.svg`, and
`image_007_recovered.svg` restore diagrams from source PDF pages 11, 14, and 16. Their archive
IDs are 10.21, 10.22a, and 10.23c. Figure 10.23c's Campbell references and ID were removed from
live art. Labels 7-11 and artwork remain. No blanket rights claim is made. Pages 2-6, 8-11, and
13-17 support the retained sequence and repairs. The source figure carries no verified reuse
terms in the local record. No blanket rights claim is made.

Slide 19's comparison is restored as a native two-column table from source PDF page 15. The
imported `image_006.jpg` contained only blank colored boxes and is retained unused; its footer
reads "© 2014 Pearson Education, Inc." The visible slide credit preserves that year. The table
retains the source's locations, reactants and products, including ATP/NADPH transfer to the Calvin
cycle and return of ADP, phosphate, and NADP^+^ to the light reactions.
