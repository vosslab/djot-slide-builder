# Lecture 08 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## [lect08b-chap_27-microbiol.djot](lect08b-chap_27-microbiol.djot)

- Reading. OpenStax Biology 2e, Mary Ann Clark, Jung Choi, and Matthew Douglas (2018),
  section 22.1, "Prokaryotic Diversity," for habitat and diversity framing. Section 22.2,
  "Structure of Prokaryotes: Bacteria and Archaea," supports shape and cell walls. Section 22.3,
  "Prokaryotic Metabolism," for energy, electron-donor, and carbon-source categories. These
  sections do not source the lecture's genome-organization coverage. Section 22.5, "Beneficial
  Prokaryotes," supports the general use of bacteria in yogurt production, not a species-level
  metabolism claim.
- Figure. Replaced the prior slide 8 scale image with the recovered OpenStax Biology 2e Figure 4.6
  image from section 4.2. The visible citation identifies OpenStax and CC BY-NC-SA 4.0. The
  figure's printed caption is "Relative sizes on a logarithmic scale." The prompt asks students
  to interpret the two equal intervals from 100 nm to 10 micrometers; speaker notes work through
  100 nm to 1 micrometer to 10 micrometers as two factors of 10, or 100 times larger. This is an
  added scale-reading cue alongside the existing sections 22.1-22.3 and 22.5 reading.
- Activity. "Use Structure to Classify a Bacterium," 60 seconds individual commitment,
  90 seconds partner comparison, then revision and feedback. It adapts
  `problems/matching_sets/cell_biology/cellular_structures.yml` from the BPQ repository. The
  repaired prompt names fimbriae, sex pilus, and flagellum beside shuffled function choices;
  feedback keys attachment to fimbriae, DNA transfer to sex pilus, and movement to flagellum,
  with reasons and the reminder that a cell may lack any of these structures. The source's
  imprecise peptidoglycan entry was excluded. Transfer. "08B - Classify Bacteria From
  Cell-Wall Evidence," 2 minutes individual, 3 minutes with a partner, and 1 minute revision.
  The yogurt source challenge takes 2 minutes individual and 2 minutes partner comparison or
  solo revision. Posting is optional. It uses OpenStax 22.5 and Sfakianakis and Tzia (2014), whose
  review supports combined lactose-to-lactic-acid action by the named species, not that either
  species alone performs the full conversion. Barkley and Major (2018), Chapter 20,
  "Applying Information," informs the use of a new case.
- Source deck and oldviews. The 79-page 2024 PDF, including physical pages 3, 5-6, 11-15, 20-22,
  25-26, 31-34, 40-44, 54-57, 61-65, 71, 74, and 79. Legacy IDs retained for source tracking are
  Figures 27.1, 27-7b, 27-8, 27-12, 27-17, and Table 27.1. These are not OpenStax figure IDs.
  Existing figure assets and embedded credits remain. The single composed flagellum recovery
  from physical slide 46 keeps its labels, 1 um scale, micrograph, and Pearson credit. The
  chromosome/plasmid figure recovered from physical slide 64 / PDF page 64 keeps the 1 um scale
  and printed Pearson Benjamin Cummings 2008 credit. No blanket reuse claim is made.
- Visual source check and scale-bar recovery: the archived 2024 PDF, physical pages 11, 48, and 49,
  confirms that the imported micrographs had lost their scale bars. Cropped only the figure
  components from page 11 (crop x=50, y=7, width=315, height=221 at the 415 x 260 page basis),
  page 48 (x=108, y=13, width=200, height=207), and page 49 (x=99, y=13, width=218, height=207).
  Visual inspection confirms the three shape panels and their 1, 2, and 5 um bars; the aerobic
  prokaryote's respiratory-membrane pointer and 0.2 um bar; and the photosynthetic prokaryote's
  thylakoid-membrane pointers and 1 um bar. Native text retains panel labels and descriptions,
  bar values, and the clue to compare each cell with its own scale bar. The recovered figures show
  the same 2008 Pearson copyright credit carried by the prior image assets; it is also retained as
  a visible native citation. The files are stored as
  `assets/lect08b-chap_27-microbiol/shape-scale.jpg`,
  `assets/lect08b-chap_27-microbiol/respiratory-scale.jpg`, and
  `assets/lect08b-chap_27-microbiol/thylakoid-scale.jpg`. Scale-bar values are references, not measured organism or membrane
  dimensions. This is a conceptual morphology comparison.
- Fimbriae scale-bar recovery for one-based slide positions 43-44: cropped the figure areas from
  the archived 2024 PDF's physical pages 41 and 42, leaving out page 41's bottom paragraph. The
  first crop retains the fimbriae label and 200 nm bar; the second retains its fimbriae label,
  1 um bar, and printed 2011 Pearson Education credit. The first page crop has no visible credit
  in the retained figure area, so none was added. Slide 43 keeps the attachment concept: fimbriae
  help some prokaryotes attach to substrates or other cells. Slide 44 asks students to convert
  1 um to nanometers and consider why screen width alone does not give real size; speaker notes
  give 1,000 nm and five times the preceding 200 nm bar. The files are
  `assets/lect08b-chap_27-microbiol/fimbriae-scale-200nm.png` and
  `assets/lect08b-chap_27-microbiol/fimbriae-scale-1um.png`.
- The Great Salt Lake image remains. Replaced the unsupported 32% salinity claim with reported
  historical means of about 25% in north Gunnison Bay and about 12% in south Gilbert Bay. Source.
  [Utah Geological Survey, "Salt Crust at Great Salt Lake"](https://geology.utah.gov/map-pub/survey-notes/salt-crust-great-salt-lake/).
  The [Great Salt Lake Ecosystem Program](https://wildlife.utah.gov/gslep/about) attributes pink
  tint to halophile and algal pigments. Corrected the
  inherited cat-scratch association to *Bartonella henselae* using the
  [CDC, "About Cat Scratch Disease"](https://www.cdc.gov/bartonella/about/about-cat-scratch-disease.html).
  Source-slide-20's radiation example names *Deinococcus radiodurans*, consistent with the
  [NCBI MeSH entry](https://www.ncbi.nlm.nih.gov/mesh/68034301). The mycoplasma explanation
  reflects its lack of a cell wall, per [NCBI Bookshelf](https://www.ncbi.nlm.nih.gov/sites/books/NBK7637/).
- The inherited genome estimate was corrected to about 4.6 million base pairs for *E. coli*.
  At about 0.34 nm per base pair, its contour length is about 1.6 mm, roughly 1,000 times a
  1-2 um cell length. The viral-genome table remains historical. Its caption clarifies that the
  influenza value of eight counts RNA segments. Mitochondria and chloroplasts are identified as
  eukaryotic organelles with genomes, not prokaryotes. The old figure identifiers are not shown
  as live textbook references.
- A source chart on "Combine Energy, Electron, and Carbon Sources" remains with uncertain exact
  provenance and license. Wikipedia's "Microbial metabolism" is a terminology reference only.
  No reuse claim is made. The related single-figure recovery and preview preserve its original
  visible credit. Legacy embedded
  table/figure labels remain inside original artwork where they cannot be separated without
  changing the image.
- Source challenges use the named local passages and review. The [Sfakianakis and Tzia (2014)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5302305/)
  review explicitly supports the paired yogurt-culture claim. Source A (OpenStax 22.5) names yogurt
  production but not a species or species metabolism. The deck keeps old Google Slides links as
  archival references. Original question/reveal order, repeated image placements, humor, and
  classification activity remain. The 2024 source comparison did not establish animation
  behavior.
