# BIOL 301 Open Lecture Content

## Purpose and scope

BIOL 301 is the first priority for a broader effort to make the user's courses Open Lecture
Content. This plan coordinates one authoritative set of BIOL 301 slides and related teaching
materials. It records evidence and production decisions for course artwork, Creative Commons
material, CC0 material, and verified public-domain material. It does not guarantee or authorize
publication.

Keep coherent general-biology coverage and the learning objectives while changing, removing, or
replacing examples and content as needed for learning. OpenStax Biology 2e and Campbell 12e are
benchmarks, not authorities; use OpenStax chapter numbers for assigned readings. Preserve Neil's
voice and active learning, including BPQ problems. Avoid repeating the same reading ask across
slides.
The fresh course manager should use the active-learning-expert skill. Prefer source material that
meets its license terms and is suitable for the intended use, including
noncommercial terms for the planned nonmonetized YouTube channel. A noncommercial term does not
disqualify that planned use. The course inventory gives teaching context but does not establish
rights for an individual asset.

## Current state

The editorial pass spans 63 academic and ten writing masters. The academic decks contain 2,542
physical slides, including 2,520 visible and 22 hidden. The writing decks contain 320 physical
slides, including 306 visible and 14 hidden. The 26 introductory and announcement decks contain
494 slides for course logistics. Some announcements still have placeholders. The latest 99-source
snapshot has 3,356 physical slides and 1,516 image placements. The 26 logistics decks account for
130 of those placements, with four shared course illustrations and one class QR per deck.

The 73 academic and writing masters contain 1,386 image placements, including 1,367 visible and
19 hidden, across 1,167 distinct digests and 1,252 evidence components, with 74 composite digests.
The academic masters account for 1,354 placements, including 1,335 visible and 19 hidden. The
writing masters add 32 visible placements. The reconciliation found no missing, unmatched, stale,
or unresolved placements. The
[artwork evidence catalog](../../../biol301/artwork_evidence.tsv) records component evidence.
The repeatable credit workflow generates public `output/biol301_image_credits.html` and per-master
Markdown reports in `output/biol301_credits/`. The placement audit TSV is for private review.
Incomplete reviews are excluded from public credits. Verify the reports before sharing. Counts
describe the current source snapshot, including repeats.

