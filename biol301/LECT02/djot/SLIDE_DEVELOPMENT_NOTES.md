# Lecture 02 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

OpenStax, *Biology 2e*, senior contributing authors Mary Ann Clark, Jung Choi, and Matthew
Douglas (2018), supplies the chapter context. Elizabeth F. Barkley and Claire Howell Major,
*Interactive Lecturing: A Handbook for College Faculty* (2018), Chapter 2, "Integrating Lectures
and Active Learning," section "Asking Students Questions," describes individual response, peer
discussion, and another response. The commit-discuss-revise tasks below use that structure as a
teaching choice. The exact task and timing are local design decisions.

## [lect02a-2027_biol301_announcements.djot](lect02a-2027_biol301_announcements.djot)

The dated announcements deck remains a course and schedule deck, not chapter instruction.

## [lect02b-ch02-elements.djot](lect02b-ch02-elements.djot)

### Active figure credits and course artwork

OpenStax *Biology 2e* Figures 2.6, 2.7, 2.9, 2.10, and 2.13-2.14 used in the elements deck are CC BY-NC-SA 4.0; the NonCommercial term applies. Figure art is credited on-slide. The new course diagrams (electron and isotope models, atom/bond comparisons, periodic-table and element maps, battery cutaway, and balanced water reaction) are original teaching drawings. Their scientific concepts follow OpenStax and the local 2024 lecture, but neither source is an image credit for those drawings.

