# Animation gallery

For replacement decisions, use the [image replacement checklist](slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md).

Preview the animated diagrams used in BIOL 301, Genetics and Biochemistry. The images are animated WebPs.
Open a WebP link in a browser if your Markdown viewer shows a still.

## BIOL 301 molecular views

These seven Protein Structure Animator views use fixed deposited structures. Camera turns and
color or visibility overlays help students read them. The two 04E views use independent scales.
See the [teaching guide](../biol301/SPRING_2027_TEACHING_GUIDE.md) for classroom prompts.

| Deck and source | PDB animation | View and teaching cue |
| --- | --- | --- |
| [04E](../biol301/LECT04/djot/lect04e-protein.djot) | [2HHB](../biol301/LECT04/djot/assets/lect04e-protein/2hhb-globins.animated.webp), [1BKV](../biol301/LECT04/djot/assets/lect04e-protein/1bkv-triple-helix.animated.webp) | Count the four hemoglobin chains and trace one chain in the short three-chain collagen-like peptide. |
| [05C](../biol301/LECT05/djot/lect05c-nucleic.djot) | [1BNA](../biol301/LECT05/djot/assets/lect05c-nucleic/1bna-paired-bases.animated.webp) | Find where the two DNA strands meet, then follow the paired-base highlights. |
| [18D](../biol301/LECT18/djot/lect18d-telomeres_packaging.djot) | [1AOI](../biol301/LECT18/djot/assets/lect18d-telomeres_packaging/1aoi-nucleosome.animated.webp) | Trace DNA around the histone core before the view tips. |
| [21B](../biol301/LECT21/djot/lect21b-translation_1-genetic_code.djot) | [1GFL](../biol301/LECT21/djot/assets/lect21b-translation_1-genetic_code/1gfl-barrel.animated.webp) | Predict where the highlighted segment lies before the barrel becomes transparent. |
| [21C](../biol301/LECT21/djot/lect21c-translation_2-trna.djot) | [1EHZ](../biol301/LECT21/djot/assets/lect21c-translation_2-trna/1ehz-two-sites.animated.webp) | Locate the anticodon and CCA end of yeast phenylalanine tRNA. The neighboring example uses alanine tRNA. |
| [25B](../biol301/LECT25/djot/lect25b-post-translation.djot) | [1UBQ](../biol301/LECT25/djot/assets/lect25b-post-translation/1ubq-tail.animated.webp) | Follow the sequence trace toward the tail, then read the adjacent linkage diagram. |

In 18C, [origin opening](../biol301/LECT18/djot/assets/lect18c-dna_replication/replication-origin.animated.webp)
on slide 12 shows how two helicases load onto opposite strands. After drawing feedback,
students predict what happens to twist on slide 21. In the
[fork animation](../biol301/LECT18/djot/assets/lect18c-dna_replication/replication-fork.animated.webp)
on slide 22, compare the bracket at 8.3 and 11 seconds. Use slide 23 for feedback.
Both clips combine drawn DNA with DnaB helicase (4ESV). The fork adds a gyrase core (6RKS).
See the [18C source deck](../biol301/LECT18/djot/lect18c-dna_replication.djot) and its
[development notes](../biol301/LECT18/djot/SLIDE_DEVELOPMENT_NOTES.md) for placement and sources.

The legacy [18B B-DNA groove rotation](../biol301/LECT18/djot/assets/lect18b-common_lecture-dna_structure_story/dna18-1bna-atoms.animated.webp)
is a separate 1BNA view in the [18B source deck](../biol301/LECT18/djot/lect18b-common_lecture-dna_structure_story.djot).
The [24C nucleosome](../biol301/LECT24/djot/lect24c-euk_gene_expression_1.djot) remains a static
Goodsell figure.

For an offline classroom view, unzip `output/biol301_molecules.zip` and open
`biol301_molecules/index.html`. The silent player has controls and 12 fixed-structure clips,
including the seven views above. The separate process activity is
`output/biol301_molecules/replication_fork.html`. Use its two pause buttons and feedback,
or compare stills at 7.7 and 10.4 seconds together. Print that page for an activity sheet.
The optional two-page student sheet
`output/biol301_molecules.pdf` covers the six fixed-structure examples. Print in color to preserve
highlights. The zero-based frame choices are 04E 2HHB 40 and 1BKV 120, 05C 40/120, 18D 0/80,
21B 0/80, 21C 0/40, and 25B 20/80. Review per-master credits in `output/biol301_credits/` before
sharing.

To rebuild the player, process activity, and still sheet, install ReportLab and run the
[make_molecules.py](../biol301/practice/make_molecules.py) recipe. It always builds the still
sheet and requires original PNG frames for the selected stills, plus `animation.mp4` and
`poster.webp` for all 12 fixed views. Build the upstream quaternary and showcase outputs first.
The earlier practice edition of the fork animation, poster, and two stills are kept in
`biol301/practice/replication_fork/`. The newer upstream fork has different timing and labels.

```bash
source source_me.sh && python3 biol301/practice/make_molecules.py \
  --animator-output "$HOME/nsh/protein-structure-animator/output" --output-dir output
```

The builder uses the [molecules.html.in](../biol301/practice/molecules.html.in) and
[replication_fork.html.in](../biol301/practice/replication_fork.html.in) templates. The generated
activity is linked from the player.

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

## Glycolysis steps 4 and 5

[Watch the 15-second loop](../prototype/assets/glycolysis_motion/glycolysis.animated.webp) |
[Djot trial](../prototype/glycolysis_motion.djot) |
[Ferrum reaction](../prototype/assets/glycolysis_motion/glycolysis.json) |
[Build and review notes](../prototype/SLIDE_DEVELOPMENT_NOTES.md#glycolysis-motion-trial)

Predict where the six-carbon chain will split. After the split, follow the double bond to
oxygen in the left sugar. The right sugar turns at the end so you can compare the two GAP
molecules. The colors track carbon origins through the loop.

## Glycolysis steps 9 and 10

[Watch the 16-second loop](../prototype/assets/glycolysis_motion/payoff.animated.webp) |
[Djot trial](../prototype/glycolysis_motion.djot) |
[Ferrum reaction](../prototype/assets/glycolysis_motion/payoff.json) |
[Build and review notes](../prototype/SLIDE_DEVELOPMENT_NOTES.md#phosphate-transfer)

Follow the gold phosphorus. It stays with PEP as water leaves in step 9. In step 10
it becomes the third phosphorus in ATP. The oxygen that linked it to the carbon chain
stays with pyruvate.

## Biochemistry lecture 05B

[Watch enolase remove water](../biochem/LECT05/djot/assets/lect05b-enzymes/enolase.animated.webp)
in [slide 28](../biochem/LECT05/djot/lect05b-enzymes.djot). Follow the blue atoms into
water and find the new double bond in teal. The gold phosphorus stays on the carbon chain.
[Ferrum reaction source](../biochem/LECT05/chemistry/enolase.json)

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
