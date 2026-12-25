# Lecture 10 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## December 24, 2026 course artwork

The BIOL 301 course team drew both ATP teaching models. The cited readings support mechanisms.
Ion marks and the slide's thermodynamic values are illustrative.

- **10B:18.1** uses `atp-pump-ion-transfer.drawn.svg`. Find where ATP acts and follow one
  ringed ion from lower to higher concentration as the carrier changes shape. The released
  ADP and pump-bound phosphate remain on the ATP side. The 09C pump sequence gives the
  mechanism context. The 10B:19 feedback covers pump reset and compares separate ATPase action.
- **10B:20.1** uses `atp-energy-and-matter.drawn.svg`. Follow energy from food breakdown to
  cellular work and out as heat. A parallel route tracks ATP to hydrolysis and returns ADP
  and inorganic phosphate to ATP synthesis.
  [OpenStax, *Biology 2e*, section 6.3](https://openstax.org/books/biology-2e/pages/6-3-the-laws-of-thermodynamics),
  [section 6.4](https://openstax.org/books/biology-2e/pages/6-4-atp-adenosine-triphosphate).

The earlier course drawings `cellular_work.drawn.svg` and `energy_cycle.drawn.svg` preserve the
former 10B:18.1 and 10B:20.1 placements. Spring 2024 pp. 61-62 document the earlier sequence.
The adjacent glutamine coupling drawing `atp_coupling.drawn.svg` remains in use at 10B:17.1.

## [lect10b-energy.djot](lect10b-energy.djot)

### December 2026 fresh course pass

- Live checks on 10B10–11 use the existing bear and pathway illustrations. On 10B10 students
  apply both laws to one muscle cell in a two-minute energy and entropy balance. The 12 and 4
  energy units are model values. OpenStax *Biology 2e*, section 6.3, under “The First Law of
  Thermodynamics” and “The Second Law of Thermodynamics,” supplies the system and surroundings
  reasoning. On 10B11 students classify elastic potential energy and kinetic energy in a pod
  and seed, then classify oil breakdown and cellulose assembly. The 90-second check uses
  molecular change as evidence. OpenStax sections 6.1 and 6.2, under “Anabolic and Catabolic
  Pathways” and “Energy Types,” support the labels. The checks take the place
  of the bear energy and pathway example walkthroughs.
- The live sequence starts with matching endpoints and different activation barriers.
  The new course-original, directly authored SVG `assets/lect10b-energy/same-endpoints.drawn.svg`
  uses qualitative profiles. Chief evidence for the yeast example is [Wolfenden and Yuan
  (2008), Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2664835/). The 440-year
  uncatalyzed sucrose half-life at 25 °C is an extrapolated estimate, not a figure
  measurement or a graph used in the slide. The profiles use no copied artwork.
- The new original course illustration `assets/lect10b-energy/energy-recoil.drawn.svg`
  depicts fall, compression, and lower rebound. Both arcs represent energy transfers.
  No external artwork or data are used. The system discussion accounts for motion,
  elastic and gravitational energy, thermal energy, and transfers across the boundary.
  Both figures were drawn directly in their SVG files for this course. No separate creator
  byline or license is assigned.
- The 90-second individual classification and 90-second peer comparison are preserved
  from the BPQ-adapted exercise. The new model sodium-potassium pump uses one ATP per
  cycle and an illustrative +5.0 kcal/mol transport cost. Its linked protein mechanism
  follows [OpenStax, section 7.1](https://openstax.org/books/biology-2e/pages/7-1-energy-in-living-systems)
  and the six-step pump in 09C. The course art in "Could ATP Power An Ion Pump?"
  summarizes generic transport and mechanical work. It represents no measured pump cost.
- The ATP structure image remains unchanged in "ATP Has Two Jobs." Its live source is
  Section 6.4, Figure 6.13, with no separate creator in the figure caption. Attribution
  includes CC BY-NC-SA 4.0 and links to the free book. Full OpenStax attribution:
  Access for free at https://openstax.org/books/biology-2e/pages/1-introduction.

### Pre-redesign reference and provenance

The slide numbers below refer to the pre-redesign source. Diagram provenance continues
to apply to the named assets where they are used in the new sequence.

- Reading - OpenStax *Biology 2e*, Section 6.1 "Energy and Metabolism", Section 6.2
  "Potential, Kinetic, Free, and Activation Energy", Section 6.3 "The Laws of Thermodynamics",
  and Section 6.4 "ATP: Adenosine Triphosphate." Clark, Choi, and Douglas (2018, local 2026
  edition).
  Section 6.2 distinguishes spontaneous net direction from reaction rate. Section 6.4 gives
  ATP hydrolysis as -7.3 kcal/mol under standard conditions and about -14 kcal/mol in a cell.
  Sections 6.4 and 7.1 also ground the coupling examples. OpenStax Section 3.1, "Synthesis of
  Biological Macromolecules," supports the dehydration-synthesis and hydrolysis recap: dehydration
  releases water as monomers link, while hydrolysis adds water across a bond. Section 3.1 is used
  as a recap source; the chapter cover and assigned reading list remain unchanged. Slides 10-11
  trace those atoms in a four-residue example and state energy changes for the overall pathways,
  distinguishing bond formation and breakage. These are book sections, not page numbers inferred
  from extracted text.
- Teaching rationale - Barkley and Major (2018), *Interactive Lecturing*, Chapter 2,
  "Integrating Lectures and Active Learning," subsection "Asking Students Questions." Individual
  response, peer talk, and a second response support the 90-second commitment, 90-second pair
  discussion, and marked revision.
- BPQ match - `problems/matching_sets/biochemistry/energy_terms.yml`. The activity adapts
  energy-releasing versus energy-requiring classification to respiration and ATP coupling.
- Activity - "Commit: Classify The Net Energy Change" gives students 90 seconds to classify
  cellular respiration, glutamine synthesis, and ATP-coupled glutamine synthesis and state
  whether negative Delta G guarantees speed. They record and circle the first response, discuss
  for 90 seconds, then mark one revision. Adjacent "Feedback: Direction and Rate" explains
  the three Delta G results and that activation energy still affects rate.
- Evidence and decisions - `biol301/old/Current-Unit_2-Spring_2024/lect10b-energy.pdf` and
  the old-view sheets confirm the original sequence, diagrams, labels, and credits. The source
  deck's 31 figure placements and five question/reveal pairs remain ordered. The current Djot has
  30 descriptive image references; that count includes revised ATP/reaction artwork and is not a
  before/after count of the archived deck's figure descriptions. The two residue drawings,
  `assets/lect10b-energy/polymer-join.drawn.svg` and
  `assets/lect10b-energy/polymer-split.drawn.svg`, are original lecture artwork, not sourced
  figures. The free-energy-system and energy-examples figures are active original course diagrams
  at `assets/lect10b-energy/free-energy-system.drawn.svg` and
  `assets/lect10b-energy/free-energy-examples.drawn.svg`; they replace older Pearson figures whose
  SVG source files remain inactive in the assets folder. The earlier refresh replaced two
  Pearson figures with the course drawings `atp_coupling.drawn.svg` and
  `cellular_work.drawn.svg`. See the
  [December 24 artwork record](#december-24-2026-course-artwork) for current placements.
  ATP hydrolysis uses the labeled OpenStax Biology 2e Figure 6.13 image from the archived section
  6.4 DOCX media; its bytes match the local figure index SHA-256
  `fd03f4a0d3bdfcf1da066ad7e85359e1d357731b70baf8a628775379cd5db69c`.
  Native slide text preserves the +3.4, -7.3, and -3.9 kcal/mol accounting and connects it to
  the glutamine example. The hydrolysis explanation clarifies that net reaction energy, not bond
  cleavage alone, accounts for release. Slides 59-60 retain the polymer question and answer; slide
  66 and the chapter sequence remain in place. The cover maps to OpenStax Chapter 6.
- Thermodynamics - Slides 33-34 state the Gibbs relationship at fixed temperature and pressure,
  identify enthalpy as &#8710;H, and retain T in Kelvin. Slide 37 distinguishes a closed system's
  minimum G at equilibrium from a reaction's &#8710;G = 0; its prediction notes that forward and
  reverse reactions continue at equal rates.
- Transfer - [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md) and
  [UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md) contain the 10B case and key.

### Active figure provenance by source slide

The earlier source used 30 placements across 28 unique assets. Then-slide groups were 4-11, 15,
18, 22-23, 27-29, 38-43, 47-48, 53-55, 59-61, 63, and 65-66. The refresh records credit Neil R.
Voss for the course illustrations in this sequence and OpenStax for Figure 6.13. Course-drawn
topics include energy definition and pathways, metabolism, polymer dehydration and hydrolysis,
entropy, free energy, reaction-coordinate plots, respiration and photosynthesis, ATP coupling,
and cellular work.

- Source slide 65 now corresponds to 10B:16.1. The OpenStax *Biology 2e* Figure 6.13 image,
  `openstax-atp-figure-6-13.jpg`, also appears on 05C:19.1. Its SHA-256 is
  `fd03f4a0d3bdfcf1da066ad7e85359e1d357731b70baf8a628775379cd5db69c`. The supplied caption has
  no separate artist credit. OpenStax is credited under CC BY-NC-SA 4.0. The file preserves
  the textbook pixels. [OpenStax, *Biology 2e*, section 6.4](https://openstax.org/books/biology-2e/pages/6-4-atp-adenosine-triphosphate).
- Original course illustrations were informed by assigned OpenStax sections [6.1](https://openstax.org/books/biology-2e/pages/6-1-energy-and-metabolism), [6.2](https://openstax.org/books/biology-2e/pages/6-2-potential-kinetic-free-and-activation-energy), [6.3](https://openstax.org/books/biology-2e/pages/6-3-the-laws-of-thermodynamics), and [6.4](https://openstax.org/books/biology-2e/pages/6-4-atp-adenosine-triphosphate). Those links support concepts and do not imply the drawings reproduce OpenStax artwork.
- Two reaction-coordinate SVGs on source slides 41 and 47 are original course drawings. OpenStax Biology 2e section 6.2, Figure 6.9 informed the reaction-coordinate concept only; neither SVG copies that figure. Reaction progress is the horizontal axis, not time; no numerical values or reaction mechanism are implied. Matching plots use shared axes and labels, and distinguish activation energy from signed endpoint free-energy change.

Historical Pearson crops and labels removed from a replacement are not active art and are not assigned the replacement's source or rights. No separate credit or license is inferred for original course diagrams.
