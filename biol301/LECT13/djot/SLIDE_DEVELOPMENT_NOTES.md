# Lecture 13 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## [lect13b-photo1-intro.djot](lect13b-photo1-intro.djot)

- Reading - OpenStax *Biology 2e*, Section 8.1, "Overview of Photosynthesis." Clark, Choi, and
  Douglas (2018, local 2026 edition). This section supports the roles of light, CO2, and water,
  carbohydrate production, photosynthetic structures, and matter inputs versus energy input.
- Teaching rationale - Barkley and Major (2018), *Interactive Lecturing*, Tip 11, "Bookends,
  Interleaves, and Overlays." The bookend/interleave approach supports learning goals, an
  individual response followed by peer explanation, and a closing summary.
- BPQ decision - the match index reports no close ready-to-use match for the LECT13-14
  photosynthesis pathway. No BPQ material was adapted.
- Activity - the reduced-reactant question asks students to identify matter and energy sources.
  They commit for 90 seconds, compare for 60, and revise for 30. The next slide gives feedback
  on carbon reduction and water oxidation. The transfer case, "13B - Where do a plant's carbon
  and energy come from?" and its worked answer are in
  [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md) and
  [UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md). Its individual, comparison, and revision
  stages total 4 minutes.
- Figures and decisions - `biol301/old/Current-Unit_2-Spring_2024/lect13b-photo1-intro.pdf`
  supports the original 27 teaching slides, which remain in order. The source has 32
  slides after additions. Rebuilt the four-stage chloroplast process as original editable
  vector diagrams in `assets/lect13b-photo1-intro/photosynthesis-stage-{1,2,3,4}.drawn.svg`.
  Historical pages 22, 23, 25, and 26 map respectively to current slides 25, 26, 28, and
  29; slide 27 remains between stages 2 and 3. The drawings share chloroplast, stroma,
  thylakoid, and stage positions while adding outputs, carbon fixation, and carrier return
  only when the sequence reaches them. The layout makes the light-reaction membrane and
  Calvin-cycle stroma explicit. OpenStax *Biology 2e*, Section 8.1, Figure 8.7 supplied
  factual guidance for the stage relationships; no book artwork or figure text was copied.
  The former extracted images and `image_019.svg` remain on disk as legacy course files.
  Existing Pearson credits remain with retained art. The plant-cell micrograph keeps only
  its original "wikipedia" label. No author, page, or reuse license was identified for
  that micrograph, so that source limitation remains explicit. The cover maps from Campbell
  Chapter 10 to OpenStax Chapter 8.

## [lect13c-photo2-light.djot](lect13c-photo2-light.djot)

- Reading - OpenStax *Biology 2e*, Section 8.2, "The Light-Dependent Reactions of
  Photosynthesis," subsection "Understanding Pigments." Clark, Choi, and Douglas (2018, local
  2026 edition). Chlorophyll absorbs blue and red but little green. Carotenoids absorb short
  blue wavelengths and reflect longer yellow, red, and orange wavelengths. Section 8.1,
  "Overview of Photosynthesis," supplies the light-reaction context.
- Teaching rationale - Barkley and Major (2018), *Interactive Lecturing*, Chapter 1, Table 1.2,
  "Active Learning Technique Examples," including Think-Pair-Share and Snapshots. Students
  commit individually, compare, and assess the answer.
- BPQ match - `problems/biochemistry-problems/photosynthetic_light_pigments.py`, a direct
  match to the reddish-yellow leaf pigment question. The pathway-level match index separately
  reports no close ready-to-use pathway question.
