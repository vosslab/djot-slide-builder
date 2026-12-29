# Prototype collections for instructor critique

The `video_reviews/` directory holds the Djot masters, YouTube fragments
and excerpt selections. Follow the [review PDF instructions](../docs/CLASSROOM_VIDEO_GUIDANCE.md#build-the-review-pdf)
to regenerate the instructor copies.

Review the [three BPQ biochemistry activities](bpq_biochemistry.djot) and their
[conversion findings](SLIDE_DEVELOPMENT_NOTES.md#three-bpq-biochemistry-trials).

The [temporary-file rescue index](temp_cleanup/README.md) identifies material worth keeping
before clearing `_temp/`, including a browsable SVG sample gallery and a compact source archive.

These collections sample existing course material for review. Inclusion does not establish an
approved style. For figure replacement and source matching, use the [image replacement checklist](../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md).
`exemplars/` is reserved for instructor-approved models that agents should follow.

C28 is an instructor-approved reference within this collection: smooth independent chromatids,
embedded allele regions, subtle banding, and clear crossing depth. Its four white zigzags mark
the exchanges between homologs; the figure illustrates meiotic crossing over.

## Chromosome corpus collection

The local review exports are `output/pdf/chromosome_review.pdf` and
`output/odp/chromosome_review.odp`.

The single 73-slide deck contains 68 figure IDs and 71 figure placements across 24 source decks in
Genetics LECT01, LECT02, LECT03, LECT04, LECT06, LECT08, LECT09, LECT10, LECT12, and LECT13.
It samples simple rods and replicated sisters, division scenes, crossover and tetrad diagrams,
centromere positions and movement, ploidy and dosage, inversions, and translocations. Empirical
photos, measured maps, and mixed figures are labeled separately so their purpose remains clear.
This is a broad sample, not an exhaustive image inventory or a ranking of preferred artwork.

SVG canvases are transparent so the slide theme shows through. White structures, panels and
source image content retain their fills.

Each figure has a stable ID, **C01-C68**, and its original deck and slide number. Source numbers
follow expanded source/ODP order, including hidden slides. Original paths and snapshot hashes are
in [chromosome_samples.csv](chromosome_samples.csv); prototype replacement paths and hashes are
in [chromosome_replacements.csv](chromosome_replacements.csv). The discoverable
[source record](chromosome_review_sources.md) preserves the review snapshot, multi-view mappings,
and C18 factual citations. C04 uses the original local course JPEG when exporting. Mixed figures retain
their empirical images while the shared chromosome renderer draws their schematic bodies.
C51/C52 use BPQ deletion rows with gray retained
material and thin magenta markers for missing intervals. C51 keeps unequal gene spacing
and distinct V/VI breakpoints. C52 uses equal gene slots. The review drawings use prototype
recipes and the shared chromosome renderer. The source record identifies the original lecture
artwork independently of those recipes.

C03/C36 use one shared fusion figure based on C03. The ancestral material forms a continuous
dicentric chromosome with two outer telomeres. Its length and bands remain identical through
centromere inactivation and the final stage; removing the inactive collar leaves the body intact.

C13/C21 reuse the same crossing-over figure from two lectures, including its original TEM label.
Their 1-3 markers stay in the image alongside the cell backdrop and micrograph. The matching
explanations are native slide text, as are the explanations for C24/C25/C56/C58/C59/C68. The two C55
slides use one synapsis model for the overview and enlarged loop view.
C63 keeps its three-column overview and adds two enlarged detail slides so the source
gene names remain readable. All three views use the same chromosome products and labels.
The C63 overview gives segregation frequencies for this example. Native captions explain
restoration of the parental D-H combination in C24 and the trisomy 21 outcome after
fertilization in C68.

C10 and C11 draw uncondensed chromatin from the same material models as their corresponding
condensed states. C48 uses the shared closed-path painter for the excised ring. C56-C58 use
authored pairing paths to illustrate the inversion loop. C57 joins the two independently drawn
sisters at their centromeres. The simple pairs in C02, C38, and C67 use gentle mirrored curves.
C39 uses straight sisters to align with its cohesin illustration.

Critique by ID, for example: "C12: keep the body shape; change the centromere and label size."
The [sister_chromatid_survey.md](sister_chromatid_survey.md) records the survey using C16 as
the reference, including corrections to short pairs and sister-centromere connections.
The [chromosome_label_survey.md](chromosome_label_survey.md) records gene-label and banding
decisions, using C53 and C01/C47 as references. Colored loci follow the chromosome geometry;
external labels remain where they improve readability.
Compare body shape, sister spacing, centromere treatment, outlines, ancestry colors, labels, and
amount of detail. Use the [feedback sheet](chromosome_feedback.csv) to record what to keep,
change, and why; C55 and C63 cover each of their companion detail views.

[chromosome_review.djot](chromosome_review.djot) is the one build target. Its two included source
parts keep the source files manageable; they export as a single presentation.

Build the deck with the supplied review SVGs. When incorporating revised artwork from
`svg-creative-tools`, run the chromosome specimen recipe from that checkout:

```bash
source source_me.sh && python3 -m illustrations.genetics.chromosome_review.make_chromosome_review \
  --output-dir _temp/chromosome-review
```

Use the filename in each `replacement_asset` entry of
[chromosome_replacements.csv](chromosome_replacements.csv) to identify the generated SVG.
Place approved replacements at those paths and update their SHA-256 entries. A full deck
export also needs the C04 JPEG at its original local path.

```bash
source source_me.sh && python3 deck_tools.py build prototype/chromosome_review.djot --format all
```

The build command writes `output/odp/chromosome_review.odp` and
`output/pdf/chromosome_review.pdf`. On the agent host, commands that invoke LibreOffice run outside the sandbox,
as specified in `AGENTS.md`.

The BPQ layer revision follows the requests archived in
[human_chromosome_requests.md](../docs/archive/human_chromosome_requests.md). Numerical BPQ
values establish a reference scale, not fixed dimensions for every illustration. Curved surfaces
use the same layer colors and alpha values mapped around the authored centerline. The review
prototype is the evaluation environment. The figures are authored with `svg-creative-tools`.
Uncondensed chromatin, including stringy DNA in early prophase, retains simple paths.
BPQ surface layers apply to condensed chromosome bodies; redundant curved-surface coordinates
are removed to keep the SVGs compact without splitting them into dependent files.

## Chromosome animations

The transparent WebPs show the steps for
[C01 insertional translocation](assets/chromosome_animations/c01_insertional_translocation.animated.webp),
[C22 single crossover](assets/chromosome_animations/c22_single_crossover.animated.webp), and
[C66 Robertsonian fusion](assets/chromosome_animations/c66_robertsonian_fusion.animated.webp). Slide captions
provide the editable titles. The animations retain labels and step text that help students follow the
material.

Regenerate the selected clip in the `svg-creative-tools` checkout, then review its three-frame
contact sheet before generating the complete WebP:

```bash
source source_me.sh && python3 -m illustrations.genetics.chromosome_review.c66_robertsonian_fusion \
  --preview --output-dir _temp/chromosome-animations
```

Run the same command without `--preview` to make the complete clip. The three recipe modules are
`c01_insertional_translocation`, `c22_single_crossover`, and `c66_robertsonian_fusion`.
Use the batch command to regenerate all three together.

```bash
source source_me.sh && python3 -m illustrations.genetics.chromosome_review.make_chromosome_animations \
  --output-dir _temp/chromosome-animations
```

Place the approved `.animated.webp` file in `prototype/assets/chromosome_animations/`. The slide
build detects its matching GIF reference and encodes the fallback into the ODP. Check the ODP's
WebP and GIF slides after building. The exported PDF is static.
