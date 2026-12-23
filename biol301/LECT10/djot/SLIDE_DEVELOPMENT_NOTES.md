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
  the old-view sheets confirm the original sequence, diagrams, labels, and credits. The source
  deck's 31 figure placements and five question/reveal pairs remain ordered. The current Djot has
  30 descriptive image references; that count includes revised ATP/reaction artwork and is not a
  before/after count of the archived deck's figure descriptions. The two residue drawings,
  `assets/lect10b-energy/polymer-join.drawn.svg` and
  `assets/lect10b-energy/polymer-split.drawn.svg`, are original lecture artwork, not sourced
  figures. The free-energy-system and energy-examples figures are active original course diagrams
  at `assets/lect10b-energy/free-energy-system.drawn.svg` and
  `assets/lect10b-energy/free-energy-examples.drawn.svg`; they replace older Pearson figures whose
  SVG source files remain inactive in the assets folder. The adapted glutamine-coupling and
  transport/mechanical-work figures are also replaced by active original course diagrams,
  `atp_coupling.drawn.svg` and `cellular_work.drawn.svg`; the older Pearson SVGs are inactive.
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

Current Djot uses 30 placements across 28 unique assets. Source slide groups are 4-11, 15, 18, 22-23, 27-29, 38-43, 47-48, 53-55, 59-61, 63, and 65-66. The figures in these groups are original course diagrams by Neil R. Voss, except for the identified textbook image below. The original diagrams are not copied OpenStax figures; the OpenStax sections are conceptual reading sources. Course-drawn topics include energy definition and pathways, metabolism, polymer dehydration/hydrolysis, diver/bear/sled/coaster examples, entropy and living order, free-energy examples, reaction-coordinate plots, respiration/photosynthesis, water reservoirs, ATP structure and coupling, cellular work, and energy cycles. Repeated uses of an asset share one provenance record. The original polymer drawings remain course artwork.

- Source slide 65: `openstax-atp-figure-6-13.jpg`, the OpenStax Biology 2e Figure 6.13 image, extracted from the local section 6.4 DOCX. SHA-256 `fd03f4a0d3bdfcf1da066ad7e85359e1d357731b70baf8a628775379cd5db69c` matches `_temp/biol301_refresh/book-contact/figure_index.tsv`. Direct source: [OpenStax Biology 2e, section 6.4](https://openstax.org/books/biology-2e/pages/6-4-atp-adenosine-triphosphate). The source index reports no separate art credit in the supplied caption. It is an exact-byte textbook image; no image alteration is recorded beyond placement scaling. The credit identifies OpenStax and CC BY-NC-SA 4.0, including NonCommercial, and access at openstax.org.
- Original course illustrations were informed by assigned OpenStax sections [6.1](https://openstax.org/books/biology-2e/pages/6-1-energy-and-metabolism), [6.2](https://openstax.org/books/biology-2e/pages/6-2-potential-kinetic-free-and-activation-energy), [6.3](https://openstax.org/books/biology-2e/pages/6-3-the-laws-of-thermodynamics), and [6.4](https://openstax.org/books/biology-2e/pages/6-4-atp-adenosine-triphosphate). Those links support concepts and do not imply the drawings reproduce OpenStax artwork.
- Two reaction-coordinate SVGs on source slides 41 and 47 are original course drawings. OpenStax Biology 2e section 6.2, Figure 6.9 informed the reaction-coordinate concept only; neither SVG copies that figure. Reaction progress is the horizontal axis, not time; no numerical values or reaction mechanism are implied. Matching plots use shared axes and labels, and distinguish activation energy from signed endpoint free-energy change.

Historical Pearson crops and labels removed from a replacement are not active art and are not assigned the replacement's source or rights. No separate credit or license is inferred for original course diagrams.