- Activity - Students commit to whether a green leaf is expected to absorb red or green light
  more strongly under equal incident photons, then explain their choice to a partner. Feedback
  distinguishes predicted pigment absorption from whole-plant growth: green light can still be
  used and penetrate farther into leaves, while photos alone cannot identify the better light
  for growth. This is a conceptual comparison, not a grow-light protocol. Published evidence:
  low-incident green wavelengths penetrate leaves more and are absorbed less than red, while
  assimilation comparisons can change at high intensity (Frontiers in Plant Science, 2021,
  https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2021.619987/full).
  Engelmann's early-1880s action-spectrum studies and 1883 account used clusters of motile,
  oxygen-seeking bacteria as indirect evidence of relative oxygen release, not bacterial growth
  (https://www.life.illinois.edu/govindjee/Part3/35_HangarterStarchPics.pdf;
  https://onlinelibrary.wiley.com/doi/10.1002/lob.10470).
- Figures and decisions - `biol301/old/Current-Unit_2-Spring_2024/lect13c-photo2-light.pdf`
  supports the original 30-slide order and question/reveal sequence. The recovered
  `assets/lect13c-photo2-light/pigment-transmittance-figure.svg` comes from PDF page 18 and
  retains its Pearson credit, "Copyright (c) 2008 Pearson Education, Inc., publishing as
  Pearson Benjamin Cummings." Legacy textbook identifiers were removed from live material.
  The recovered art is course-source material, not an OpenStax figure. Repaired the spectrum
  slide's malformed scale examples as approximate values in increasing wavelength order and
  made the visible-color ranges explicitly approximate. Replaced the unlabeled imported
  spectrum image with OpenStax Figure 8.13, an adaptation of NASA's chart. Its image data comes
  from `biol301/old/OpenStax/biology-2e/8-2-the-light-dependent-reactions-of-photosynthesis.docx`,
  member `word/media/rId46.so`. OpenStax Biology 2e, section 8.2:
  https://openstax.org/books/biology-2e/pages/8-2-the-light-dependent-reactions-of-photosynthesis.
  NASA's spectrum chart is at https://imagine.gsfc.nasa.gov/science/toolbox/spectrum_chart.html.
  The figure labels visible colors, wavelength, and energy direction. Its printed credit reads
  "OpenStax, Biology 2e (CC BY-NC-SA 4.0), modified from NASA. Access for free at openstax.org."
  It omits the figure number. Slide prose gives approximate color ranges from 380 to 750 nm,
  while the image labels endpoints at about 400 and 700 nm. The 14 original media assets remain
  unchanged.
  The cover and internal label map to OpenStax Chapter 8 and Section 8.2.
- Transfer - "13C - What light does a leaf absorb?" and its worked answer are in
  [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md) and
  [UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md). Its supplied transmittance data support a
  pigment inference, not a photosynthetic-rate claim. Its stages total 5 minutes.
- Figure recovery - slide 22 uses `assets/lect13c-photo2-light/engelman-spectra.svg`, a single
  recovered component from page 20 of `biol301/old/Current-Unit_2-Spring_2024/lect13c-photo2-light.pdf`.
  The manual bounds retain the three original plots, their labels, 400-700 nm wavelength scale,
  and Pearson credit while excluding the old figure number and page background. The underlying
  curve data and the Engelmann bacteria distribution remain source artwork; no values were
  estimated or redrawn. The in-class comparison asks students to find one wavelength or short
  range with strong pigment absorption and high relative oxygen output. Blue around 440-450 nm
  and red around 660-680 nm are both supported by the upper panels: chlorophyll a and b absorb
  strongly in the blue, chlorophyll a absorbs in the red, and the action spectrum shows high
  relative oxygen output in both regions. Absorption
  measures light captured by pigments; the action spectrum measures relative photosynthetic
  output by O2 release. Aerobic bacteria cluster where algal oxygen release supports respiration,
  so their distribution is an indirect oxygen indicator. This figure is third-party Pearson
  course material and retains its visible 2008 credit.

## [lect13d-photo3-light_reactions.djot](lect13d-photo3-light_reactions.djot)

- Reading - OpenStax *Biology 2e*, Section 8.2, "The Light-Dependent Reactions of
  Photosynthesis," especially "How Light-Dependent Reactions Work." Clark, Choi, and Douglas
  (2018, local 2026 edition). The passage supports light-harvesting transfer to reaction
  centers, primary electron acceptance, water as the source of replacement electrons, and
  oxygen release.
- Clarification - OpenStax section 8.2 states that photosystem numbering follows discovery,
  while electrons flow from PS II through the cytochrome complex to PS I. The P680 and P700
  labels identify reaction-center chlorophyll pairs and their approximate absorption peaks;
  other pigments in each full light-harvesting complex absorb at different wavelengths. The
  Chlorophyll slide resumes from the pre-break color observation with an oral retrieval prompt
  separating energy transfer among pigments from electron transfer at the reaction center.
- Teaching rationale - Barkley and Major (2018), *Interactive Lecturing*, Active Learning
  Technique 19, "Think-Pair-Share," and section "Asking Students Questions." Students make a
  claim with evidence, compare, and revise.
- BPQ decision - the match index reports no close ready-to-use BPQ for the LECT13-14
  photosynthesis pathway. No BPQ question was adapted.
- Activity - "Where Does The Released Oxygen Come From?" gives 2 minutes for an individual
  claim and evidence, then 2 minutes for partner comparison and revision. Adjacent "Isotope
  Evidence: Feedback" explains why labeled water, not labeled carbon dioxide, identifies the
  source of released oxygen. The equation is overall bookkeeping, not a one-step reaction.
- Energy-yield question - "Bigger is Better" asks for seasonal sunlight-to-crop-biomass
  conversion. The feedback selects 1% as the closest choice, qualifies the value as variable
  and often a few percent or less, and separates biomass conversion from leaf photon
  absorption. The primary citation is Ort, Merchant, Alric, et al. (2015), "Redesigning
  photosynthesis to sustainably meet global food and bioenergy demand," *PNAS* 112(28),
  8529-8536, [doi:10.1073/pnas.1424031112](https://doi.org/10.1073/pnas.1424031112).
- Figures and decisions - source PDF
  `biol301/old/Current-Unit_2-Spring_2024/lect13d-photo3-light_reactions.pdf` supports the
  original 23-slide sequence, which remains in order, with 15 image
  placements. `assets/lect13d-photo3-light_reactions/photosystem-ii-labeled.svg` restores the
  labeled PS II figure from PDF page 15 and retains its
  Pearson credit. OpenStax Figure 8.16, "How a Photosystem Harvests Light," was added after
  the photosystem-complex explanation. Its asset is
  `assets/lect13d-photo3-light_reactions/openstax-8-2-photosystem-harvesting-light.png` and
  retains the Rao, Ryan, Fletcher, and Hawkins
  credit and its slide uses the CC BY-NC-SA 4.0 OpenStax credit. The original chlorophyll
  figures retain their Pearson credits. No legacy figure number remains on live material.
- Transfer - "13D - Trace the oxygen isotope" and its worked answer are in
  [UNIT_2_STUDENT.md](../../practice/UNIT_2_STUDENT.md) and
  [UNIT_2_KEY.md](../../practice/UNIT_2_KEY.md). Its individual, comparison, and revision
  stages total 5 minutes.
