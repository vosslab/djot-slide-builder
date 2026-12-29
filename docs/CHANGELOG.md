## 2026-12-28

- Prefer meaningful spoken commentary in classroom videos and reserve silent
  lab footage for demonstrations that earn the switch on visual evidence alone.

- Compare video motion with stills and classroom demonstrations. Separate
  audio quality from the teaching value of the soundtrack in video reviews.

- Add separate five-star ratings for topic relevance, production quality and
  added classroom value to the video guidance and Biochemistry 03 review.

- Describe the overall viewing experience in classroom video reviews and revise
  all ten Biochemistry 03 choices for instructors seeing them for the first time.

- Add ten video choices for Biochemistry 03 on protein structure and folding,
  with frame previews and instructor notes.

- Require the humanizer checklist before exporting video reviews and revise
  the Biochemistry 12 reviews for clarity.

- Use ASCII colons after Biochemistry 12 review labels and document the convention
  for future video reviews.

- Give Biochemistry 12 a second review page per video to explain why it complements
  the lecture. Keep PDF navigation compatible with earlier single-review decks.

- Explain what each Biochemistry 12 video adds beyond the lecture and use that
  meaning of lecture fit in future reviews.

- Give each Biochemistry 12 video review a plain-language opening and full
  sentences. Link directly to the blindfold and flower comparisons.

- Stage plain video review PDFs in `_temp/video_reviews/` and reserve `output/pdf/`
  for finished reviews. Clarify the caption download rate limit in Biochemistry 12.

- Separate the search overview from individual video reviews. Use six comparison
  bullets in the Biochemistry 12 deck and update PDF navigation and agent guidance.

- Revise the Biochemistry 12 review opener and video guidance to help the instructor
  assess a promising moment quickly and pass on the entire list when appropriate.

- Add a scientific evidence check before video selection and record the rejected
  Parkinson's screening interview for Biochemistry 12.

- Guide agents through broad video searches, transcript and frame checks, and
  comparison of finalists before building instructor review slides.

- Add ten photosynthesis video choices for BIOL 301 lectures 13 and 14 in a
  separate review deck with lecture placements and preview links.

- Add a separate Biochemistry 12 sensory systems review deck with ten video
  choices, lecture placements and frame preview selections.

- Validate YouTube storyboard redirects and use simple container annotations in
  the video search, storyboard and PDF review helpers.

- Prune parser error cases and test-helper fixtures. Simplify offline video discovery
  and PDF navigation tests while keeping the checks on real decks and disposable output.

- Guide [classroom video searches](CLASSROOM_VIDEO_GUIDANCE.md) by teaching purpose
  and encourage another search angle when results look alike.

