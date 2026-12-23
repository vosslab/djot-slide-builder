# Lecture 10 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## [lect10b-energy.djot](lect10b-energy.djot)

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
  the old-view sheets confirm original sequence, diagrams, labels, and credits. The source
  deck's 31 figure placements and five
  question/reveal pairs remain ordered. The current Djot has 30 descriptive image references;
  that count includes revised ATP/reaction artwork and is not a before/after count of the archived
  deck's figure descriptions. The two original residue drawings,
  `assets/lect10b-energy/polymer-join.drawn.svg` and
  `assets/lect10b-energy/polymer-split.drawn.svg`, are original lecture artwork, not sourced
  figures. Labels on the energy diagrams and ATP-coupling figures
  were restored as editable text beside retained art. Two single-figure SVGs restore labels
  from PDF pages 37-38, `assets/lect10b-energy/free_energy_system.svg` and
  `assets/lect10b-energy/energy_change_examples.svg`. ATP hydrolysis now uses the labeled
  OpenStax Biology 2e Figure 6.13 image from the archived section 6.4 DOCX media; its bytes
  match the local figure index SHA-256
  `fd03f4a0d3bdfcf1da066ad7e85359e1d357731b70baf8a628775379cd5db69c`.
  The adapted Pearson glutamine-coupling figure and transport/mechanical work figure are
  single-figure SVG crops from source PDF pages 59 and 61, with their labels and visible
  copyright retained. Native slide text preserves the +3.4, -7.3, and -3.9 kcal/mol accounting
  and connects it to the glutamine example. The hydrolysis explanation clarifies that net
  reaction energy, not bond cleavage alone, accounts for release. Slides 59-60 retain the
  polymer question and answer; slide 66 and the chapter sequence remain in place. The cover maps
  to OpenStax Chapter 6.
- Thermodynamics - Slides 33-34 state the Gibbs relationship at fixed temperature and pressure,
  identify enthalpy as &#8710;H, and retain T in Kelvin. Slide 37 distinguishes a closed system's
  minimum G at equilibrium from a reaction's &#8710;G = 0; its prediction notes that forward and
  reverse reactions continue at equal rates.
- Transfer - [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md) and
  [UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md) contain the 10B case and key.

### Reaction-coordinate diagrams (slides 41 and 47)

- Replaced `assets/lect10b-energy/image_017.jpg` with
  `assets/lect10b-energy/exergonic.drawn.svg` and
  `assets/lect10b-energy/image_019.jpg` with
  `assets/lect10b-energy/endergonic.drawn.svg`; the original image files remain in
  place. Both new figures are original SVG drawings made for these slides. OpenStax
  *Biology 2e*, Section 6.2, Figure 6.9 informed the background reaction-coordinate
  concept only; the figures are not copied from it. Reaction progress is shown on the
  horizontal axis, not time. No numerical values or reaction mechanism are implied.
- The matched plots use the same axes, path style, text size, and scale. Each labels
  free energy (G), reaction progress, reactants, products, the activation-energy rise
  from reactants to the peak, and the endpoint free-energy change with its sign. The
  exergonic products finish below reactants (&#8710;G < 0); endergonic products finish
  above reactants (&#8710;G > 0). The plots use line shape, arrows, words, and signs so
  color is not needed to interpret them. Their captions ask students to distinguish
  net direction from the activation barrier; speaker notes give the axis and answer
  key for both.

