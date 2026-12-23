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

Coverage follows OpenStax 2.1, "Atoms, Isotopes, Ions, and Molecules: The Building Blocks":
elements and compounds, atomic and subatomic structure, isotopes and tracers, electron shells,
major elements, bonding, molecular shape, and reactions. The final roadmap previews 2.1-2.3.
water and carbon are developed in the next decks.

"Within One Molecule or Between Particles?" gives students 90 seconds to classify four attractions,
60 seconds to compare with a partner, and 30 seconds to revise before separate feedback. The
adapted BPQ match is `problems/matching_sets/biochemistry/bond_types.yml`. It distinguishes an
intramolecular O-H covalent bond, C-C covalent bond, Na+/Cl- ionic attraction, and an intermolecular
O-H...O hydrogen bond.

The local source is the 2024 BIOL 301 presentation `lect02b-ch02-elements.pdf`. Pages 26-27
support the rebuilt electron-shell chart and helium tile. Page 37 restores the complete
"Technique 3" tracer instruction. Page 41 supports the valence-shell legend. Pages 55-57 support
recovered hydrogen-atom, electron-sharing, and hydrogen-molecule components. Pages 68-70 and 76
support the sodium/chlorine transfer, salt lattice, and water/ammonia bond distinction. Pages
85-87 support restored labels for water/methane models, endorphin/receptor, and morphine/fentanyl.
New single-component SVGs embed 300 dpi crops of the labeled comparisons from source pages 65, 85, and 86:
molecular representations (bounds 128,10,557,467), water/methane models (43,18,705,431),
and endorphin/morphine receptor fit (152,11,488,471), in source-page points. The crops preserve
the visible formulas, diagrams, legends, leaders, boxes, and receptor panel while removing slide
gradient outside the figures; the three source pages show no separate visible figure credit.
Page 8's retained sodium/chlorine/salt images now have explicit left-to-right labels; page 60's
H-H and O=O examples now explain single versus double bonds and pair each with H2 or O2. Page
93's detached labels are now a balanced reaction (2 H2 + O2 -> 2 H2O), with reactants,
products, H/O atom counts, and a tracking prompt. The new original `water-count.drawn.svg` draws two
H-H molecules and one O=O molecule becoming two bent H2O molecules, with one forward reaction
arrow and every atom labeled. It replaces the old artwork's detached second arrow and unlabeled
atoms. The unchanged legacy `image_056.jpg` remains in the assets directory; it bears the source
credit `© 2011 Pearson Education, Inc.` and is not used by this slide. The new drawing is original
artwork and has no borrowed publisher figure components. The recovered figure components are labeled by content in Djot. Obsolete Campbell identifiers
2.9-1 through 2.9-3 were removed from the hydrogen artwork. Retained course-PDF figures have no
separate visible credit on the cited source pages. At p16, OpenStax Figure 2.2 replaced the
generic `image_005.png` with a labeled helium-atom schematic. The former image remains in the
assets folder. The replacement image data comes from
`biol301/old/OpenStax/biology-2e/2-1-atoms-isotopes-ions-and-molecules-the-building-blocks.docx`,
member `word/media/rId27.so`. The source is OpenStax Biology 2e, section 2.1:
https://openstax.org/books/biology-2e/pages/2-1-atoms-isotopes-ions-and-molecules-the-building-blocks.
The schematic represents two protons and two neutrons in the nucleus and two electrons in an
orbital, not literal particle paths. The printed credit reads "OpenStax, Biology 2e (CC
BY-NC-SA 4.0). Access for free at openstax.org." It does not print the figure number. Slide
18's proton and electron text colors were removed because they reversed the figure's red
protons and blue electrons; the words and bold emphasis remain.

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
respectively. Earlier assets `image_013.jpg`
and `image_026.jpg` remain in the folder as source history.