- Add the bumbling biochemist to the [recommended channels](CLASSROOM_VIDEO_GUIDANCE.md#instructor-preferences)
  and flag production quality for review.

- Ask [video reviewers](CLASSROOM_VIDEO_GUIDANCE.md) to explain what students gain
  beyond the planned lecture and screen out narrated slide lectures.

- Replace the Biochemistry 04 and BIOL 301 06 video reviews with fresh choices.
  Show playback and estimated class time including the 90-second transition.

- Prefer over 5 and under 15 minutes of [classroom playback](CLASSROOM_VIDEO_GUIDANCE.md#compare-the-actual-videos)
  and suggest in-slide animated WebPs for visual sequences under 90 seconds.

- Prioritize [video searches](CLASSROOM_VIDEO_GUIDANCE.md#find-the-gaps-first) by
  teaching importance and remove TLC and paper chromatography from the Biochemistry 04 review.

- Move video review sources to `prototype/video_reviews/` and
  [report Djot files in disposable output](../tests/test_output_hygiene.py) before cleanup.

- Add [clickable frame previews](CLASSROOM_VIDEO_GUIDANCE.md#build-the-review-pdf)
  to video review PDFs so instructors can screen framing directly from the index.

- Use the course title slide and `theend` layout in [video review decks](CLASSROOM_VIDEO_GUIDANCE.md#instructor-review-decks).

- Give each [video choice](REPO_COLOR_PALETTE.md#classroom-video-reviews) a matching
  index strip, video header and teaching guide header.

- Expand [classroom video review](CLASSROOM_VIDEO_GUIDANCE.md) to 10 to 15 candidates
  with a visual index and guidance on selecting hands-on excerpts.

- Focus [BIOL 301 Lecture 06 video searches](CLASSROOM_VIDEO_GUIDANCE.md) on how light
  microscopy changes what students can see.

- Prioritize sections taught in class and check narrated diagrams for scientific accuracy
  in [video reviews](CLASSROOM_VIDEO_GUIDANCE.md#compare-the-actual-videos).

- Clarify [BPQ updates](slide-specs/BPQ_PROBLEMS.md#refresh-an-existing-vote) for new
  wording, artwork and draws, including backup recovery and shared worksheet figures.

### Features

- Add speech and handwriting checks to [classroom video review](CLASSROOM_VIDEO_GUIDANCE.md#compare-the-actual-videos).

- Document [paired video review slides](CLASSROOM_VIDEO_GUIDANCE.md#instructor-review-decks)
  and ask reviewers to check what an animation actually shows.

- Keep [locally known videos](../slide_lib/find_classroom_videos.py) visible in search results with a
  `known_id` flag. Consolidate rolling captions into timestamped paragraphs for review.

- Organize [video sources by teaching purpose](CLASSROOM_VIDEO_GUIDANCE.md#sources-by-teaching-purpose)
  and add specialist leads for molecular animation, lab methods and biostatistics.

- Add [classroom video guidance](CLASSROOM_VIDEO_GUIDANCE.md) and a
  [video finder](../slide_lib/find_classroom_videos.py). Agents check existing coverage,
  research gaps, [review timestamped captions](../slide_lib/review_youtube_video.py)
  and hand the instructor a consistent shortlist.

- Refresh a [BPQ question and answer](slide-specs/BPQ_PROBLEMS.md#refresh-an-existing-vote)
  from a saved MC record with `bpq-refresh`. Preview before writing. Keep instructor notes
  and follow-up slides when changing the variant, data or diagram.

- Trial three [BPQ biochemistry problems](../prototype/bpq_biochemistry.djot) and record
  [conversion gaps](../prototype/SLIDE_DEVELOPMENT_NOTES.md#three-bpq-biochemistry-trials)
  for MathML, styled data tables and pathway readability.

- Add [BPQ authoring guidance](slide-specs/BPQ_PROBLEMS.md), editable HTML conversion with
  `bpq-text` and selected HTML artwork capture with `bpq-figure`. Split three Lecture 04C
  gel activities into local includes and add a [worked pea chain](../exemplars/bpq_activity.djot).

### Fixes and Maintenance

- Label 2-phosphoglycerate, PEP and water in the [enolase loop](../biochem/LECT05/djot/assets/lect05b-enzymes/enolase.animated.webp)
  with Ferrum's `molecule_names`. The product names appear after the atoms settle.
  Tighten the Ferrum canvas around the full motion and labels on slide 28.

- Keep short WebP frames visible in the ODP's GIF fallback without adding their
  rounding delays to the rest of the animation.

- Refresh [enolase on 05B slide 28](../biochem/LECT05/djot/assets/lect05b-enzymes/enolase.animated.webp)
  with Ferrum's bond accents. The hashed C2-H wedge stays visible during compression.
  Orange marks the breaks and a blue spiral follows the new O-H bond in water.

## 2026-12-27

### Additions and New Features

- Add an [eight-slide glycolysis trial](../prototype/glycolysis_motion.djot) using Ferrum 26.12.
  Track carbon through steps 4 and 5 and phosphate through steps 9 and 10. The
  [animation gallery](ANIMATION_GALLERY.md#glycolysis-steps-4-and-5) links both loops and
  their editable reaction sources.

- Document the short format for Learning Objectives and Key Takeaways with a microscopy
  example and a humanizer checklist in
  [LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md](slide-specs/LEARNING_OBJECTIVES_AND_KEY_TAKEAWAYS.md).

### Fixes and Maintenance

- Use Ferrum's pose-to-pose animation for [enolase on 05B slide 28](../biochem/LECT05/djot/assets/lect05b-enzymes/enolase.animated.webp).
  The two orange bonds shorten together before they break. The carbon skeleton stays
  still as the double bond forms and water moves away.

- Redraw the sulfur and side-chain comparisons in [Biochemistry 02E](../biochem/LECT02/djot/lect02e-ch3-amino_acids.djot)
  with Ferrum 26.12. Animate water loss by enolase and show the two-carbon glyoxylate product
  in the [05B transferase question](../biochem/LECT05/djot/lect05b-enzymes.djot).

- Place ATP labels beside the highlighted phosphates, align glycolysis and peptide
  structures, and use Ferrum highlights for hydrogen uptake in NAD and FAD and ring
  bonds in eicosanoids. Label the three RNA bases directly. Retire the explicit hydrogen
  workarounds for crowded labels and update the [drawing guide](../biol301/chemistry/README.md).

- Regenerate BIOL 301 chemistry figures with Ferrum 26.12, including Haworth projections,
  ATP, glycolysis, RNA, chlorophyll and phospholipase C. Use native highlights, check ordinary
  renders for missing bonds, and refresh the [figure audit](active_plans/audits/biol301_illustration_review.md)
  and course credits.

- Refresh [CODE_ARCHITECTURE.md](CODE_ARCHITECTURE.md) and [FILE_STRUCTURE.md](FILE_STRUCTURE.md)
  with the speaker notes and PDF export paths, course directories, and lecture artwork recipes.

## 2026-12-26

### Additions and New Features

- Keep raster artwork in standalone files and SVG artwork vector-only, including repairs to
  active BIOL 301 raster wrappers. Use standalone WebP for the two Ferrum handoff screenshots.
- Review BIOL 301 artwork across 99 masters. Correct misleading scientific diagrams, generate
  supported 2D structures with Ferrum, and keep chemistry recipes with their lectures. The
  [illustration review](active_plans/audits/biol301_illustration_review.md) records outstanding
  chemistry. The [scientific illustration standard](slide-specs/SCIENTIFIC_ILLUSTRATION_STANDARD.md)
  specifies source records, sugar codes, and visual checks. Use independent scientific and visual
  reviews of slide-size proofs to confirm repairs and document any remaining local limitations.
  [Illustration verification plan](active_plans/active/biol301_scientific_illustration_plan.md#verification-and-completion)
- Revise the BIOL 301 microscopy, enzyme inhibition, ATP and telomere lessons for a general
  biology audience. Introduce terms through the figures and keep specialist detail in notes.
- Teach contrast and resolution in BIOL 301 Lecture 06C. Students justify two choices before
  the slide demonstrates each comparison. They correct a pollen claim and use new measurements
  to compare two microscopes. Add a lab caption exercise and key in
  [READ_CONTRAST.md](../biol301/practice/READ_CONTRAST.md).

### Fixes and Maintenance

- Prune duplicate ODP import and export checks. Verify answer reveals in the exported slide
  and keep raster examples out of the successful vector export test.

## 2026-12-25

### Additions and New Features

- Revise 20 BIOL 301 lecture decks and 10 figures following the content currency audit.
  Update microscopy evidence, inhibition kinetics, ATP accounting, and telomere processing.
  Add student practice and an instructor key for comparing inhibition curves.
  [biol301_content_currency.md](active_plans/audits/biol301_content_currency.md),
  [READ_INHIBITION.md](../biol301/practice/READ_INHIBITION.md).

- Add selected Campbell edition highlights from 8e through 13e to the BIOL 301 content currency
  audit, with local instructor source paths and newer biology book checks.
  [biol301_content_currency.md](active_plans/audits/biol301_content_currency.md)

## 2026-12-24

### Additions and New Features

- Give BIOL 301 live slides shorter labels and questions, with walkthroughs, response times, and
  feedback cues in speaker notes. Preserve the scheduled teaching and all 235 objective
  opportunities across 63 academic decks. Use the native reference layout on 90 study slides,
  up from 31. Add the instructor skim at `output/biol301_lecture_visuals.html` with selected
  projection slides, figures, and earlier slide text.
- Add nine BIOL 301 evidence diagrams on 04E22, 06C8, 07D11, 13C3, 16C5, 23B5, 23C3, 25C4, and
  26C7. Bring the artwork gallery to 194 figures in 220 placements. The offline instructor reader
  now has 31 figures, and the student handout has 25 figures for its 78 questions. Across both
  updates, ten original illustrations support the new checks.
  [Course artwork](active_plans/workstreams/biol301_open_lecture_content.md#course-artwork)
- Give students a planned response and diagnostic feedback for all 235 BIOL 301 objectives. Add
  78 checks in 48 decks for the 77 objectives previously rated Partial and the 11C glycolysis
  objective previously assigned for study. Revise 139 existing slides in 51 academic masters,
  including updates to 15C, 16B5, and the 14E image description. Add debriefs to the teaching
  guide and the **New check delivery** filter to `output/biol301_lecture_alignment.html`. See
  [OBJECTIVE_REVIEW.md](../biol301/OBJECTIVE_REVIEW.md) for source coverage.
- Add the offline `output/biol301_lecture_questions.html` with 78 questions grouped by lecture day,
  21 figures, and learner-controlled feedback. Add 12 independent Thursday figure handouts with
  selected observations and source links in `output/biol301_thursday_figures.html` and
  `output/pdf/biol301_thursday_figures.pdf`. Keep the editable
  [lecture questions](../biol301/practice/lecture_questions.html.in) and
  [Thursday figures](../biol301/practice/thursday_figures.html.in) with the course.
- Add five drawings for the new checks on xylem, RNA, bilayer packing, glycolysis carbon tracking,
  and Tyr-tRNA charging. Bring the gallery to 185 figures in 211 placements and reconcile 1,405
  image placements across the academic and writing masters. Compare equal K+ crossings through
  the open channel with ATP-driven inward transport on 09C:22. See the
  [artwork plan](active_plans/workstreams/biol301_open_lecture_content.md#course-artwork).
- Add 92 BIOL 301 visual checks, with 91 drawn from 57 academic decks and one standalone cAMP
  exercise. Open the self-contained student packet at `output/biol301_visual_checks/index.html`
  and find 57 editable SVGs in `output/biol301_visual_checks/editable-figures.zip`. Correct the
  11C solid C2-O wedges to show the (2R) configurations of 2-PG and 3-PG in the lecture and
  practice figures. [Editable student packet source](../biol301/practice/visual_checks.html.in)
- Review 235 learning objective bullets across 63 BIOL 301 lectures. Revise teaching in 55
  masters and fit existing figure activities in two others. Add 77 optional instructor questions
  with short keys beside Partial ratings in the unit reviews and offline reader. Pair the 22D
  A-site prediction with illustrated feedback and carry the result through the Glowzyme assay
  into the separate 22E cell-count case. Add 21 lecture SVGs, bringing the gallery to 180
  figures in 206 placements. Reconcile 1,403 image placements across the academic and writing
  masters. See [OBJECTIVE_REVIEW.md](../biol301/OBJECTIVE_REVIEW.md).
- Revise slide wording across all 73 BIOL 301 masters so Learning Objectives name what students will
  do and Key Takeaways state what the evidence shows. Add five missing closing slides and revise
  16B5's existing summary in place on slide 29. The deck remains at 30 slides.
- Adopt 12 BIOL 301 protein structure studies on 13 existing slides in 12 decks across 11 lecture
  days. Add six oral feedback prompts and seven optional click reveals. Update the artwork
  collection to 159 files and use the 13D8 Photosystem II cutaway in the existing 18-check figure
  guide and ZIP. Add the tagged `student-questions.pdf` and answer the 12 follow-up questions in
  the instructor key and gallery at `output/biol301_structure_studies/`. See the
  [workstream plan](active_plans/workstreams/biol301_open_lecture_content.md#protein-structure-studies).
- Add the 09C:18 pump binding-site comparison from 3WGU and 2ZXE, and clarify schematic ion
  occupancy across the six Goodsell-derived pump steps. Add site data to the source ZIP and update
  the student handout to compare binding before the cycle and method.
- Add the coordinate-based 09C18 offline self-check to the packet. In class, allow 15 seconds
  to write and 15 to compare before revealing feedback on slide 09C:18. The offline check is
  self-paced, with learner-controlled feedback. The packet has 18 checks, a six-page figure
  guide, and 18 SVGs in its figure ZIP.
- Refresh BIOL 301 artwork with 147 figure files in 170 placements across 164 distinct slides in
  39 academic decks and 22 lecture days. The files include 143 drawn SVGs, three SVGs with embedded
  images, and one retained JPEG.
  Use matched sarcomere views to compare overlap, paired tracheal cilia micrographs to distinguish
  surfaces from sections, and ribosome density views to compare resolution. Add the offline gallery
  `output/biol301_artwork/index.html` and `output/biol301_artwork/editable-figures.zip`.
- First release the protein structure studies as a standalone set at
  `output/biol301_structure_studies/`, with an offline gallery comparing 12 drawings with their
  Goodsell projections, a 12-question PDF with a two-page key, and a ZIP of 12 editable SVGs,
  notes, and projections.
- Illustrate six sodium-potassium pump steps in 09C:12-17 from five PDB-based conformations,
  with pauses before Steps 3 and 5. On 09C:11, compare K+ movement through the channel and pump
  under the same gradient at 0 mV and identify which arrow needs ATP. Add
  `output/biol301_artwork/protein-schematics.pdf` and
  `output/biol301_artwork/pump-sources.zip`. See the worked 8D3W recipe in
  [BIOCHEMISTRY_IMAGE_TOOLS.md](slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md).
- Record the BIOL 301 independent design and evidence review. Retain suitable noncommercial figures
  and reconcile 1,387 placements across the 73 academic and writing masters with 1,171 distinct
  asset hashes and 1,288 evidence components. See the
  [workstream plan](active_plans/workstreams/biol301_open_lecture_content.md#course-artwork).

### Fixes and Maintenance

- Use the same photosynthesis atom-route figure in slides 14D18, 14E14, and 16C30 and the offline
  14D18 self-check, figure guide, and figure ZIP. Trace the carbon and oxygen routes separately.
  On 16C30, use the carrier arrows to predict what happens when NADPH delivery stops.

## 2026-12-23

### Additions and New Features

- Add seven on-slide BPQ checks with figures across all three BIOL 301 units. Add original drawings
  for evaporation, the 12C4 gas-in-dough-and-water schematic
  `gas-in-dough-and-water.drawn.svg`, and the proton challenge and correction. Link the optional
  [proton-flow practice](../biol301/practice/TRACE_PROTON_FLOW.md) and its key.
- Follow the BIOL 301 BPQ pilot with six original checks based on textbook learning targets. Add a
  chloroplast label drawing, timed teaching cues, and source notes. Revise two confocal diagrams,
  the integrin linkage drawing, and the synapse drawing to support the checks.
- Extend the BIOL 301 illustrated checks with one adaptation from Neil R. Voss's Biology Problems
  and three original textbook-inspired cases. Add three shared BIOL 301 course drawings for
  isoleucine feedback, respiration, and chloroplast routes. Revise the course branch diagram and
  two photosystem II drawings, and display synapse feedback beside the diagram on a click. Add
  offline self-checks, an editable figure archive, a figure guide, and separate student and key
  sheets in `output/biol301_knowledge_checks/`.
- Add 12 BIOL 301 Thursday figure-reading exercises using research graphs tied to the day's lecture.
- Record the instructor's graphical literacy preference and document a worked figure-reading
  activity in the [slide pedagogy guide](slide-specs/PEDAGOGY_GUIDE.md#read-a-research-graph).
- Show origin opening and helicase loading in BIOL 301 Lecture 18C. Refresh the later
  fork loop and the one-turn comparison while keeping the practice edition separate.
- Link the tagged 12-page question-only Thursday figure packet, with graph descriptions and selected
  readings, under **Printable companions** and its individual pages by date in the local instructor
  calendar. The [BIOL 301 teaching guide](../biol301/SPRING_2027_TEACHING_GUIDE.md) links to the optional
  [rice enzyme pH practice](../biol301/practice/READ_A_FIGURE.md).
- Require BIOL 301 students to run their chosen W2 paper through Paper snapshot. The instructor
  checks the submitted paper with the same tool.
- Review all 99 BIOL 301 Djot masters and revise slide text for shorter sentences and a direct
  teaching voice.
- Integrate a portable concept-map gallery into `concept-maps`, with CSV copies, verified
  article links, definitions, and clear course and archive text.
- Move 24 worked BIOL 301 W1 abstract maps and their glossaries into the Djot writing materials. Document Concept Map Maker import and rendering steps, and expand the tomato example's method and finding branches.
- Separate local production notes from public course credit text.
- Tighten 20B's matched-year USDA comparison, 20C's historical calculation, and W7's
  concentration reasoning.
- Check all 99 BIOL 301 ODP/PDF pairs, capacity, and links; refresh the teaching guide.

- Add Paper snapshot to BIOL 301 W2 paper screening and record its planned instructor use.
- Replace writing-series student examples and proprietary figures with native journal byline puzzles,
  original course diagrams, and graph-reading practice.
- Extend `devel/figure_credits.py` to cover ten numbered writing decks alongside academic decks.
- Clarify the Photo 51 timeline and Franklin and Gosling's roles; add Floc'h et al.'s
  *D. radiodurans* micrograph, and repair the 05C sugar comparison and 21C tRNA diagrams.
- Revise 23E matched treatment contrasts to distinguish the observed differences from evidence of
  treatment causation.
- Add 20 original BIOL 301 diagrams and revise two chloroplast drawings across 11 decks. Replace
  21 noncommercial image placements, illustrate eight additional slides, and update three placements
  with the revised drawings. In one comparison, students distinguish skipping an internal exon
  from changing where the transcript ends.

- Add component-level `biol301/artwork_evidence.tsv` records connecting reused figures to original
  artwork, public-domain status, and Creative Commons license evidence.
- Revise three BIOL 301 student/instructor practice pairs and the reading map, with four printable
  companions for course use.
- Refine BIOL 301's 04D bilayer chemistry and 07B cytoskeleton figures, and share a 13B/14C
  thylakoid diagram that distinguishes lumen from stroma.
- The first pass refreshed 63 academic and 26 intro/announcement source decks with ODP/PDF pairs.
  The first-pass academic set had 3,623 slides, including 3,617 visible slides.
- Coordinate the 63 academic BIOL 301 decks across 25 academic dates as one Open Lecture Content
  workflow. Keep the course scope, teaching voice, and active learning together in the
  [workstream plan](active_plans/workstreams/biol301_open_lecture_content.md).
- Map the general biology chapter sequence from the BA-BS Committee's Campbell-to-OpenStax
  crosswalk, including its LibreTexts labels and source notes
  ([chapter mapping](../biol301/GENERAL_BIOLOGY_CHAPTER_MAPPING.md)).
- Add a calibrated microscopy question that has students estimate yeast cell width from the image
  ruler, then distinguish what one image measures from what it cannot show.
- Add a gene-expression question that asks students to use output under two conditions as evidence
  for a claim and separate the observed pattern from an interpretation about direct binding.
- Generate per-deck image credits and a local placement audit from reviewed evidence with
  `devel/figure_credits.py`.
- Generate standalone public HTML credits from the same vetted content as per-deck Markdown; review
  titles and check privacy across both outputs.
- Build a standalone local 73-deck BIOL 301 image-credit snapshot at
  `../output/biol301_image_credits.html`, with durable source notes.
- Add seven Protein Structure Animator views across BIOL 301 decks 04E, 05C, 18D, 21B, 21C, and 25B.
- Provide an offline browser viewer for 12 structures, with seeking and half-speed playback.
- Add a prediction prompt before revealing GFP location; add click feedback to DNA and tRNA, and
  correct the DNA highlight to a band.
- Package the rebuildable 12-view classroom player as a tested offline ZIP with attribution.
  `biol301/practice/make_molecules.py` reproducibly builds the existing two-page study sheet,
  offline player, and ZIP; the 12 structure clips remain separate from the replication fork.
- Add a 14-second 18C replication-fork schematic with a prediction, a separate video with
  comparison moments at 7.7 and 10.4 seconds, and printed feedback.
- Add printable and paused 18C comparisons using two same-scale views from the reviewed edition, keeping the exercise stable as animator timing changes.
- Add a two-page student still-frame sheet with six paired observations from the seven adopted
  molecules, linked alongside the offline player in the instructor calendar.
- Make observations on the two-page molecule sheet readable in grayscale, with color as a secondary
  cue.
- Record BIOL 301's third-course general-biology level, course voice, natural-science emphasis,
  and balance with human-health examples in [human guidance](HUMAN_GUIDANCE.md).
- Mapped the academic sequence to OpenStax Biology 2e. Added 63 student case prompts with a
  separate instructor key, including 22 BPQ cases. The cancer sequence teaches nine capabilities
  and compares checkpoint blockade with CAR T-cell therapy for students in the third general
  biology course. See the
  [instructor inventory](../biol301/SPRING_2027_INVENTORY.md) and
  [teaching guide](../biol301/SPRING_2027_TEACHING_GUIDE.md).
- The first-pass image inventory had 84 DNA SVGs and 1,900 academic figure placements, of which
  1,889 were visible.
  The local figure index, `../output/biol301_spring_2027_figures.tsv`, records credits and source
  matches. The OpenStax Biology 2e textbook is licensed CC BY-NC-SA 4.0; slide figures and other
  sources have separate terms. Check each source's terms before reuse.
- The first-pass table inventory had 208 native tables across 202 visible pages. The wording review
  kept intentional `REPLACEME` prompts.
- Prepare the active BIOL 301 slide sources for the Spring 2027 course.
  Replace editorial status labels across the active slide sources. Keep all 260 announcement
  `REPLACEME` tokens and flag one unconfirmed video due date on hidden slide 18B74.
- Normalize 63 academic cover headings to `Chapter N` or chapter ranges while keeping the
  OpenStax chapter numbers unchanged.
- Add shared, course-drawn contact and channel art.

### Fixes and Maintenance

- Check that a missing icebreaker in the second deck leaves both decks unchanged and saves no
  shared weather image.
- Correct the 22B Dead Sea slide credits and tighten the radiation micrograph caption. Keep
  `A-C(=O)-OH` together on one line in 04E's paired peptide-bond comparison tables.
- Document that the 26 BIOL 301 introduction and announcement exports contain course-only links
  and meeting access and should stay private.
- Use a self-contained DNA synthesis deck for the README build and built-in lint examples.
- Correct the 12B electron-transfer diagrams. Show Complexes I and II feeding coenzyme Q separately,
  with electrons from succinate passing through bound FAD in Complex II.
- Clarify the 16B autophagy restoration check and the 16C C4 and CAM photosynthesis tradeoffs.
- Align the E, P, and A labels in the 22D ribosome recap and give the amino-acid-bearing A-site tRNA
  the UCU anticodon.
- Replace 06D and 08B links to historical shared class slides with peer checks, preserving
  instructor links.
- Clear obsolete scratch renders, builds, and caches while retaining unique archived sources
  and provenance.
- Correct the 13C isotope-evidence comparison and place 22B's ordered protein-packing study in sequence. Improve image placement in 04E, 09B, and 19B.
- Stop credit refresh when obsolete generated deck reports remain in the destination.
- Make all 11 molecule drawings visible in 11C matching sets.
  Letter each drawing at projection size across three matching pages, followed by three
  corresponding keys, instead of relying on alt text for identification.
- Correct replication and tRNA diagrams in 18C and 21C.
  Fix 18C replication-band positions and pair the old/light strands in its duplexes. Reconnect
  both molecular ends of 21C tRNA, joining alanine to the CCA end and the anticodon to its partner.
- Improve table fit, fimbriae cropping, and habitat attribution.
  Reflow columns in 07B and 08B, crop 08B's fimbriae panel B while keeping its 200 nm scale bar
  intact, and correct the cited habitat distinction in 22B.

- In BIOL 301, qualify 11B's cat temperature-response curve as an illustration, put bread-dough evidence before the fermentation pathway in 12C, and defer 13B's full oxygen-source pathway diagrams until after 13D's isotope evidence.
- Give 22B one concise live route, with an image-based ribosome task and an independent reasoning check; keep the optional history and research gallery for later study. Timing remains a planning estimate, not a measured result.
- In BIOL 301 17C's T2 Phage in Context, complete all captions, use white sequence numbers for stronger contrast, and shorten the surrounding paragraph to make room for the notice.
- Put citations below the border on shared reference slides; nine BIOL 301 pages passed the pilot.
- Correct four big-image captions by removing stray periods after question marks.
- Correct T2 positions within the 17C cell.

- Rebuild BIOL 301 chromatin comparisons from four editable SVGs informed by PDB 1KX5.
  Show acetyl groups only after acetylation. Credit the separate Goodsell nucleosome in 18D
  and 24C and correct the 22D hemoglobin artwork to OpenStax Figure 3.26.
  Group the first-pass set of 1,600 distinct academic images for
  [Open Lecture Content](../biol301/SPRING_2027_INVENTORY.md#open-lecture-content).

- Update the enolase trial with a brief pull, synchronized bond change, and curved water departure while keeping phosphate fixed.

- The biochemistry closeout below is a checkpoint. Later cleanup added 12 Servier SVGs and three BPQ gel questions with a separate student handout, repaired title metadata and scientific escapes, and updated the [image replacement checklist](slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md). The image catalog now records 2,009 placements across 1,558 unique images. Both current course reviews cover 150 course pairs and 6,351 slides, 4,096 source image references, 271 interaction pages, 274 click steps, and 124 PDFs under 1 MiB: [BIOL 301 review](../biol301/SPRING_2027_BASE_REVIEW.md) and [Biochemistry review](../biochem/SPRING_2027_BASE_REVIEW.md). The full pytest suite passed all 10,250 tests after repairs.
- Clarify image delivery guidance for Ferrum scratch builds, student-safe and instructor-reveal BPQ gel materials, and animation size. Record two optional 9-second WebP reaction trials with directional lightning cues for net heat release and uptake.
- Escape scientific symbols in the slide sources so they render correctly.
- Restore enlarged arrow labels in BIOL 301 W1 and W3.
- Fix animated WebP-to-GIF timing drift with cumulative frame rounding, keeping the 160-frame loop
  at 10.0 seconds instead of 9.6 seconds.
- Preserve the translucent GFP barrel in the GIF with a clear background and bounded frame delays.
- Preserve hand-cropped 05D figures by directing fresh RDKit output to `--output-dir`.
- Synchronized shared style guides, tests, and repository support files from the starter template.

### Removals and Deprecations

- Prune duplicate parser and export cases, repetitive file-format combinations, and tests tied to
  generated filenames or terminal styling.
- Remove `--require-native`, `--native-executable`, and `--native-argument` from lint and drop the
  Jotdown dependency. Use `source source_me.sh && python3 deck_tools.py lint SOURCE...` to check
  deck masters, includes, layouts, image references, and hyperlinks.

### Decisions and Failures

- Replace the earlier optional short routes with one slide set per topic. Use fictional examples
  in 17B.

### Developer Tests and Notes

- Exercise the real figure-credit CLI and check that public reports omit hidden artwork, unresolved composite parts, and private source, recipe, and review details. Correct the affected artwork recipes and credits.
- Build and verify all 99 BIOL 301 slide decks.
  At this checkpoint, native lint covered 3,340 ODP slides and 41 hidden slides across 99 decks.
  The 198 ODP/PDF files include 3,299 PDF pages and ten writing decks. Fit advisories across
  three layouts were nonblocking.
- Connect 05C's base-pair and backbone schema, and label 18D graph axes with units.
  Add the initial slide reflow for these changes.
- Test that public figure credits omit hidden slides, private notes, and partly cleared images.
  Keep the remaining rebuild checks local to this review.

Biochemistry course closeout checkpoint:

- Repair 117 failed metafile conversions on 82 physical slides across 14 BCHM decks by rebuilding diagrams and using existing figures, native equations, or text as appropriate.
- Re-export both courses: 150 ODP files and 6,351 slides. Record 268 interaction pages (139 multiple-choice and 129 with `=> appear`, including two hidden pages) and 271 click steps. All active prompt clicks have zero banners. Single-panel answer lists reveal independently of their prompt.
- At this checkpoint, native lint covered 150 sources, 6,351 slides, and 4,094 images. Actual open flags were 1,208 for BIOL 301 and 740 for BCHM. Capacity diagnostics across all 38 folders returned status 1 and recorded 576 BIOL and 258 BCHM concerns. All 15 BIOL and 27 BCHM lecture PDFs were flat. Five BIOL and six BCHM PDFs exceeded 1 MiB.
- At this checkpoint, the image assessment recorded 2,009 placements (1,949 content, including five hidden, and 60 announcements) across 1,557 exact-byte images. The earlier 1,967-placement/1,519-image count was a prior snapshot; the three artwork maps still covered 338 placements on 262 slides in 41 decks. Two additional matched &Delta;G prediction diagrams on 05C slides 28-29 used the existing `svg-creative-tools` recipe and sat outside those maps. See the [05C notes](../biochem/LECT05/djot/SLIDE_DEVELOPMENT_NOTES.md).
- Record the GroEL quality-82 animation at 22,911,008 bytes, down from 76,006,976, with 500 distinct 640 x 640 frames over 20 seconds. Five sampled views have MAE 1.74-1.90 /255, with minor smoothing; fresh native replay is byte-identical. Keep reaction movement optional, and retain the 05D G6P/G1P exercise and solo/peer revision.

## 2026-12-22

### Additions and New Features

- Stage animated WebP opening frames in a temporary ODP copy for static PDF export while preserving
  the authored ODP animations.

- Optimize SVG-heavy deck exports while retaining source SVGs: meiosis fell from 3,483,364 to
  844,398 bytes and polyploidy from 6,711,476 to 1,043,756 bytes.

- Refresh Spring 2027 BCHM artwork across 36 content decks with 134 placements on 122 slides: add four PDB-based WebPs, 34 CDML/SVG pairs, and 64 toolkit SVGs. Deliver GroEL as a separate aid and record source and keep decisions for all 45 decks.

- Document the 20-second GroEL viewing aid and optional energy-focused reaction-motion classroom trials, including G6P equilibrium curves and reproducible local WebP generation.

- Renew carbohydrate artwork in lectures 08B, 08C, 08D, 09B and 09B2. Record 126 placement changes across 72 slides, restore 39 original 08B placements, and verify the 89-page proof and all 170 page images.

- Recover the nine Spring 2027 imports: both courses now have complete 63/63 and 49/49 lecture coverage, plus 38 announcement skeletons. Add the biochemistry image-tools guide and an animated-WebP review folder.
- Complete the reaction-artwork pass across 78 placements, and update the biochemistry artwork records with 49 content decks and 12 skeletons. The assessment snapshot then recorded 1,967 image placements across 1,519 distinct images by SHA-256; later activity repair changed the inventory.

## 2026-12-15

### Fixes and Maintenance

- Use plain language for Learning Objectives and Key Takeaways. Fill in missing objectives and
  takeaways in numbered content decks, with objectives on slide 2 and takeaways one slide before
  the end.
- Show THE END in Biotechnology 04B and add the missing closer to Genetics 07A2.

## 2026-12-11

### Additions and New Features

- Regenerate the 24 BIOL 301 PDFs, SVGs and bookmarked packet with larger
  arrowheads matched to each map's palette. Compare the four styles in
  `output/concept_maps/arrowhead_styles.png`. Add the arrowhead name to
  `typography_report.csv`. Check all 818 rendered arrowheads against the
  target bubbles and connecting words.

- Rebuild all 24 BIOL 301 maps and the bookmarked review packet with Atkinson
  Hyperlegible Next and IBM Plex Sans Condensed from Concept Map Maker. Verify
  embedded fonts, selectable words, margins and spacing. Save the before and
  after print sizes in `output/concept_maps/typography_report.csv`. The earlier
  layout and routing comparisons describe the previous font set.

- Regenerate the 24 BIOL 301 PDFs and matching SVGs with Concept Map Maker's new
  branch placement and arrow refinement. Record the print checks in
  `output/concept_maps/layout_report.csv`, the comparison in `routing_report.csv`
  and three examples in `arrow_comparison.pdf`.
  Combine this batch in `output/concept_maps/BIOL301_W1_concept_maps.pdf`
  with one bookmark per abstract for review.
- Resolve the conflicting batch instructions in this log and the usage guide.
  Document CMM's local preview, selectable PDF text checks and SVG output.

- Delegate the worked-example checks, rendering and depth report to Concept Map Maker.
  Keep PDF as the default for `./deck_tools.py concept-maps` and add `--format svg`
  and `--format both`. Move the graph tests to Concept Map Maker with the checks.
- Regenerate 24 BIOL 301 Letter PDFs with Concept Map Maker's refinement pass.
  Save the print measurements and a one-time before-and-after comparison in
  `output/concept_maps/layout_report.csv` and `output/concept_maps/refinement_report.csv`.
- Add `./deck_tools.py concept-maps` to check the worked CSVs, run local Concept Map Maker
  and regenerate the BIOL 301 Letter PDFs and a report of bubble counts by depth.

- Add 24 worked BIOL 301 abstract maps as importable Concept Map Maker CSVs. Each completed
  map has at least 30 concept bubbles and a separate glossary of ten difficult, abstract-specific
  terms. The index links to the source abstracts and records four entries without maps.
- Render the 24 worked BIOL 301 abstract maps through the local Concept Map Maker API. Save
  SVGs and one-page vector PDFs and check the SVG arrows and PDF text bounds.
- Reflow the 24 BIOL 301 maps for US Letter PDFs with 0.6-inch margins. Choose portrait or
  landscape per map and assign a repeatable combination of built-in CMM shape and palette.
- Regenerate the 24 W1 PDFs with Concept Map Maker's comparison of layered, center-out and
  spring layouts. Check bubble spacing, connecting phrases and both ends of the arrows at
  print scale. Keep the original connections in the CSVs.
- Add two past W1 abstract excerpts to the BIOL 301 concept-map lesson. Work through tomato
  genetics as a class, then have pairs map what two blood markers predict. Show each answer
  on its own diagram slide.
- Revise BIOL 301 W07 around drafting a lab report from records. Students trace a Lab 3
  absorbance reading through the standard curve and dilution correction into a Results paragraph.
  Use a published abstract diagram to practice summarizing the result. Restore the lab guide's
  xkcd axis-label comic and the GAPDH handout's acknowledgments aside.
- Add eight BIOL 301 writing assignment decks on CREATE, research paper sections, W1-W6, and
  writing a lab research paper. Carry over the original PHD Comics panels. The first draft
  used a simulated seedling study across the lessons on design, interpretation, and follow-up.
- Expand seven BIOL 301 writing decks with the course's reading exercises, concept-map checks,
  figure-reading guidance, protein assay example, and lab report peer-review rubric.
- Add section and subsection dividers throughout the eight BIOL 301 writing decks, with nested PDF
  bookmarks. Keep the original comic PNGs as local build inputs ignored by Git.
- Add more BIOL 301 subsection slides at teaching transitions. Record about six slides as a
  reference for the median gap, with shorter gaps welcome.
- Add BIOL 301 W9 on figure redesign and W10 on checking a paper's retraction status. Use local
  copies of the original source images and editable tables for the W9 sketching exercises.
- Expand BIOL 301 W2 and the lab-report lesson (now W07) using the science communication
  readings. Add guided paper screening in W2 and practice drafting and revising figure legends
  and Results paragraphs in W07.
- Restore W2's opening recall activity on paper sections. Give students a slide for answering
  before the list appears on the following slide.
- Restore original BIOL 301 writing-assignment images as local JPEGs and PNGs. Place the
  legacy diagrams, screenshots, comics, and student examples alongside reading and drawing prompts.
- Use dedicated question slides across the BIOL 301 writing series so students can respond
  before seeing the example or explanation.

### Behavior or Interface Changes

- Add a four-content-slide pacing check to `stats` and the pedagogy guide. Headings neither
  count toward a text stretch nor reset it. The report gives PDF page numbers for review.
  CREATE students decode a sentence from the W1 abstract packet. W2 students compare the two
  search databases. The map and retraction partner exercises appear on screen.
- Validate standalone Djot covers using the fields on slide 1. Use the same ordered cover
  format for numbered lectures and reusable course decks, with dates required on numbered lectures
  and announcements.
- Convert embedded StarView Metafiles to PNG during ODP import and require the converted
  PNG for Djot image references to these assets.

### Fixes and Maintenance

- Revise the worked W1 maps against their abstracts. Remove repeated arrows, reciprocal
  pairs and three-arrow loops. Shorten deep branches and update the bubble counts.
  Test repeated endpoints, shared descendants and cycle reporting.

- Organize the W1 peanut allergy map around the treatment, with separate branches for allergic
  responses and signs of immune tolerance. Organize the cancer-therapeutics map by its major
  applications. The maps have 31 and 32 concepts, respectively, with separate glossaries.
- Clarify the tomato pan-genome example by grouping how the genome was assembled, what the genetic
  comparisons showed, and how TomLoxC relates to flavor. Keep the 32-concept map and glossary.
- Remove repeated links around crRNA in the 2013 worked map while keeping all 31 concepts.
- Group the concentration markers in the 2023 Alzheimer's example. Keep separate predictor
  arrows for amyloid beta misfolding and GFAP, as in the W1/W3 classroom example.
- Render the W1 Letter PDFs with Concept Map Maker's adaptive layout. Check the printed labels
  and bubble separation, including the center-out peanut allergy map.
- Define the vocabulary threshold in the BIOL 301 W1/W3 lesson and worked-map guide. Use
  acellular pertussis and transfect in the 2019 and demo glossaries.
- Replace long descriptions in the W1 worked-map glossaries with focused source terms such as
  person-years, core positions, and molecular hallmarks.
- Point the W1 Markdown transcriptions to their course archive source index and update the
  index to list the files available in the slide-builder checkout.
- Give each blood marker its own bubble in the BIOL 301 W1/W3 worked example. Use two
  labeled branches and clarify where the full assignment's bubble count and definitions apply.
- Replace the simulated bean-seedling thread across the BIOL 301 writing series with original
  maps, student drawings, Lab 3 records, and published figures. In W4, students use the Methods
  to explain one point on a BSA standard curve. In W9, they read the individual observations
  behind a bar chart in Weissgerber et al. before redesigning a figure from their own paper.
- Align the BIOL 301 writing-deck outlines with the classroom activities. In W07, draft
  Methods and Results before the Introduction and Discussion. In W10, give the STAP and
  Seralini cases separate sections. The W5 worksheet stages and the W6 proposal critique
  now appear as sections in the classroom PDFs.
- Restore the three original paper headers to the W2 lesson. Enlarge the affiliation and
  byline details from the journal images. In W00 and W2, keep the DoG Picker title and authors
  on screen when the journal's separate equal-contribution footnote appears. Omit a duplicate
  citation when the image itself supplies it.
- Restore Dr. Voss's classroom questions and asides across the BIOL 301 writing series,
  including the concept-map challenge about grandmothers, the W2 math aside, and the W4
  reminder to open the drawing before turning it in.
- Label the BIOL 301 introductions W00 and the lab-paper deck W07. Teach the original journal
  byline in W00, focus W2 on screening a primary paper, and restore W3's map diagnosis tasks.
- Give selected W4 student drawings full slides. In W5, students use Huang et al. to practice
  worksheet item 4a (describe the marker counts) and 4b (compare glucose conditions). In W6,
  they decide what the Methods can answer and which remaining question needs a new experiment.
  Document the original sources and the differences between archived W2 grading rules.
- Enlarge the pituitary and ADH labels in the W1/W3 map repair. In W07, use the Bradford
  citation beside the published finding and ask students which sentence describes their own assay.
- In W00 CREATE, put the assay name on its own line above the student questions. Give the
  model answer its own slide so students can attempt the translation before the class discusses it.
- In the W00 research-paper introduction, ask students to recall the parts of a paper before
  showing the table of main sections.
- In W1, put the question about the missing arrowhead on the slide with the climate change
  map. Label the subsection "Repair the Links."
- Thicken editable image-overlay arrows and enlarge their arrowheads for projection. In W1,
  extend the climate-map arrow under the handwritten link label so students can see its direction.
- Restore the full pollen and homeostasis maps in W1 so students can see the branches around
  the links they are asked to read.
- Restore the repeated W1/W3 Concept Map Requirements slide before and after the map examples.
  Use the same criteria in the partner check and submission checklist.
- Restore W2's advice to start in PubMed Central for a free article. Run the same search in
  PubMed to compare what opens, then follow one PubMed record to the full paper in PMC.
- Replace W2's submission prompt with a partner check. Students show the paper's date, topic,
  original data, and complete PDF before deciding whether to send it for approval.
- Use Genetics LECT14's worked-example pacing in W2, W4, W5, W6, and W07. Show the steps
  up front and mark them as students screen a paper, reconstruct an experiment, fill in the
  worksheet, plan a follow-up, or turn a lab reading into a Results paragraph.
- Reconcile the BIOL 301 decks with the curated Spring 2024 handout, lecture slides, lab guides,
  and rubrics. Clarify W1/W3 links and W2 review screening, restore the nine current W4
  cartoons, and align W5 and W6 with the worksheet and proposal requirements.
- Use the Spring 2024 full-report and Results-only rubrics for their respective W07 assignments.
  Point the version index to the student examples and scoring workbooks in the course archives.

### Decisions and Failures

- Retire the seedling plot and photographs. Their familiar labels let students skip the work of
  decoding an unfamiliar assay, axis label, or abbreviation in a research paper.
- Record the manager scope and asset ownership rules. Managers build directly from local files
  and leave Git and GitHub operations to the repository owner. Keep PNGs and third-party assets
  local and reserve WebP for instructor-owned images.
- Record the instructor's classroom fair-use rationale and document local image and export handling.

### Developer Tests and Notes

- Rebuild all ten BIOL 301 classroom PDFs and editable ODPs. Across 301 visible slides, the
  longest stretch without a visual, table, or student activity is three content slides.

## 2026-12-10

### Fixes and Maintenance

- Add the December 20 deadline and availability for Talking Point Assignments 1-6 to the
  Biotechnology Lecture 14 checklist. Include the instructor's assignment policy in Lecture 14A.
- Put the Talking Point Assignment deadline and policy under Course Content in Biotechnology 14A.
  In both decks, summarize group project and Talking Point deadlines on "What's Due After Today."
  Use red for confirmed deadlines and amber for the business plan estimate.

## 2026-12-09

### Additions and New Features

- Add Biostats 14A announcements and 14B tutorial peer testing for the December 9 class.
  Include the six-day course-evaluation extension, four tutorial previews, Google Doc and Sheet
  links, QR codes, and group credits.
- Add a shared smallpox eradication anniversary slide and a Doomsday vs. Dune 3 movie vote.
- Include Movie Slide Maker's native `movie-panel` Djot and WebP posters in lecture decks.
- Prepare Biotechnology Lecture 14 for group presentations, including the updated evaluation
  response rate and an optional finals-week Zoom watch party for *You Can See Everything*.

### Behavior or Interface Changes

- Use visible section and subsection titles for PDF bookmarks, with subsections nested under
  their section.
- List classroom activities on the Biostats agenda. Announce Zoom office hours during the
  usual class time on December 16 after the final in-person meeting.
- Give the four Biostats tutorial slides wider previews, larger QR codes, and a single row
  for the Doc and Sheet links.
- Give Biostats 14B a four-step activity checklist and a separate slide for each step.
- Introduce Cohen's d on the Brain-Rot Trial slide with the early bird and night owl score comparison.
- Use the course palette and verified runtimes, cast, and ratings for the Doomsday vs. Dune 3 previews.
- Reject ODP and PPTX as slide inputs in Djot builds. Convert legacy presentations to Djot before reuse.
- Regenerate the four Biostats tutorial QR codes with rounded modules and centered Google Docs icons.
- Organize the Biotechnology 14A icebreaker around the seven Talking Points sets. Use Antoine
  Claudet's Ada Lovelace daguerreotype and put Florence Pugh between the Doomsday and Dune posters
  on the warm-up vote slide.
- Update Biotechnology 14A with the evaluation cutoff and completion table, a transparent Zoom QR
  code, the January LEGO train show, and Veridian Dynamics clips 15 and 16. Show the optional
  Zoom watch party in its own subsection with the film's Rotten Tomatoes scores.
- Review the group presentation rubric in Biotechnology 14B and add slides for FreshSense,
  InsuNova, and REGENX. List peer evaluations as an assignment.

### Fixes and Maintenance

- Clarify the Biostats 14A agenda and tutorial deadline, and display the full course evaluation URL.
- Match ordered-list numbers to the body font size and keep a visible gap before each item.
- State who to join and what to do at each step of Biostats tutorial peer testing.
- Record the dedicated authoring workflows for movie slides, QR codes, and scientific SVGs.
- Show full clickable URLs in weekly announcements and shared episode slides. Add a pytest check
  that identifies links whose labels hide their destinations.
- Clarify the Movie Slide Maker workflow, visible URL syntax, and the boundary between legacy
  deck conversion and Djot builds. Specify the Zoom logo file argument in the QR instructions.
- Remove the unused Garden of Ada image after switching to the Claudet portrait.

### Developer Tests and Notes

- Prune low-value cases for unused prompt slots, deferred parser actions, malformed ODP staging,
  and weather snapshot suffix exhaustion. Keep the source, publication, and date preservation
  tests that cover ordinary lecture workflows.
- Split the Djot authoring reference into deck structure and layout syntax, and a separate guide
  for content blocks, formatting, tables, equations, and reveals.

## 2026-12-08

### Additions and New Features

- Add an animation gallery linked from the main README.
- Animate the exchange between chromosomes 9 and 22 in Genetics 13C. Follow the BCR and ABL1
  bands to the shorter derivative 22 and include an Impress GIF fallback.
- Add animations for ordinary crossing over in Genetics 13B, insertional translocation in 13C,
  and Robertsonian fusion in 13D, with GIF fallbacks for Impress.
- Add numbered solution checklists and matching worked steps for the Genetics 13B inversion
  problems, 13C reciprocal exchanges, and 13D reciprocal and Robertsonian segregation problems.
- Replace the 13C text-only quiz questions with the BPQ chromosome-diagram version. Show the
  four cut pieces and compare the misplaced telomere with the valid join made from the same pieces.
- Replace the 13B inverted-repeat textbook figure with a full-width animation. Longer arms,
  shared chromosome surfaces, and chevrons identify the repeats and the inverted segment.
- Replace the 13D pairing sequence with a smooth quadrivalent animation and retain the original
  finished junction as the following still. Show both animations in WebP and GIF on consecutive
  slides for viewer compatibility.
- Make the 13D pairing animation turn chromosomes 1 and 3 together, followed by 2 and 4.
  Keep the camera, chromatid lengths and thicknesses, and centromere collars fixed in size.
- Walk through the 13D spindle attachments one pattern at a time. Show both routes to alternate
  segregation and count them explicitly in the 25%, 25%, 50% exercise model.
- Add Genetics 13D dividers for quadrivalent pairing, each worked example, and the summary.
- Compare openly licensed normal and chronic myeloid leukemia blood smears in Genetics 13C.
- Expand Genetics 13C on semisterility, chronic myelogenous leukemia, and the Philadelphia
  chromosome. Add section and subsection dividers through the explanations and worked problems.
- Match monospace gene notation to the chromosome region colors in the Genetics 13C walkthroughs.
- Distinguish the four fragments in the Genetics 13C visual problem with saturated colors
  and tint gene cards by their source region in both exercises.

### Behavior or Interface Changes

- Limit the December 8 Genetics 13A agenda to the Chapter 9 content in 13B, 13C, and 13D.

### Fixes and Maintenance

- Keep the centromere collars perpendicular to the chromosome axes as the chromatids turn in Genetics 13D.
- Carry the unequal chromosome and tip lengths from slide 4 through the 13D reciprocal
  exchange, quadrivalent animation, spindle diagrams, and gamete summary.
- Revise the 13D Robertsonian animation to align the centromere regions, form both products,
  and then show the loss of the short-arm product.
- Regenerate the three Lecture 13 prototype WebPs from their individual animation recipes.
- Use the editable slide captions as titles for the three prototype chromosome animations.
- Use the `.animated.webp` suffix for the Lecture 13 and prototype animations.
- Turn the folded interval continuously through the 13B inversion exchange before opening the
  chromosome with reversed gene order.
- Generate missing GIF fallbacks from the matching animated WebP during ODP builds.
- Highlight the matching 13B repeats in gold, lengthen the inverted interval to six loci,
  and unfold the chromosome gradually after the exchange.
- Record the Lecture 13 animation export checks and Brownie Day photo provenance.
- Show separate edge and center brownies in the National Brownie Day poll. Trim the images and
  remove the backgrounds from the center brownie and pan photos.
- Restore the National Brownie Day introduction before the poll, with the Palmer House recipe
  and an archival photo of Chicago's 1893 World's Fair.
- Give the December 8 Genetics icebreaker sample responses about life after finals.
- Refresh the Genetics 13A weather slide with the December 8 NWS Chicago Weather Story.
- Mark December 8 as Week 14 in Genetics 13A and clarify that all homework from Weeks 1 through 13
  will be open and due December 15.
- Match the Genetics 13B sparrow supergene and inheritance diagrams to the source's tan and gray
  chromosome colors.

### Developer Tests and Notes

- Document raster photo reuse, source preservation, resolution, and local image editing commands.
  Explain how trimming wasted white space makes slide images easier to see.
  [slide-specs/RASTER_IMAGE_GUIDE.md](slide-specs/RASTER_IMAGE_GUIDE.md)
