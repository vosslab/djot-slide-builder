# Lecture 06 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## Content currency

- **06C31.** The original BIOL 301 [optical-resolution-and-localization.drawn.svg](assets/lect06c-cells_2-microscopy/optical-resolution-and-localization.drawn.svg)
  replaces the microscope cost comparison. Conventional fluorescence and STED model the same
  100 nm label pair. MINFLUX uses a finer scale to show how a DNA-origami experiment resolved
  labels 6 nm apart and localized individual labels with about 1 nm precision. The plotted
  dots illustrate repeated position estimates. [Balzarotti et al. (2017)](https://doi.org/10.1126/science.aak9913).
- **06C41 and 46-48.** The TEM question compares electron wavelengths with conventional visible
  light. The bacterial slides use a typical cell model.
  [OpenStax section 4.1](https://openstax.org/books/biology-2e/pages/4-1-studying-cells),
  [OpenStax section 4.2](https://openstax.org/books/biology-2e/pages/4-2-prokaryotic-cells).
- **06D67-69.** The existing course drawing presents one route for bacterial uptake.
  The speaker notes retain the evidence for bacterial ancestry. [Host-origin study](https://pubmed.ncbi.nlm.nih.gov/32008087/).

## [lect06b-cells_1-intro.djot](lect06b-cells_1-intro.djot)

- Reading. OpenStax Biology 2e, Clark, Choi, and Douglas (2018), sections 4.1,
  "Studying Cells," and 4.2, "Prokaryotic Cells," subsection "Cell Size." These support cell
  theory context, the approximate 8 um red-cell diameter, and square-cube surface-area scaling.
  The surface-area ratio is not a measured transport rate. The size examples distinguish width
  from length: sperm head width is 3.5 um and whole-sperm length is 55 um, following ICRP
  Publication 89, paragraph 358. These measurements are examples, not a ranking of human-cell
  sizes.
- Activity. "Cell Size and Waste Removal" uses the surface-area and volume values in the original
  course handout and the assigned BPQ source `problems/cell_biology-problems/cell_surf-to-vol_ratio.py`.
  The row duplicated as Cell 2 in the old PDF is identified as Cell 3 by the 2027 source choices.
  See Objective check 06B21 for delivery and feedback.
- Also retained the modeling-clay question and reveal, with 30 seconds individual commitment and
  45 seconds for partner explanation. Barkley and Major (2018), Chapter 2, "The Interactive
  Lecturing Model," "Asking Students Questions," informs the commit, compare, revise sequence.
- Import evidence. The 2024 PDF and mapped oldview sheet confirmed the cell-size sequence and
  source slide 18's Fig. 6-8 comparison. The active equal-volume diagram is course-created and uses
  corrected 30 um and 10 um cubes with equal volume and threefold total surface area for the smaller
  cubes. The 2024 figure ID is historical, not an OpenStax figure reference.
- New course-created art by source slide: 6, `organization-from-molecules-to-organism.drawn.svg`; 8,
  `mitosis-and-meiosis-outcomes.drawn.svg`; 10, `dna-can-be-folded-or-extended-as-a-double-helix.drawn.svg`
  and `schematic-human-chromosome-pairs.drawn.svg`; 12,
  `bacterial-cell-composition-and-source-value-check.drawn.svg`; 13,
  `mitochondrial-metabolism-overview.drawn.svg`; 18,
  `cell-size-and-surface-area-to-volume-ratio.drawn.svg`; 21,
  `equal-volume-cells-and-total-surface-area.drawn.svg`; 22,
  `cube-surface-area-and-volume-comparison.drawn.svg`; 24,
  `modeling-clay-shapes-for-surface-area-comparison.drawn.svg`. These are course schematics, not
  OpenStax figures. OpenStax chapters 4, 10, 11, and 13 are text references only; their CC BY-NC-SA
  4.0 NonCommercial term is stated on the relevant slides.
- Prompt diagram. Source slide 18 in the 2024 PDF / oldview and the adjacent slide 23 comparison
  provide the equal-volume cube context. Slide 22 uses the original drawn asset
  `assets/lect06b-cells_1-intro/cube-comparison.drawn.svg`: three-face isometric cubes share a fixed
  unit scale, with three face fills, dark outlines, and distinct spacing between 125 cubes in the
  5 x 5 x 5 formation. The native big-image caption asks students to identify which pair has equal
  volume, then predict which has more exposed area and explain why in 20 seconds. It does not
  identify the equal-volume pair or give away the area comparison. A 500 px render was inspected
  against white.
- Source slide 12 is an original course drawing of cell composition. Its visible data citation is
  _Essential Cell Biology_, 2nd ed., Fig. 2-26, Garland Science (2004): 70% water and 30% dry
  mass, with ions and small molecules 4%, phospholipids 2%, DNA 1%, RNA 6%, proteins 15%, and
  polysaccharides 2%, all as percentages of total cell mass. The 2.0 mg sample-of-bacteria prompt asks for dry mass; the answer is 0.60 mg. The
  bracket links the dry portion to the six listed components, whose percentages are of total cell
  mass. The cited figure artwork is not embedded and no reuse license is claimed.
  OpenStax text citations retain the book credit and access phrase. The legacy Fig. 6-8 ID is a
  source reference, not an OpenStax figure number.

### Objective check 06B

On physical slide 14, **Rebuild the Five Claims of Cell Theory**, give 30 seconds to write one
claim per example from memory, 15 seconds to compare or check one uncertain claim, and 10 seconds
to revise after the numbered key. Use the 55 seconds for the recap in the 18-minute block. For
item 4, ask for a shared ingredient. For item 5, ask where the reaction occurs. Frame DNA
inheritance in terms of cell lineages, which include specialized descendants such as mature
mammalian red blood cells. In 06C, ask which shared features are visible in a microscope image.

George Johnson, *The Living World*, 3rd ed. (2002), section 4.1, supports cellular composition,
descent from existing cells, and cellular life processes. Bruce Alberts et al., *Molecular
Biology of the Cell*, 5th ed. (2008), chapter 1, supports DNA inheritance and shared building
blocks. BIOL 301 groups the claims into five. James M. Lang, *Small Teaching*, 2nd ed. (2021),
chapter 2, informs the recall before feedback.

### Across-cell measurement at 06B16

The size table now asks students to check a drawing with an across-cell ratio.
Students use 8 µm for red-cell diameter and 3.5 µm for sperm-head width. They explain
why 55 µm describes the head-to-tail axis. Use 20 seconds to write, 15 to compare, and
10 to revise after the reveal. This replaces the table walkthrough in the 18-minute block.
The measurements use the existing OpenStax section 4.2 and ICRP Publication 89, paragraph
358, references above. Barkley and Major (2018), chapter 2, "Asking Students Questions,"
informs the individual response and peer explanation before feedback.

### Objective check 06B21

On physical slide 21, give 60 seconds to divide each surface area by its volume, record the units,
and choose the largest ratio. Give 60 seconds to compare or self-check the calculations and the
explanation of exchange. Reveal B and ask students to revise one line. Cell 2 has 3.04 inverse
micrometers, compared with 2.85 for Cell 1 and 2.31 for Cell 3. A larger ratio provides more
membrane area for exchange per unit volume. Predicting a waste-removal rate requires additional
evidence about the gradient and how the waste crosses the membrane. Slide 22 works through the
three ratios. Students use the same area-and-volume reasoning on the cube comparison at slides
23-24.

George Johnson, *The Living World*, 3rd ed. (2002), ch. 4, sec. 4.1, "Why Aren't Cells Larger?",
relates surface area per unit volume to the needs of the cell interior. Section 4.2, "The Plasma
Membrane," describes the membrane as the surface that regulates exchange. The table and answer
remain editable and the slide retains Neil R. Voss's *Biology Problems* credit (CC BY 4.0).

## [lect06c-cells_2-microscopy.djot](lect06c-cells_2-microscopy.djot)

### Contrast and resolution

Use the labeling slot on 06C13 and the two-microscope comparison on 06C24. The 52-minute
block, Thursday graph, slide numbers and original microscopy images stay in place.

- **06C13, student reasoning.** Each student writes two letters and a graph feature for each
  choice (30 s). Poll, compare reasons with a neighbor or check alone (20 s), and poll again.
  If students choose B twice, ask them to find a dip between two peaks in B.
- **06C13, demonstration.** Use two clicks on the same slide after the second vote. Trace
  A and B to show one peak rising from 40 to 90. Return to A and compare it with C. Both
  reach 40, yet C shows two peaks. Students revise or defend one answer (10 s).
- **06C14.** Students correct a claim about the pollen rim. A bright edge against a dark
  background supports a claim about contrast. Ask what evidence would establish resolution.
- **06C24.** The course drawing shows the toy microscope's objective, stage, and light in
  line, based on local reference `image_015.png`. Students decide what they can tell from
  spot count alone (15 s). Click for the
  brightness readings. Have them explain which spot stands out more (10 s), then click to
  check. The toy spot rises 60 above background and each college spot rises 25. Only the
  college microscope resolves the pair. The independent exercise in
  [READ_CONTRAST.md](../../practice/READ_CONTRAST.md) changes the background and asks
  students to repair a lab report caption.
- **06C27-30.** BIOL 301 equipment drawings show a conventional TEM with a side-entry
  specimen holder, six numbered leaders along the electron path for the one-click label key,
  and a researcher for scale beside a cryo-EM enclosure. The Titan Krios views compare the
  closed enclosure with the open access bay that exposes the column and service lines.
  Equipment concept references include local `image_016.jpg`, `image_018.png`, and
  `image_019.png`, the [UW-Madison TEM demo](https://ceto.cryoem.wisc.edu/transmission_electron_microscopy_demo/),
  and the [Institut Pasteur Titan Krios installation](https://www.pasteur.fr/en/whats-new/press-area/press-releases-and-press-kits/titan-krios-gives-institut-pasteur-closer-look-life).
- **06C32.** The path schematic follows light upward to the eye, transmitted electrons downward
  through a thin section to a detector, and electrons from the scanned surface to a side
  detector in SEM. [OpenStax Biology 2e, section 4.1](https://openstax.org/books/biology-2e/pages/4-1-studying-cells).
- **06C47-49.** Three views share a walled bacterial cell model. The full view labels the
  capsule and appendages. The next view isolates the cell wall, plasma membrane, and nucleoid.
  The unlabeled section supports the comparison with the separate *E. coli* surface SEM.
  [OpenStax Biology 2e, section 4.2](https://openstax.org/books/biology-2e/pages/4-2-prokaryotic-cells).
- **06C54-55.** The same bilayer section labels both sides of the membrane, the phospholipid
  heads and tails, the proteins, and an exterior carbohydrate chain. Students use the visible
  opening through the integral protein to sketch the sodium route, then predict what happens
  when it closes. [OpenStax Biology 2e, section 5.1](https://openstax.org/books/biology-2e/pages/5-1-components-and-structure).

The BIOL 301 course team drew `contrast-and-resolution.drawn.svg` for 06C13. The fields and
center traces model the sum of two equal circular Gaussian spots at -50 and +50 nm.
A and B use a width (standard deviation) of 65 nm. B scales A's signal above background by
2.25, taking its peak from 40 to 90 display units. C uses 24 nm and scales its maximum to
40, giving a central dip to about 9. Width here is a model parameter. The three images use
the same uniform background, magnification and position axis. The exercise compares display
contrast and visible separation in noiseless images. Improving the signal relative to noise
can help distinguish real features. Display stretching alone cannot add a missing dip.
[Nikon on specimen contrast](https://www.microscopyu.com/techniques/phase-contrast/specimen-contrast)
and [Evident on two-point resolution](https://evidentscientific.com/en/microscope-resource/knowledge-hub/techniques/confocal/resolutionintro)
give the optical context.

Three teaching choices guide these checks. Pairing examples to isolate a feature follows
Daniel L. Schwartz, Jessica M. Tsang and Kristen P. Blair, *The ABCs of How We Learn* (2016),
chapter C, section II. The private vote, comparison and second vote adapt Elizabeth F.
Barkley and Claire Howell Major, *Interactive Lecturing* (2018), chapter 2, "Asking Students
Questions." Asking for the visible clue before an interpretation draws on Ron Ritchhart,
Mark Church and Karin Morrison, *Making Thinking Visible* (2011), "See-Think-Wonder," steps
2 and 3. The choice of stimuli and timing is a course design judgment.

### Microscopy methods and images

- **Confocal Microscopy Uses a Pinhole (06C19).** Take 25 seconds to predict how a wider opening
  affects blur at fixed focus and use points A, B, and C in the specimen schematic to explain
  the prediction. The click reveals that more light from A and C outside the outlined slice
  reaches the detector while B still looks sharp. The separate _E. coli_ micrograph illustrates
  confocal microscopy. The points and prediction belong to the course model.
  Alton Biggs, Lucy Daniel, and Dinah Zike,
  *Life's Structure and Function* (Glencoe/McGraw-Hill, 2005), chapter 2, "Cells,"
  lab "Comparing Light Microscopes," "Conclude and Apply," question 3 (p. 59), asks students
  to predict image differences between two light microscopes for the same item. The course
  case changes one setting on a confocal microscope at fixed focus. The local text is
  `general_biology/Glencoe_Lifes_Structure_and_Function-2005.md`, lines 2631-2633.
- **Confocal Microscope: One Optical Section at a Time (06C20).** The front-view schematic shows
  two examples at the same detection opening. The compact spot from B fits through. The broader
  spot from A or C extends onto the opaque plate, which blocks its outer light while the center
  passes. The drawing models detection and uses schematic spot sizes.
- Course diagram revisions, 2026-12-23. `confocal-result-model.drawn.svg` on 06C19 replaces the
  unlabeled comparison (prior SHA-256 starts `6f4011c6d85d`) with a labeled specimen
  cross-section for the prediction. `confocal-pinhole.drawn.svg` on 06C20 replaces the
  ray diagram (prior SHA-256 starts `d9fccda377a4`) with the front view for the explanation.
- Reading. OpenStax Biology 2e, Clark, Choi, and Douglas (2018), section 4.1, "Studying Cells,"
  for resolving power, electron microscopy, and specimen-preparation limits. Sections 4.2,
  "Prokaryotic Cells," and 4.3, "Eukaryotic Cells," for cell-type and shared-feature context.
  OpenStax Figure 4.2's printed source credit was checked in the local full-book PDF.
- Activity. "A Bigger Image Is Not More Detail," 45 seconds individual response and 60 seconds
  partner comparison, then revision. Students distinguish the 100 nm separation of two features
  on a 300 nm particle from the approximately 200 nm light-microscope resolution limit. The
  shared-features slide presents the familiar four-part model for typical prokaryotic and
  eukaryotic cells. Barkley and Major (2018),
  "Asking Students Questions" and Chapter 5, "Bookends, Interleaves, and Overlays," inform this
  prompt and the retrieval bookends. No close BPQ match was found in the match index.
- "What Can We See Without a Microscope?" uses unchanged OpenStax Figure 4.6 under
  CC BY-NC-SA 4.0, including NC. "Light Microscopy" uses the unchanged Figure 4.2(a)
  microscope photograph, credited to GcG and public domain. The Section 4.1 and Figure 4.2
  source is [OpenStax](https://openstax.org/books/biology-2e/pages/4-1-studying-cells); individual
  photo record: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Optical_microscope_nikon_alphaphot.jpg).
- New external microscopy figures include: slide 14, Jaramillo and Punyasena et al. (2025), fig. 1,
  [paper](https://doi.org/10.1002/ppp3.70073), CC BY 4.0, matched BF/DIC/confocal rows and 10 um
  bars retained; slide 15, Richard Facklam via OpenStax Microbiology, [source](https://commons.wikimedia.org/wiki/File:OSC_Microbio_09_05_saureus.jpg),
  CC BY 4.0, and CDC / Dr. W. A. Clark, public domain per
  [CDC PHIL 18441](https://wwwn.cdc.gov/phil/Details.aspx?pid=18441). The
  [Wikimedia Commons copy](https://commons.wikimedia.org/wiki/File:18441_lores.jpg) carries a
  CC0 1.0 label. Slide 16, G Lens Microscopist (Lara Rudman), [source](https://commons.wikimedia.org/wiki/File:SF9_Cells_phase_contrast_Lara_Rudman.jpg),
  CC BY 4.0, paired with DIC rows from Jaramillo et al.; slide 17, Paul Appleton / University of
  Dundee, [Wellcome source](https://wellcomecollection.org/works/adgqaeve), CC BY 4.0; slide 19,
  Fernan Federici and Jim Haseloff, [Wellcome source](https://wellcomecollection.org/works/vw2vgdnp),
  CC BY 4.0; slide 20, Mark's Zeiss LSM 5 PASCAL photo,
  [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Confocal_Microscope.jpg), CC BY-SA 2.0;
  "A Pinhole and Two Labels," Alison Dun / ESRIC STED image,
  [Wellcome source](https://wellcomecollection.org/works/m6u3z66x),
  CC BY 4.0, source width 33 um and no scale bar. Each slide credit includes the source and license;
  NonCommercial applies to any CC BY-NC item listed elsewhere in this note.
- "Cilia: A Surface View" uses the CNX/OpenStax Microbiology cilia SEM,
  [source](https://commons.wikimedia.org/wiki/File:OSC_Microbio_17_02_Cilia.jpg), CC BY 4.0, with
  the 5 um bar. "Cilia: A Section View" uses Haycraft et al. (2005), _PLoS Genetics_,
  [article](https://doi.org/10.1371/journal.pgen.0010053), Creative Commons Public Domain
  declaration (publisher, checked 2026-12-23), cropped
  [Figure 1A-C](https://doi.org/10.1371/journal.pgen.0010053.g001), TEM panels with no visible scale bar.
  "A Fruit Fly's Nervous System" uses Darren J. Obbard's
  _Drosophila melanogaster_, [source](https://obbard.bio.ed.ac.uk/photo_gallery/Drosophila_melanogaster.html),
  CC BY-NC 4.0. NC applies, and this rendition has no calibrated scale.
  "Following Tissue Structure" and "Incredible detail" use Cardona et al.
  (2010), fig. 2A/B, [figure](https://doi.org/10.1371/journal.pbio.1000502.g002), CC BY 4.0; panels
  were cropped and keep 4 um and 0.5 um bars. Current [Crossref metadata](https://api.crossref.org/works/10.1371/journal.pbio.1000502)
  and [Europe PMC JATS](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2950124/fullTextXML)
  link CC BY 4.0; the [publisher's attribution](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1000502)
  states CC BY without a version. These current records do not establish the original 2010 license
  version. "Stack the Images to Create a 3D Volume" uses Z. Zheng et al. (2018), Janelia,
  [source](https://www.janelia.org/node/49327), CC BY-NC 4.0. NC applies.
  "Prokaryotic Cell: Diagram and SEM" uses David Gregory
  and Debbie Marshall, _E. coli_ SEM, [Wellcome source](https://wellcomecollection.org/works/mp4spdb8),
  CC BY 4.0, 10 um bar retained. "Membrane Surface and Section" uses Kevin Mackenzie's
  yeast plasma-membrane TEM,
  [Wellcome source](https://wellcomecollection.org/works/rz9fhb2m), CC BY 4.0; composed with a
  1 um bar calculated from the catalogued 14 um image width. The yeast measurement prompt
  uses `emlab-eukaryotic-comparison.image.svg`, which combines Bob Blaylock,
  _Saccharomyces cerevisiae_, [Wikimedia source](https://commons.wikimedia.org/wiki/File:20100911_232323_Yeast_Live.jpg),
  CC BY-SA 3.0; Anne Weston, rat neurons, [Wellcome source](https://wellcomecollection.org/works/d7xdqtxv),
  CC BY-NC 4.0; Fernan Federici, _Arabidopsis_, [Wellcome source](https://wellcomecollection.org/works/gwmfux6b),
  CC BY 4.0; and Poiriera et al., _Chlamydomonas priscuii_,
  [paper](https://doi.org/10.1080/15592324.2023.2184588), CC BY 4.0. Existing source images are
  composed without changing their pixels. The yeast panel retains its numbered source ruler.
  The Chlamydomonas panel retains its original 10 um bar. The yeast question measures the round,
  dark-rimmed cell just below the long tick for 6, slightly to its right. The visible width is
  about six small spaces. Thumbnails and the slide composite preserve the ruler-to-cell ratio.
  The photographer's source identifies 11 um between numbered ticks. There are ten small
  spaces per interval, so 0.6 x 11 um gives roughly 7 um. The cell edge supports an estimate.
  Both counts are supplied as native text. Adjacent feedback follows the 45 s individual
  estimate and 30 s comparison or self-check.

- The 06D endosymbiosis prediction now precedes the explanation and diagram. Students use the
  broader occurrence of mitochondria and the narrower occurrence of chloroplasts to propose an
  order; the explanation and diagram provide feedback. Update the guide's route accordingly.
- Course-created teaching schematics include `confocal-result-model.drawn.svg`,
  `confocal-pinhole.drawn.svg`, `superresolution-model.drawn.svg`,
  `superresolution-system.drawn.svg`, `toy-microscope.drawn.svg`,
  `tem-instrument.drawn.svg`, `tem-labeling-prompt.drawn.svg`, `tem-facility.drawn.svg`,
  `cryo-enclosure.drawn.svg`, `cryo-service-bay.drawn.svg`, `em-paths.drawn.svg`,
  `serial-section-stack-concept.png`, `bacterial-anatomy.drawn.svg`,
  `bacterial-envelope-focus.drawn.svg`, `bacterial-cross-section.drawn.svg`,
  `animal-cell-boundaries.drawn.svg`, and `membrane-bilayer.drawn.svg`. The bilayer appears
  by itself on "The Cell Membrane" and beside the credited TEM on "Membrane Surface and Section."
- "A Larval Nerve Cord in Serial Sections" presents published data: 77,000 image tiles, 462
  sections, and 91 x 73 x 21 um. The slide cites Schneider-Mizell et al. (2016), _eLife_
  5:e12059, CC BY 4.0, https://doi.org/10.7554/eLife.12059. Its stack image is a conceptual
  schematic with exaggerated spacing, not the exact dataset shape or section spacing. These data
  are distinct from the adult-brain volume on "Stack the Images to Create a 3D Volume."

### Reading nuclear volumes from confocal stacks

Between "Confocal Microscope: One Optical Section at a Time" and "A Pinhole and Two Labels,"
students match the two outer M6 circles in B to the upper-left and
lower-right slices in A by pressure. The 3½-minute private write (45 s), partner or solo check,
and revision adapt the Think-Pair-Share sequence in Barkley and Major (2018), *Interactive
Lecturing*, ALT 19.

Adele Khavari and Allen Joseph Ehrlicher (2019), \"Nuclei deformation reveals pressure
distributions in 3D cell clusters,\" *PLOS ONE* 14(9), e0221753, DOI 10.1371/journal.pone.0221753,
Figure 1. Both slides use the complete, unchanged publisher PNG. The article copyright links
CC BY 4.0, and Crossref records the same license. The figure legend contains no separate credit
or exclusion, and the Methods describe the authors\' images and measurements.
[Article](https://doi.org/10.1371/journal.pone.0221753) *
[Figure and legend](https://doi.org/10.1371/journal.pone.0221753.g001) *
[Original PNG](https://journals.plos.org/plosone/article/figure/image?download=&id=10.1371%2Fjournal.pone.0221753.g001&size=large) *
[Crossref](https://api.crossref.org/works/10.1371/journal.pone.0221753) *
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

The figure legend identifies the nuclei in A as M6. Arrows on the feedback slide identify the
outer M6 circles in B, which show a lower mean nuclear volume at the higher pressure. The
matches are by pressure. Each point summarizes a group of cells, and the stacks sample nuclei
across multiple depths to estimate volume. One small section may pass near the edge of a large
nucleus. The legend and Methods describe different fluorescence labels for the calibration, so
the slides say \"fluorescent.\" Panel A and its legend also disagree by 0.003 MPa on the middle
pressure in the bottom row. The endpoint labels agree.

### Objective check 06C

On physical slide 23, **A Pinhole and Two Labels**, give students 20 seconds to explain what
the confocal pinhole does and choose a setup to resolve the fluorophores. Take 15 seconds to
compare or explain both answers alone. Reveal the answer, then the profile diagram. Give 10
seconds to revise one explanation using the 100 nm separation. The pinhole suppresses light
from other depths. The confocal setup gives one peak because 100 nm falls below its 180 nm
in-plane limit. The super-resolution setup gives two peaks because 100 nm exceeds its 50 nm
limit. Both limits are model assumptions. One instrument can provide both capabilities.

The [original course diagram](assets/lect06c-cells_2-microscopy/two-emitter-resolution.drawn.svg)
locates the labels in depth and independently normalizes the two summed intensity profiles
on the same lateral scale. The Alison Dun STED image is a separate example with its own credit.
Bruce Alberts et al., *Molecular Biology of the Cell*, 5th ed. (2008), chapter 9, Figures 9-5
and 9-20 to 9-21, supports point-source blur and optical sectioning. Barkley and Major (2018),
"Asking Students Questions," informs the response sequence.

Use this check in the existing super-resolution time within the 52-minute block. Keep the
3.5-minute Thursday graph activity on slides 21-22. Unit 1 practice revisits the comparison
with a 150 nm separation and a 200 nm resolving limit.

### Three live image checks at 06C35, 52, and 55

- At 35, students choose how to test beating when tufts look unchanged and identify both
  views from their visible clues. Reserve the separate surface and section specimens for
  study and use their comparison time for the puzzle. The treatment is hypothetical.
  Teves et al. (2014), Figs. 4C and 3C, supply the wild-type TEM and SEM evidence. Campbell
  *Biology*, 12th ed., concept 6.1, "Exploring Microscopy," supports the live light, surface
  SEM, and thin-section TEM comparison.
- At 52, students check a DNA stain claim with an inventory for an animal cell and a
  bacterium. Use the shared-features list on 44 and nucleoid model on 48 before the
  response. The oral key uses both outlines in the animal model and prompts a revision
  of a boundary or feature label. This replaces the trace-only boundary
  comparison. Campbell *Biology*, 12th ed., concept 6.2, "Comparing Prokaryotic and
  Eukaryotic Cells," supports the four shared features and the nuclear-envelope distinction.
- At 55, the original bilayer figure supplies heads, tails, and a spanning protein. Say
  before students sketch that the open channel is the only Na&#x207A; path in the model. Students
  sketch both routes, then explain why closing the channel leaves oxygen diffusion intact.
  Use the time normally spent narrating the yeast surface image. Alberts et al., *Molecular Biology of the Cell*,
  5th ed. (2008), chapters 10 and 11, "The Lipid Bilayer" and "Principles of Membrane
  Transport," especially Fig. 11-2, support the phospholipid orientation, the hydrophobic
  barrier and selective ion movement.

## [lect06d-cells_3-organelles.djot](lect06d-cells_3-organelles.djot)

- Reading. OpenStax Biology 2e, Clark, Choi, and Douglas (2018), sections 4.2, "Prokaryotic
  Cells," 4.3, "Eukaryotic Cells," and 4.4, "The Endomembrane System and Proteins." These ground
  the cell-type contrast, organelles, and cargo routing. The ATP-yield correction also uses
  section 7.4, "Oxidative Phosphorylation," and the linked NCBI Bookshelf account. The estimate is
  about 30 ATP per glucose and depends on shuttle and transport costs.
- Activity. "Organelle Activity," 3 minutes to prepare and share a structure, membrane, and
  function explanation. "Two Protein Destinations" uses 60 seconds for an individual trace,
  60 seconds for comparison, then revision with adjacent feedback. The standalone lysosomal
  cargo task is in the course transfer materials. Barkley and Major (2018), "Asking Students
  Questions" and "Engaging Lecture Tip 11: Bookends, Interleaves, and Overlays," informs the
  activity sequence. The BPQ match index had no close organelle match. None was adapted.
 - Instructor reference. The [shared organelle presentation](https://docs.google.com/presentation/d/1Gd_--O7rBcgY3yFjZ3OSptuBxLGXzV7AohawvpOpjWs/edit?usp=sharing) is retained for instructor use.
   Verify current access and permission to redistribute student work before use. Supply the current class presentation separately.
  have not been verified. Supply the current class presentation separately.
- Other course-created models by source slide: 13 `crowded-cytosol.drawn.svg`; 16, 19, and 24
  `nucleus-overview.drawn.svg`; 18 `nucleolus-rRNA.drawn.svg`; 21-23 and 26
  `nuclear-envelope.drawn.svg`; 29 `ribosome-locations.drawn.svg`; 33
  `rough-smooth-er.drawn.svg`; 36 `er-stage1.drawn.svg`; 37 `golgi-stage2.drawn.svg`; 38 and 50
  `er-golgi-flow.drawn.svg`; 69 `endosymbiosis-sequence.drawn.svg`; 76-77
  `chloroplast-dna-thylakoids.drawn.svg`. These are course models, not OpenStax art. The figure
  credits below identify the separate OpenStax and research images.
- The revised course drawing `chloroplast-dna-thylakoids.drawn.svg` shows a DNA loop
  in the stroma beside two thylakoid stacks. Both features lie inside the double envelope.
- Source slide 13 uses an original crowded-cell cross-section schematic. Its varied protein
  glyphs, ribosomes, rough ER bilayer, and separate vesicle lumen show molecular crowding and
  compartment boundaries; molecular shapes and spacing are not to scale. Students identify the
  cytosol and distinguish it from the cytoplasm in the native big-image caption. Feedback in
  speaker notes identifies cytosol as fluid around the structures and cytoplasm as that fluid plus
  non-nuclear organelles.
- The archived 2024 PDF informed sequence and label checks. Current active figure placements use
  course-created diagrams, cited OpenStax figures, and separately credited research micrographs.
  OpenStax *Biology 2e* Figures 4.11, 4.13, 4.14, 4.17, 4.18, and 4.20 are used under CC BY-NC-SA
  4.0, including NC. Direct section sources: [4.3](https://openstax.org/books/biology-2e/pages/4-3-eukaryotic-cells),
  [4.4](https://openstax.org/books/biology-2e/pages/4-4-the-endomembrane-system-and-proteins),
  and [4.5](https://openstax.org/books/biology-2e/pages/4-5-the-cytoskeleton). Captions identify
  Matthew Britton / Matt Russell (scale-bar data) for Fig. 4.14, Magnus Manske for Fig. 4.18, and
  Louisa Howard for Fig. 4.20. The supplied captions for 4.11, 4.13, and 4.17 give no individual
  creator.
- Research-image credits in the active deck: Rachid El Fatimy et al. (2016), PLOS Genetics Fig. 3B,
  [figure](https://doi.org/10.1371/journal.pgen.1006192.g003), CC BY 4.0, with 50 nm bar; Ke Li et
  al. (2018), PLOS ONE Figs. 3A, 5A, and 4D,
  [article](https://doi.org/10.1371/journal.pone.0200405), CC BY 4.0, cropped panels retaining 1 um
  or 2 um bars; Kristine M. Porter et al. (2012), PLOS ONE Fig. 1C,
  [figure](https://doi.org/10.1371/journal.pone.0034792.g001), CC BY 4.0, 1 um bar retained; Ban et
  al. (2000), RCSB PDB 1FFK [record](https://www.rcsb.org/structure/1FFK), CC0 1.0, rendered model.
  The slide explicitly distinguishes pigment uptake from bacterial engulfment. The deposited
  ribosome model is partial, as described in the slide notes.
- Peroxisome slide correction: OpenStax, _Biology 2e_, section 4.3, supports the concise account
  of peroxisomes as single-membrane compartments and their role in fatty-acid oxidation and
  hydrogen peroxide breakdown. The organelle contact statement is supported by "Peroxisome
  biogenesis, membrane contact sites, and quality control," _EMBO Reports_ (2019),
  https://pubmed.ncbi.nlm.nih.gov/30530632/. The plant-cell model identifies the Golgi apparatus,
  peroxisome, plasma membrane, and mitochondrion; dangling labels are restored as one instruction.
- Evidence-led edits remove the unsupported apple-seed fatal-dose count and qualify mitochondrial
  donation language. Poison Control and HFEA pages support those edits. The duplicate endocytosis
  lead now describes vesicle bulk transport. Three repeated placements and their examples remain.
  Sources. [Poison Control, "An apple a day keeps the doctor away, but what about the seeds?"](https://www.poison.org/articles/an-apple-a-day-keeps-the-doctor-away-but-what-about-the-seeds)
  and [HFEA, "Mitochondrial donation treatment"](https://www.hfea.gov.uk/treatments/embryo-testing-and-treatments-for-disease/mitochondrial-donation-treatment/).
  The ATP-yield estimate also follows the [NCBI Bookshelf account](https://www.ncbi.nlm.nih.gov/sites/books/NBK26894/).
- Retrieval restorations. Slide 68 uses the course-created endosymbiosis sequence for a
  sketch-before-reveal prompt; the evidence does not support an exact date. Slides 76-77 use the
  course-created chloroplast DNA/thylakoid schematic for the distinction between genome and
  membrane function. The December 24 entries below describe the recall art on slides 91 and 96.

### December 2026 course redesign placement notes

The existing CNX/OpenStax cilia SEM and cropped Haycraft et al. TEM are now on separate,
larger slides. Their pixels and source conditions are unchanged: the SEM retains its 5 µm bar;
the TEM has no visible scale bar. They are separate specimens, not a matched pair. The original
three-path imaging diagram is retained; inspect its labels at presentation size.

The `large-subunit-50s.webp` image is a **course-rendered** view of PDB 1FFK assembly 1, not
itself a deposited PDB image. Ban et al.'s PDB coordinate input is CC0 1.0; the local rendering
is course artwork. The contemporaneous production record is
`_temp/biol301_refresh/public/full/06D/notes.md`, slide 31; 22B uses the same asset digest.
Preserve the distinction in both decks. The local El Fatimy polysome crop remains soft; its
50 nm bar and original image are retained, and a higher-resolution or clearer evidence image
requires separate verification before substitution.

## Objective check 06D

Physical slide 4 keeps the two-cargo trace. Slide 5 shows the shared lumen route from the rough ER
through the Golgi and the split at its trans face. The branch to the lysosome passes through an
endosome. On the secretion branch, vesicle fusion opens the lumen to the cell exterior.

Students check their sketches, then predict where the route changes for a lysosomal enzyme with
normal ER entry and a missing Golgi sorting tag. Give 15 seconds to write and 15 to compare or
explain privately. Reveal the change at the trans Golgi, with more secretion and less delivery
to the lysosome in this model. Give 10 seconds to revise. Reuse ER entry in 22B and cargo sorting
in 25B.

Concept source. Bruce Alberts, Alexander Johnson, Julian Lewis, Martin Raff, Keith Roberts, and
Peter Walter, *Molecular Biology of the Cell*, 4th ed. (2002), ch. 13, "Intracellular Vesicular
Traffic." See "A Mannose 6-Phosphate Receptor Recognizes Lysosomal Proteins in the Trans Golgi
Network" and "Defects in the GlcNAc Phosphotransferase Cause a Lysosomal Storage Disease in Humans."
The soluble enzyme model uses normal ER entry and a missing lysosomal sorting tag. The nearby
section "Transport from the Trans Golgi Network to the Cell Exterior: Exocytosis" describes
release of soluble cargo when the vesicle fuses with the plasma membrane.

Artwork. [golgi-cargo-routes.drawn.svg](assets/lect06d-cells_3-organelles/golgi-cargo-routes.drawn.svg)
is an original BIOL 301 course schematic. Circles and diamonds repeat inside membrane profiles.
A small square identifies the tagged cargo from sorting at the Golgi exit through delivery.

### Live organelle diagnoses and identification

- At 80, students sketch all three envelope structures, match their metabolic jobs, and
  use slow peroxide clearance to choose a first suspect. Slides 63-64 and 79 supply the
  jobs and membrane context. The 85-second check replaces narration of the plant-cell
  comparison. Campbell *Biology*, 12th ed., concept 6.5, "Mitochondria and Chloroplasts"
  and "Peroxisomes: Oxidation," supports the envelope counts and jobs.
- At 91, every student matches nine animal structures and two leaf-cell compartments to their
  cues and writes each name and one job in order (165 s). Use the orientation on 9, the brief
  ER and Golgi examples, and the vacuole and metabolic figures to teach the clues and jobs
  first. Compare pairs for 30 s, then take 25 s to record and check the destination prediction
  if the Golgi stops recognizing the tag and secretion continues. Show the animal and sorting
  key at 92 (50 s) and the leaf key at 93 (20 s), then give 20 s to revise. The 5 min 10 s
  uses time from ER and Golgi examples and the organelle recap. Campbell *Biology*, 12th ed.,
  concepts 6.2-6.5, supports the structures and functions. The original course model supplies local shape
  and position clues for the lysosome and peroxisome. Those clues identify this depiction.
- At 96, replace the compartment recap with a 75-second digestion diagnosis. Both model
  cells receive cargo and hydrolases in the sac below the Golgi. Students explain the
  lysosome's loss of activity at pH 7 after a proton leak. Use 55 to teach why the lysosomal
  interior is acidic and distinguish this case from the sorting example on 5. The existing
  picture still supports comparison to the folded mitochondrial membrane during feedback.
  Alberts et al., *Molecular Biology of the Cell*, 5th ed. (2008), chapter 13, Fig. 13-36,
  supports confinement of acid hydrolases and proton pumping.

## December 24, 2026 course artwork

### [lect06c-cells_2-microscopy.djot](lect06c-cells_2-microscopy.djot)

- **06C:8.1.** The original BIOL 301 schematic
  [`microscopy-resolution.drawn.svg`](assets/lect06c-cells_2-microscopy/microscopy-resolution.drawn.svg)
  uses the particle and resolution values from 06C7. B doubles the displayed size of A with
  the features still blended. C matches B's displayed scale and separates the two features
  in a comparable fixed specimen. Show the three records after students commit to their
  choices at 06C7. The notes cue the live-frame and contrast explanations.
- **06C:35.1.** The BIOL 301 course team composed `tracheal-cilia-comparison.image.svg`
  from two micrographs of wild-type mouse tracheal epithelium by Maria E. Teves et al. (2014),
  *PLOS ONE* 9:e107271. The authors used separate preparations of the same tissue type.
  Panel A is a rectangular crop of the TEM axoneme sections and retains the 250 nm bar and
  red central-pair orientation marks. Panel B is a rectangular crop of the ciliated surface
  SEM and retains the 2 &micro;m bar. The course SVG adds A/B labels and repeats the printed
  scales outside the lossless crops. Students name a visual clue before the B reveal.
  [Figure 4C, TEM](https://doi.org/10.1371/journal.pone.0107271.g004),
  [Figure 3C, SEM](https://doi.org/10.1371/journal.pone.0107271.g003), and
  [article and CC BY 4.0 license notice](https://doi.org/10.1371/journal.pone.0107271).
- The former `openstax-sem-tem-interpretation.jpg` at 06C:35.1 combined OpenStax *Biology 2e*
  Figures 4.10 and 4.3(b), CC BY-NC-SA 4.0. It credited Louisa Howard and Katherine Connolly
  for the 100 nm-bar TEM and NIAID/NIH for the 1 &micro;m-bar SEM. The separate cilia surface
  and section teaching slides retain their own specimens and credits.
  [OpenStax section 4.1](https://openstax.org/books/biology-2e/pages/4-1-studying-cells) and
  [section 4.3](https://openstax.org/books/biology-2e/pages/4-3-eukaryotic-cells).
- **06C:52.1.** The BIOL 301 course team's `animal-cell-boundaries.drawn.svg` adapts the
  plasma membrane outline and folded mitochondrion from `animal-cell-section-guide.drawn.svg`
  at 06D:9.1 and 92.1. Its redrawn nuclear envelope has two traces around chromosomal DNA,
  with the gap widened for clarity. Students label four shared features in both cell types
  and check the DNA stain claim by tracing the plasma membrane and nuclear envelope during
  the key. Slide 53 turns to plasma membrane structure.
  [OpenStax *Biology 2e* anatomy reference](https://openstax.org/books/biology-2e/pages/4-3-eukaryotic-cells).
- The former `eukaryotic-cell-model.drawn.svg` remains as BIOL 301 course history. Page 46
  of the 2024 lecture shows the earlier multi-organelle animal cutaway. The course section guide
  below carries the larger organelle inventory.

### [lect06d-cells_3-organelles.djot](lect06d-cells_3-organelles.djot)

- **06D:9.1 and 92.1.** The BIOL 301 course team's `animal-cell-section-guide.drawn.svg`
  locates structures by number and function. Dots attached to rough ER cisternae and separate
  free ribosomes make the two locations comparable.
- **06D:11.1 and 93.1.** `plant-cell-section-guide.drawn.svg` carries over the key numbers
  and shapes for shared structures. It separates the wall from the plasma membrane and
  traces membrane lining and cytosolic continuity through the plasmodesmata.
- **06D:61.1 and 80.1.** `plant-cell-section-vacuole.drawn.svg` labels the central vacuole,
  tonoplast, and adjacent compartments. `plant-cell-section-metabolism.drawn.svg` locates
  the chloroplast, peroxisome, and mitochondrion in the same qualitative plant-cell model.
- **06D:91.1 and 96.1.** `animal-cell-section-recall.drawn.svg` uses the guide's anatomy in
  an unlabeled section. At 91 students compare structures and jobs, including a prediction
  about Golgi sorting, before checking both maps on 92-93. At 96 they use the visible
  profiles to locate the sac where digestion slowed. The key locates the lysosome below
  the Golgi and compares the membranes of a lysosome and a mitochondrion.
- These five original BIOL 301 sections use illustrative positions and spacing. The former
  `animal-cell-compartments.drawn.svg` and `plant-cell-compartments.drawn.svg` remain as
  course history. The archived 2024 lecture shows Pearson's angled or sectional cell maps
  on pages 6-7 and 83-87. Its separate TEMs at pages 55 and 72 have 5 &micro;m and 1 &micro;m
  bars, respectively. [OpenStax anatomy reading, sections 4.3-4.6](https://openstax.org/books/biology-2e/pages/4-3-eukaryotic-cells).
- **06D:71.1 and 71.2.** The original BIOL 301 section
  `mitochondrion-membrane-continuity.drawn.svg` lets students trace the intermembrane space
  into a crista without crossing either membrane. The matrix remains on the other side of the
  continuous inner membrane. The same model is reused at 14D:16.2. Students then find a
  comparable fold in `openstax-figure-4-14-mitochondrion.jpg`, the unchanged JPEG from the
  former `mitochondrion-structure-evidence.svg` composite. The image preserves the textbook
  labels and 200 nm bar. OpenStax adapted Matthew Britton's micrograph, credits Matt Russell
  for scale-bar data, and provides the figure under CC BY-NC-SA 4.0. The 2024 lecture used a
  different TEM with a 0.1 &micro;m bar alongside a Pearson cutaway.
  [OpenStax *Biology 2e* Figure 4.14](https://openstax.org/books/biology-2e/pages/4-3-eukaryotic-cells).