The [DOE battery overview](https://www.energy.gov/science/doe-explainsbatteries) supports electron
flow in the external circuit and ion movement inside a battery. The iron item uses the NIH Office
of Dietary Supplements'
[Iron: Health Professional Fact Sheet](https://ods.od.nih.gov/factsheets/Iron-HealthProfessional/)
for heme/nonheme terminology. The iron choices classify sources and do not make treatment
recommendations. Existing questions and reveals remain in sequence.

Slides 37-39 retain the tracer diagram, scintillation-counter image, and temperature-response plot in that order from the 2024 BIOL 301 presentation (pp. 36-38); the plot's horizontal temperature and vertical count-signal axes are named in slide text, and the count signal is framed as a proxy for labeled material associated with newly made DNA, not a direct count of DNA molecules or cells.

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

The local source is `biol301/old/Current-Unit_1-Spring_2024/lect02c-ch03-water.pdf`.
Pages 21 and 24 support the recovered tree/xylem transport figure and water-conducting cell
micrograph. Page 51 remains the archived source history for the water-polarity diagram; its
artwork was obscured by a black mask, so slide 53 now uses OpenStax *Biology 2e* Figure 2.13.
The figure is `assets/lect02c-ch03-water/hydrogen-bonds-openstax-2-13.jpg`, extracted from
`biol301/old/OpenStax/biology-2e/2-2-water.docx`, member `word/media/rId25.so` (SHA-256
`b3a4153193d3181f3a532aa7d461a4e27e981b94c98724cc68770c1c8314ee8f`). The printed figure
credit is Rao, A., Fletcher, S., Ryan, K., Tag, A. and Hawkins, A., Department of Biology,
Texas A&M University. The slide credits the figure via OpenStax under CC BY-NC-SA 4.0. Page 67
supports the restored ionization-equilibrium diagram.
Page 73 supports the recovered beaker figure and page 75 the recovered pH-scale figure. The
recovered beaker in the PDF is incomplete, so slide 77 replaces it with three matching beakers
adapted from `OTHER_REPOS/bioicons/static/icons/cc-by-3.0/Chemistry/Servier/beaker-empty.svg`.
The Servier artwork was normalized and cropped; graduations and the label panel were removed, and
ion symbols and solution labels were added. Its Servier Medical Art origin and CC BY 3.0 license
are preserved in the editable slide citation. Page 80 supports the recovered
buffer-response graph, including its axes, labels, curves, and pH-change region. The source gives
no visible credit for the newly recovered buffer graph, so the slide identifies the source lecture
without assigning an unverified creator or license. The Southern California map retains its
embedded Pearson 2008 credit. Other retained artwork and credits stay with their original assets.

The NaCl explanation now describes water-ion orientation as ion-dipole attraction, not hydrogen
bonding. The water-solvent description says versatile rather than universal. The map labels,
temperature units, ice captions, and pH equations were made explicit while keeping the source
examples and answer sequence. The existing pH 6 item and reveal remain.

The Hydration Shell slide now limits salt dissolution to saturation: excess solid salt can remain
while dissolved Na^+^ and Cl^-^ ions have hydration shells. Its polar-solute and protein claims
are qualified, and speaker notes ask whether salt can remain despite hydrated ions.

For the 02C water-property revisions, the local source is OpenStax *Biology 2e*, Section 2.2, [Water](https://openstax.org/books/biology-2e/pages/2-2-water). The [USGS Water Science School](https://www.usgs.gov/water-science-school/science/water-density) supports the freshwater density statement, and [OpenStax *College Physics 2e*, Section 14.3](https://openstax.org/books/college-physics-2e/pages/14-3-phase-change-and-latent-heat) supports the approximate latent heat of vaporization near 100&#176;C. The pond prompt and solvent-claim discussion are teaching prompts grounded in those water-property descriptions.

The oil/water prediction, hydrophobic-association comparison, and biomolecule-polarity examples restore material from the archived Spring 2024 source, `biol301/old/Current-Unit_1-Spring_2024/lect02c-ch03-water.pdf`, pages 59-63. Page 59 shows oil and water; pages 60-62 compare separated and associated nonpolar molecules with water counts; page 63 identifies polar glucose and glycerol, nonpolar wax, and amphipathic phosphatidylcholine with its polar head and nonpolar tails. `nonpolar-contacts.drawn.svg` is new original teaching artwork: two amber ovals each have seven nearby blue dots in A; an associated pair has nine nearby and five more distant dots in B, keeping fourteen total in either arrangement. The dot positions are schematic, not fixed real-water positions. The explanatory text describes reduced exposed nonpolar surface and potentially less constrained water, not stable rigid cages or water loss.

The Mars comparison uses NASA/JPL-Caltech/University of Arizona PIA12217, [Underground Ice on Mars Exposed by Impact Cratering](https://science.nasa.gov/photojournal/underground-ice-on-mars-exposed-by-impact-cratering/). Both panels show the same 6 m crater, first observed October 18, 2008, and again January 14, 2009; each image is 35 m across. The bright patch became smaller as some ice sublimed and dust obscured the remaining ice. The original JPEG SHA-256 is `37164840e21013786963378ced6a2dbbd7462e1c5b47dba215dee3686c9f6209`. No license is asserted here. The exoplanet context links to NASA's [6,000 confirmed exoplanets announcement](https://www.nasa.gov/universe/exoplanets/nasas-tally-of-planets-outside-our-solar-system-reaches-6000/) and the [Webb WASP-96 b observation](https://science.nasa.gov/missions/webb/nasas-webb-reveals-steamy-atmosphere-of-distant-planet-in-detail/). NASA announced 6,000 confirmed exoplanets in September 2025; Kepler led the first detailed census. The January 2024 tally of 5,569 confirmed planets is retained as a dated historical figure only. Water ice at the Martian crater and water vapor in WASP-96 b's atmosphere do not establish life or liquid water on Mars.
