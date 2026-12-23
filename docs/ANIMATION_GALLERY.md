# Animation gallery

For replacement decisions, use the [image replacement checklist](slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md).

Preview the animated diagrams used in Genetics and Biochemistry. The images are animated WebPs.
Open a WebP link in a browser if your Markdown viewer shows a still.

## Genetics Lecture 13

### Inversion by ectopic recombination

Two gold repeats align as the chromatid folds. The folded interval makes one continuous schematic
turn through the exchange, then the loop opens to show the reversed gene order.

![One chromatid folds to align two gold repeats. The folded interval turns continuously through the exchange before the chromatid opens with reversed gene order.](../genetics/LECT13/djot/assets/lect13b-chromo_alter_3-inversion/inverted_repeat_recombination.animated.webp)

[Open the inversion WebP](../genetics/LECT13/djot/assets/lect13b-chromo_alter_3-inversion/inverted_repeat_recombination.animated.webp) |
[Genetics 13B slide source](../genetics/LECT13/djot/lect13b-chromo_alter_3-inversion.djot)

### How the quadrivalent forms

Chromosomes 1 and 3 turn together, followed by 2 and 4. Matching regions line up along all four
arms of the cross.

![Four replicated chromosomes turn in two pairs to form a cross with matching regions along each arm.](../genetics/LECT13/djot/assets/lect13d-meiosis_translocation/quadrivalent_pairing.animated.webp)

[Open the quadrivalent WebP](../genetics/LECT13/djot/assets/lect13d-meiosis_translocation/quadrivalent_pairing.animated.webp) |
[Genetics 13D slide source](../genetics/LECT13/djot/lect13d-meiosis_translocation.djot)

### C01 Insertional translocation

An early 13C comparison distinguishes a one-way insertion from the reciprocal exchange that follows.

Follow E and F as they leave the donor chromosome and are inserted between L and M on the recipient
chromosome.

![Genes E and F move from the donor chromosome into a break between L and M on the recipient.](../prototype/assets/chromosome_animations/c01_insertional_translocation.animated.webp)

[Open the insertional translocation WebP](../prototype/assets/chromosome_animations/c01_insertional_translocation.animated.webp) |
[Genetics 13C slide source](../genetics/LECT13/djot/lect13c-chromo_alter_4-translocation.djot)

### The Philadelphia chromosome

Chromosomes 9 and 22 exchange tips. The BCR-side band and the ABL1-side band join on the shorter
derivative chromosome 22, making the BCR::ABL1 fusion of the Philadelphia chromosome.

![Chromosomes 9 and 22 exchange tips; the BCR-side and ABL1-side bands join on the shorter derivative chromosome 22 to make BCR::ABL1.](../genetics/LECT13/djot/assets/lect13c-chromo_alter_4-translocation/philadelphia_chromosome.animated.webp)

[Open the Philadelphia chromosome WebP](../genetics/LECT13/djot/assets/lect13c-chromo_alter_4-translocation/philadelphia_chromosome.animated.webp) |
[Genetics 13C slide source](../genetics/LECT13/djot/lect13c-chromo_alter_4-translocation.djot)

### C22 Single crossover

The 13B refresher shows normal crossover products before the inversion-loop examples. Two nonsister
chromatids exchange tips, leaving two parental chromatids and two recombinants.

![The inner nonsister chromatids of two homologs cross and exchange tips. The two outer chromatids keep their original gene combinations.](../prototype/assets/chromosome_animations/c22_single_crossover.animated.webp)

[Open the single crossover WebP](../prototype/assets/chromosome_animations/c22_single_crossover.animated.webp) |
[Genetics 13B slide source](../genetics/LECT13/djot/lect13b-chromo_alter_3-inversion.djot)

### C66 Robertsonian fusion

The 13D lead-in first aligns two intact acrocentric chromosomes near their centromeres. A
crossover-like exchange then forms the fused long-arm chromosome and short-arm product together.
The short-arm product is usually lost.

![Two intact acrocentric chromosomes align near their centromeres. A crossover-like exchange forms a fused long-arm chromosome and a short-arm product together. The short-arm product fades out.](../prototype/assets/chromosome_animations/c66_robertsonian_fusion.animated.webp)

[Open the Robertsonian fusion WebP](../prototype/assets/chromosome_animations/c66_robertsonian_fusion.animated.webp) |
[Genetics 13D slide source](../genetics/LECT13/djot/lect13d_meiosis_translocation_part_02.djot)

The [chromosome review](../prototype/README.md#chromosome-animations) has the regeneration command
for these clips. For slide placement and generated GIF fallbacks, see the
[raster image guide](slide-specs/RASTER_IMAGE_GUIDE.md).

## Biochemistry motion studies

The reaction animations and equilibrium plot are optional classroom trials, and the GroEL turn is
an optional viewing aid. Their four WebP review copies are in `output/biochem_animated_webp/`.
Each link below opens its durable source asset without loading it into this page.

### Hemiacetal oxygen tracking

[Open the hemiacetal source WebP](../prototype/assets/biochem_reaction_motion/hemiacetal.animated.webp)

Acetaldehyde and methanol form a hemiacetal. Follow the aldehyde oxygen into the product hydroxyl
and the alcohol oxygen into the methoxy group. A warm burst moves outward to mark net heat release
for this liquid reactant example. The burst represents overall heat exchange.

### Enolase dehydration

[Open the enolase source WebP](../prototype/assets/biochem_reaction_motion/enolase.animated.webp)

2-phosphoglycerate loses water to form phosphoenolpyruvate. A teal burst moves inward to mark net
heat uptake for the forward reaction at pH 7 and 25 C. Phosphate stays on PEP and transfers in the
next pyruvate kinase step. The burst represents overall heat exchange.

### GroEL viewing turn

[GroEL source WebP](../biochem/LECT03/djot/assets/lect03e-protein_4-fold/groel_rotation.animated.webp)

The two rings of deposited GroEL assembly 1 make a slow, 20-second rigid viewpoint turn. The view
presents the native assembly as a rigid body. It contains no conformational change, GroES, ATP, or
folding cycle. The source is about 21.85 MiB. See the [LECT03 notes](../biochem/LECT03/djot/SLIDE_DEVELOPMENT_NOTES.md)
for its recipe and copy path.

### G6P equilibrium rates

[Open the G6P equilibrium source WebP](../prototype/assets/biochem_reaction_motion/g6p_equilibrium.animated.webp)

The curves show G6P formation from 0.20 M G1P. Enzyme and no-enzyme curves approach the same
endpoints with illustrative rates. The equilibrium example ends at 0.19 M G6P and 0.01 M G1P.

See the [biochemistry image tools guide](slide-specs/BIOCHEMISTRY_IMAGE_TOOLS.md) for reaction
recipes and scientific scope. The self-contained offline player is
`output/biochem_reaction_motion.html` and offers Original, Highlights, and Animation views. The
[prototype Djot deck](../prototype/biochem_reaction_motion.djot) records the reaction teaching
prompts. Its ODP plays the animated pages, and its PDF uses static images.

Regenerate the self-contained offline player from its source WebPs separately. Rebuilding slides does
not refresh it. Preserve each WebP frame duration when expanding coalesced holds to 25 fps, so a
nine-second animation has 225 displayed frames, then encode at 1280 x 640 with H.264 and yuv420p.
Keep the review folder to these four matching WebPs, align the poster, reaction prompt, and static
landing frame, and compare snap and recoil at desktop and phone widths in the offline player.