| Slide | External image and source | License and change |
| --- | --- | --- |
| 8 | [Fresh sodium metal](https://commons.wikimedia.org/wiki/File:Fresh_sodium_metal.jpg), Pan w zo&#x0142;tym kapeluszu; [chlorine sphere](https://commons.wikimedia.org/wiki/File:Chlorine_sphere.jpg), W. Oelen; [sodium chloride crystals](https://commons.wikimedia.org/wiki/File:Sodium_chloride_crystals.jpg), Stanislav.nevyhosteny | CC BY-SA 4.0; CC BY-SA 3.0; CC BY-SA 4.0. Separate material/product photographs; labels identify left-to-right roles. |
| 22 | [Audi e-tron 55 quattro IAA 2019 JM 0496](https://commons.wikimedia.org/wiki/File:Audi_e-tron_55_quattro_IAA_2019_JM_0496.jpg), Johannes Maximilian | CC BY-SA 4.0. Vehicle-context photo; battery cutaway on the following slide is original course art. |
| 35, 38 | Gutschmayer et al., [healthy-control PET/CT, Figure 6](https://www.nature.com/articles/s41597-025-05997-3); Dean Calma / IAEA Imagebank, [liquid scintillation counter](https://commons.wikimedia.org/wiki/File:Radiation_and_the_International_Atomic_Energy_Agency_(ISEA)_-_liquid_scintillation_counter_(02910242)_(53639618271).jpg) | CC BY 4.0; CC BY 2.0. Research scan and instrument QA photo. |
| 71, 73 | [Crystals of NaCl](https://commons.wikimedia.org/wiki/File:Crystals_of_NaCl.jpg), Alessandro e Damiano; [sodium chloride crystals](https://commons.wikimedia.org/wiki/File:Sodium_chloride_crystals.jpg), Stanislav.nevyhosteny | CC BY 4.0; CC BY-SA 4.0. Photos show crystals, not a lattice; the separate lattice is an original course diagram. |
| 81-83 | [Gecko footpads](https://commons.wikimedia.org/wiki/File:Gecko_footpads.jpg), Montrealais; [Gecko on My Window 1](https://commons.wikimedia.org/wiki/File:Gecko_on_My_Window_1_%2817729541%29.jpg), Steve Evans; [Gecko foot on glass](https://commons.wikimedia.org/wiki/File:Gecko_foot_on_glass.JPG), Bjørn Christian Tørrissen | CC BY 3.0; CC BY 2.0; CC BY-SA 3.0. Footpad, clinging, and toe-pad close-up photos. |

Coverage follows OpenStax 2.1, "Atoms, Isotopes, Ions, and Molecules: The Building Blocks":
elements and compounds, atomic and subatomic structure, isotopes and tracers, electron shells,
major elements, bonding, molecular shape, and reactions. The final roadmap previews 2.1-2.3.
water and carbon are developed in the next decks.

"Within One Molecule or Between Particles?" gives students 90 seconds to classify four attractions,
60 seconds to compare with a partner, and 30 seconds to revise before separate feedback. The
adapted BPQ match is `problems/matching_sets/biochemistry/bond_types.yml`. It distinguishes an
intramolecular O-H covalent bond, C-C covalent bond, Na+/Cl- ionic attraction, and an intermolecular
O-H...O hydrogen bond.

The local 2024 BIOL 301 presentation `lect02b-ch02-elements.pdf` provides teaching-sequence
context for the electron-shell and valence material (pages 26-27 and 41), tracer instruction
(page 37), hydrogen bonding (pages 55-57), ionic transfer and lattice examples (pages 68-70 and
76), molecular representations and receptor examples (pages 65 and 85-87), and the water reaction
(page 93). These page references document concept history; they do not establish the source or
rights of artwork currently placed in the Djot deck.

Slides 27 and 42 now use wide, full-size electron-shell visuals. Slide 27's original
`electron-shells-first-18.drawn.svg` names H through Ar, shows neutral-atom electrons as high-contrast
dots on concentric shells, and gives inner-to-outer counts. Its shell model and configurations
follow OpenStax *Biology 2e*, Section 2.1, "Electron Shells and the Bohr Model" (PDF pp. 39-40);
the earlier BIOL 301 lecture pp. 26-27 corroborate the teaching sequence. Slide 42 uses unmodified
OpenStax Figure 2.7 from
`biol301/old/OpenStax/biology-2e/2-1-atoms-isotopes-ions-and-molecules-the-building-blocks.docx`,
member `word/media/rId79.so` (relationship `rId79`; SHA-256
`342c1772e301ce5fc66436430254faf63cbfda3782ff2e8183f6ba942ecb70df`). Figure 2.7 illustrates
selected atoms in Groups 1, 14, 17, and 18 across Periods 1-3. Its credit appears on the slide.
The preserved oxygen/sulfur statement is separate from the illustrated atoms: neither O nor S is
shown; both have six valence electrons. The right-hand bullets distinguish group columns, period
rows, occupied shell count, and helium's full two-electron first shell. Slide 27's speaker notes
state that carbon and silicon both have four outer electrons, in the second and third shells,
respectively.
The [DOE battery overview](https://www.energy.gov/science/doe-explainsbatteries) supports electron
flow in the external circuit and ion movement inside a battery. The iron item uses the NIH Office
of Dietary Supplements'
[Iron: Health Professional Fact Sheet](https://ods.od.nih.gov/factsheets/Iron-HealthProfessional/)
for heme/nonheme terminology. The iron choices classify sources and do not make treatment
recommendations. Existing questions and reveals remain in sequence.

Pages 36-38 of the 2024 BIOL 301 presentation support the tracer sequence. Slide 37 uses the original workflow schematic `assets/lect02b-ch02-elements/tracer-lab-workflow.drawn.svg`; slide 38 uses the Dean Calma / IAEA Imagebank instrument photo under CC BY 2.0; and slide 39 uses `assets/lect02b-ch02-elements/ctx02b39-count-signal.drawn.svg`. The latter is an original illustrative model, not measured data. Its signal is a proxy for labeled material associated with newly made DNA, not a direct count of DNA molecules or cells.

### Active figure credits and course artwork

The current water deck uses OpenStax Figures 2.13-2.18 under CC BY-NC-SA 4.0, with the NonCommercial term applying and source figures credited on-slide. The exact creators named by figure captions are retained where supplied. Bhella's cryo-EM images (slide 43) are from Figure 1b and 1e, [*Biophysical Reviews* 11:515-519 (2019)](https://doi.org/10.1007/s12551-019-00571-w), CC BY 4.0; the first is identified as cubic ice, while the second is a near-focus field whose vitreous-phase reading is contextual. The lysozyme surface rendering uses deposited RCSB PDB 1LYZ coordinates ([entry](https://www.rcsb.org/structure/1LYZ)). The Servier beakers on slide 77 are adapted from the [Bioicons Servier Medical Art collection](https://bioicons.com/), CC BY 3.0.
## [lect02c-ch03-water.djot](lect02c-ch03-water.djot)

Coverage follows OpenStax 2.2, "Water": polarity and hydrogen bonding, solvent behavior,
cohesion and adhesion, temperature moderation, evaporative cooling, ice density, solutions,
acids, bases, pH, and buffers. The ending roadmap also names Sections 2.1 and 2.3. This lecture
does not develop those topics in detail.

"Which Bond Is It?" gives 60 seconds for an individual response, 60 seconds for partner discussion,
and 30 seconds for revision before adjacent feedback. It uses the assigned match in
`problems/matching_sets/biochemistry/bond_types.yml`. No pH-ratio BPQ was assigned or used.
The later pH error-analysis prompt gives 90 seconds for an individual correction and fold
comparison, 90 seconds for partner discussion, and 30 seconds to revise before adjacent feedback.
pH is stated as the negative base-10 logarithm of hydrogen-ion concentration in mol/L.

The archived Spring 2024 source `biol301/old/Current-Unit_1-Spring_2024/lect02c-ch03-water.pdf`
provides concept and sequence context for plant water transport and conducting cells (pages 21
and 24), polarity (page 51), ionization (page 67), solutions (page 73), pH (page 75), and buffering
(page 80). The current plant-water transport and cell-type drawings are original schematics on
slides 23 and 26: `assets/lect02c-ch03-water/xylem-transport-original.drawn.svg` and
`assets/lect02c-ch03-water/xylem-cell-types-original.drawn.svg`. Each SVG description identifies it as an original schematic.

The NaCl explanation now describes water-ion orientation as ion-dipole attraction, not hydrogen
bonding. The water-solvent description says versatile rather than universal. Temperature units,
ice captions, and pH equations were made explicit while keeping the source examples and answer
sequence. The existing pH 6 item and reveal remain. Slide 79 uses the original course drawing
`assets/lect02c-ch03-water/ph-ion-balance.drawn.svg`: the pH scale runs from 0 to 14, acidic
solutions have more H+ than OH-, the concentrations are equal at pH 7 and 25 C, and basic
solutions have more OH- than H+. The caption asks students to interpret relative abundance as
pH increases; OpenStax Section 2.2 is concept context, not an image source.

The Hydration Shell slide now limits salt dissolution to saturation: excess solid salt can remain
while dissolved Na^+^ and Cl^-^ ions have hydration shells. Its polar-solute and protein claims
are qualified, and speaker notes ask whether salt can remain despite hydrated ions.

For the 02C water-property revisions, the local source is OpenStax *Biology 2e*, Section 2.2, [Water](https://openstax.org/books/biology-2e/pages/2-2-water). The [USGS Water Science School](https://www.usgs.gov/water-science-school/science/water-density) supports the freshwater density statement, and [OpenStax *College Physics 2e*, Section 14.3](https://openstax.org/books/college-physics-2e/pages/14-3-phase-change-and-latent-heat) supports the approximate latent heat of vaporization near 100&#176;C. The pond prompt and solvent-claim discussion are teaching prompts grounded in those water-property descriptions.

The oil/water prediction, hydrophobic-association comparison, and biomolecule-polarity examples use concept context from the archived Spring 2024 source, `biol301/old/Current-Unit_1-Spring_2024/lect02c-ch03-water.pdf`, pages 59-63. Page 59 shows oil and water; pages 60-62 compare separated and associated nonpolar molecules with water counts; page 63 identifies polar glucose and glycerol, nonpolar wax, and amphipathic phosphatidylcholine with its polar head and nonpolar tails. Slides 62-63 use the original schematic `assets/lect02c-ch03-water/nonpolar-contacts.drawn.svg`. Its SVG description specifies the water-marker counts; the dots are schematic, not fixed real-water positions. The explanatory text describes reduced exposed nonpolar surface and potentially less constrained water, not stable rigid cages or water loss.

Slide 58 uses the original scale-model drawing `assets/lect02c-ch03-water/mars-ice-comparison-model.drawn.svg`, whose embedded description says it is a diagram rather than NASA imagery. Its reported 6 m crater, 35 m image field, observation dates, and qualitative decrease in bright exposed ice are sourced to NASA/JPL-Caltech/University of Arizona PIA12217, [Underground Ice on Mars Exposed by Impact Cratering](https://science.nasa.gov/photojournal/underground-ice-on-mars-exposed-by-impact-cratering/). No NASA image license or authorship is claimed for the course drawing. The exoplanet context links to NASA's [6,000 confirmed exoplanets announcement](https://www.nasa.gov/universe/exoplanets/nasas-tally-of-planets-outside-our-solar-system-reaches-6000/) and the [Webb WASP-96 b observation](https://science.nasa.gov/missions/webb/nasas-webb-reveals-steamy-atmosphere-of-distant-planet-in-detail/). NASA announced 6,000 confirmed exoplanets in September 2025; Kepler led the first detailed census. The January 2024 tally of 5,569 confirmed planets is retained as a dated historical figure only. Water ice at the Martian crater and water vapor in WASP-96 b's atmosphere do not establish life or liquid water on Mars.