Seven fixed-structure views appear across 04E, 05C, 18D, 21B, 21C and 25B. The 18B B-DNA rotation
and the two 18C loops bring the total to ten GIFs across eight source decks. Use 18C slide 12 to
check how helicase loads. At 11:00 on Apr 1, resume with feedback on the morning drawing
prediction. Have students predict what happens to twist when the DNA cannot turn freely on slide
21. Compare the bracket at 8.3 and 11 seconds on slide 22. Use slide 23 for feedback. The fork
animation uses drawn DNA and separate views of DnaB (4ESV) and gyrase core (6RKS).
The [animation gallery](../../ANIMATION_GALLERY.md#biol-301-molecular-views) links source slides
and the offline companion. The fixed-view ZIP player retains 12 clips. The separate activity is
`output/biol301_molecules/replication_fork.html`. It offers two pause buttons, feedback, a still
comparison, and a printable activity sheet. The optional two-page student sheet
`output/biol301_molecules.pdf` remains focused on two frames for each of six structural examples.
Deck PDFs use the first frame. Live Impress playback needs review.

The academic route uses decisions, comparison, revision, and feedback. The
[teaching guide](../../../biol301/SPRING_2027_TEACHING_GUIDE.md) gives the timed routes and
provisional calendar. On each of the 12 teaching Thursdays, students read a graph that connects to
the lecture. Have them point to marks that support an answer. Give them time to compare with a
partner or check on their own, then revise with the graph in view. Eleven figures use CC BY 4.0
and one uses CC0. See
[Read a research graph](../../slide-specs/PEDAGOGY_GUIDE.md#read-a-research-graph) for a worked
example. Open the 12-page question-only student packet `output/pdf/biol301_thursday_figures.pdf`
under **Printable companions** in the local instructor calendar.
The optional [rice enzyme practice](../../../biol301/practice/READ_A_FIGURE.md) includes a key.

The writing pass replaced unsuitable legacy images, kept assignment requirements, and added
question and feedback sequences. The
[Worked concept maps for W1 and W3](../../../biol301/WRITING_ASSIGN/djot/concept_maps/README.md) connect 24
maps to abstracts and matching definitions. The W1/W3 deck pairs the tomato overview with a
readable five-node branch. Portable handouts can be rebuilt with
`./deck_tools.py concept-maps --format both` and opened at `output/concept_maps/index.html`.

For Spring 2027 W2, students must run their chosen paper through
[Paper snapshot](https://vosslab.github.io/research-paper-analyzer/). They email one PDF for
approval. The instructor also checks submitted papers with Paper snapshot.

## Illustrated knowledge checks

The pass adds or refines 17 illustrated checks in 17 lecture decks across all three units. Teach
16 within the timed blocks and offer 14D18 as an optional after-class self-check. Give students time
to commit and point to evidence. Sixteen answers appear on a click, including the synapse answer
on 15B10 and the optional 14D18 answer. For tRNA, advance from 22C26 through the divider on 22C27
to the feedback on 22C28.

- Eight BPQ adaptations cover sweat evaporation (02C9), cell junctions (07D10), branch-specific
  enzyme inhibition (11B73), glycolysis intermediates (11C24), fermentation evidence (12C4), the
  100-fold H+ concentration ratio (14C5), UUC and Phe (22C26/28), and germ layers (25C7).
- Nine original BIOL 301 cases use learning targets from local textbook questions. Students
  predict confocal blur (06C19), locate a break on the intracellular side (07C9), compare NADH
  and succinate entry (12B11), move an enzyme label to the stroma (13B13), trace carbon in G3P
  and the source of O2 (14D18), predict binding after transmitter release stops (15B10),
  distinguish chromosome count from genome size (17B11), predict the loss of allosteric
  inhibition (24B10), and trace phosphate after a kinase stops (25B9).

Eight new editable course drawings and seven revisions to existing drawings span 25 placements
on existing slides. Course art replaces 14 external artwork placements. On the separate 14C3/4
warm-up, have students correct the arrows before connecting downhill H+ flow to ATP synthesis.
The optional [proton-flow practice](../../../biol301/practice/TRACE_PROTON_FLOW.md) uses the same
model and includes a key. The deck development notes document question sources and figure credits.

- **Feedback inhibition.** The shared isoleucine diagram on 11B74, 16C16, and 24B10 shows
  threonine at the catalytic site and isoleucine at a separate allosteric site. Ask how binding
  changes the activity of the enzyme already present.
- **Respiration.** The shared inner-membrane diagram on 11C55, 12B11, 13D22, and 16C18 uses
  solid arrows for electrons and dashed arrows for H+. The electron paths join at Q. FAD remains
  bound in Complex II, and O2 accepts electrons at Complex IV to form water. I, III, and IV pump
  H+, and ATP synthase is the route back to the matrix. Use this distinction in the 12B leak case.
- **Photosynthesis.** The shared chloroplast diagram on 14D18, 14E14, and 16C30 traces carbon
  from CO2 to one net G3P and O2 back to water. It places the Calvin cycle in the stroma and shows
  ATP and NADPH delivery from the thylakoid. ADP plus inorganic phosphate and NADP+ return on
  separate paths.
- **Photosystem II.** Two revised course drawings cover 13D6, 13D8, 13D23, 13D24, and 16C34.
  On 13D6, 13D24, and 16C34, follow excitation energy to P680 and one electron to the primary
  acceptor. On 13D8 and 13D23, trace replacement electrons from water.

During a review, ask students to sketch the NADH and succinate entry points from memory. Check
whether they keep the proton routes distinct before showing the shared figure again.

## Review before release

Review assembled native decks and exports for timing, click order, prompt-before-feedback,
readability and links. Review privacy in public reports and outputs. All 26 lecture A introduction
and announcement exports contain course-only contact links and meeting access. Keep these exports
and the instructor calendar private. Share only the intended teaching material on YouTube.
Check attribution, required notices, changes, and applicable terms for each asset and intended
use. The evidence catalog and generated reports support that review but do not guarantee legal
clearance. Keep authorship and source notes beside each affected deck, and preserve the distinction
between a concept citation and permission to reuse artwork. The announcement placeholders need
current course facts when those are available.
