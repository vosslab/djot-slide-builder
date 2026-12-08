# LECT13 source map

## Current deck map

| Master | Current content |
| --- | --- |
| [LECT13A](lect13a-2026_genetics_announcements.djot) | December 8 announcements |
| [LECT13B](lect13b-chromo_alter_3-inversion.djot) | Inversions |
| [LECT13C](lect13c-chromo_alter_4-translocation.djot) | Translocations |
| [LECT13D](lect13d-meiosis_translocation.djot) | Meiosis with translocated chromosomes |

The Chapter 9 masters use the reviewed drawings in `assets/inversion_chromosomes/` and
`assets/translocation_chromosomes/`. Prototype identifiers follow the
[chromosome review](../../../prototype/chromosome_review_part_02.djot). The position effect,
Philadelphia chromosome, numbered complements, and segregation outcomes come
from the companion repository's
[chromosome review renderers](https://github.com/vosslab/svg-creative-tools/tree/main/illustrations/genetics/chromosome_review).
Regenerate the synapsis overview and two-chromatid classroom views with
[inversion_alignments.py](https://github.com/vosslab/svg-creative-tools/blob/main/illustrations/genetics/inversions/inversion_alignments.py).
The 13B inverted-repeat animation comes from
`illustrations/genetics/inversions/inverted_repeat_animation.py` in SVG Creative Tools.
The [BPQ walkthroughs](lect13b_inversion_meiosis_walkthroughs.djot) use
`illustrations/genetics/inversions/inversion_meiosis_walkthrough.py` in SVG Creative Tools.
The gene-order overviews, sparrow cross, balanced gametes, and 13C worked exercise come from
[rearrangement_figures.py](https://github.com/vosslab/svg-creative-tools/blob/main/illustrations/genetics/inversions_and_translocations/rearrangement_figures.py).
The 13C BPQ visual problem uses `illustrations/genetics/inversions_and_translocations/reciprocal_bpq_walkthrough.py`
in SVG Creative Tools to redraw the bank item and its intermediate steps.
The 13D quadrivalent animation uses `illustrations/genetics/translocation_meiosis/pairing_animation.py` in SVG Creative Tools.
The spindle orientation diagrams use `illustrations/genetics/translocation_meiosis/spindle_orientations.py` in SVG Creative Tools.
The 13B normal-crossover refresher, 13C insertional comparison, and 13D Robertsonian lead-in use
`c22_single_crossover.py`, `c01_insertional_translocation.py`, and `c66_robertsonian_fusion.py`
respectively in the SVG Creative Tools `illustrations/genetics/chromosome_review/` directory.
The 13C Philadelphia chromosome animation uses
`illustrations/genetics/chromosome_review/c61_philadelphia_chromosome.py` in SVG Creative Tools.
The [regeneration instructions](../../../prototype/README.md#chromosome-animations) explain how to
preview each recipe and update the WebPs used by the lecture slides.
The translocation stages, generic gametes, and chromosome 2 fusion build through
[meiosis_figures.py](https://github.com/vosslab/svg-creative-tools/blob/main/illustrations/genetics/translocation_meiosis/meiosis_figures.py).

| Current PDF pages | Prototype | Teaching check |
| --- | --- | --- |
| 13B / 7-8 | Inverted-repeat recombination | Two gold repeats on the same chromatid align. The folded interval turns continuously through the schematic exchange, then the loop opens to show A, B, C, X, Y, Z in reverse order. |
| 13B / 9 | Five-locus pairing loop | Standard ABCDE and inverted ADCBE pair across the broad loop. The pale B-D span follows the inverted chromatid. |
| 13B / 10-11 | Two-chromatid schematic | The gene orders survive segregation without an exchange in the loop. Prophase I pairing precedes metaphase I spindle alignment. |
| 13B / 12-13 | C22 normal crossover refresher | Two nonsister chromatids exchange tips to make two parental and two recombinant chromatids. Compare this ordinary outcome with a crossover inside an inversion loop. |
| 13B / 15, 19-20 | Two-chromatid schematic | Matching loci align in both loops. The centromeres lie outside for paracentric and inside for pericentric. |
| 13B / 16 | Standard and inverted gene orders | The C-E interval reverses outside the centromere. A heterozygote forms a loop. Two homologs with the same inversion line up directly. |
| 13B / 17 | Two-chromatid schematic after C56 | At metaphase I, spindle fibers from both poles attach to the dicentric product. The acentric product has zero attachments. |
| 13B / 21 | Two-chromatid schematic after C58 | Each recombinant attaches to its own pole through one centromere and carries a duplication and deletion. |
| 13B / 22 | Inversion gene-order comparison | Reversing C through D includes the centromere. Reversing E through F stays within one arm. |
| 13B / 24-28 | BPQ paracentric worked example | Use the crossover checklist. Turn the lower chromatid, trace both joins at F-G, then count two and zero centromeres. |
| 13B / 29-32 | BPQ pericentric worked example | Make the same F-G joins. Both products get one centromere and carry reciprocal duplications and deletions. |
| 13B / 34-36 | Two-chromatid schematic after C59 | B/b, C/c, and D/d line up. The first crossover is between B/b and C/c, and the second is between C/c and D/d. |
| 13B / 37-41 | Inversion testcross | Find two crossovers flanking C and read the recombinant in its physical gene order. |
| 13B / 42-48 | Inversion ancestry exercise | Reverse one block at a time to connect sequences (c), (d), (a), and (b). |
| 13B / 50 | C60 | The inversion places w+ next to heterochromatin. |
| 13B / 59-60 | Sparrow chromosome 2 | The white-striped parent carries 2m. Half the offspring inherit it. |
| 13C / 5-6 | C01 insertional translocation comparison | E and F move from a donor into a recipient between L and M. This is a one-way insertion, before the lecture turns to reciprocal exchange. |
| 13C / 11-13 | Semisterility | Compare intact segment sets after alternate segregation with duplications and deletions after adjacent segregation. Work through the half-fertility model using maize ovules. |
| 13C / 15-16 | Disorders caused by translocations | Compare a normal smear with a CML smear. Trace how an acquired translocation in a blood-forming cell spreads to its descendants. See the [photo credits](LECT13_REVIEW.md#december-8-blood-smear-comparison). |
| 13C / 18-19 | Philadelphia chromosome animation | Chromosomes 9 and 22 exchange tips. The BCR-side and ABL1-side bands join on the shorter derivative 22, making BCR::ABL1. |
| 13C / 20-21 | C61 and BCR::ABL1 | Follow the chromosome 22 centromere to the Philadelphia chromosome, then follow the two genes into their fusion and explain its effect on cell growth. |
| 13C / 23-24 | Rearrangement worksheet | Invert or delete C-E as separate changes to the original blue chromosome. |
| 13C / 26-34 | Reciprocal exchanges | Use the cut, join, and count checklist. Follow the four pieces through both exchanges. Turn MNOPQRS and FG before joining Pair 2. |
| 13C / 36-40 | Centromere placements | Mark the centromeres on the cut pieces and carry them through each join. Moving the red centromere to T-U switches the pair with one per product. |
| 13C / 42-44 | BPQ visual quiz item ffd1_6f73 | Cut at F-G and T-U. Compare choice A's internal cap with choice D's valid G-T join. |
| 13D / 9-13, 15-16 | Translocation pairing sequence | The sequence introduces the exchanged segments and centers the two sets of replicated chromosomes. The pairing divider is on slide 14. |
| 13D / 17-18 | Quadrivalent animation | Chromosomes 1 and 3 turn together, then 2 and 4 close the cross. Both formats use the same fixed view and chromosome dimensions. |
| 13D / 19 | Four-way junction | The original slide 27 remains as a static view of the final pairing. |
| 13D / 21-25 | Spindle attachments | Trace the centromeres, compare one pattern per slide, then count both alternate routes in the exercise model. |
| 13D / 27-28 | Spindle pairs to gametes | Use the chromosome pairs at opposite poles to infer the two gamete types from each segregation pattern. The gamete section begins on slide 26. |
| 13D / 32-39 | C63 and C64 | Use the reciprocal segregation checklist to trace the six fly gamete types and predict the surviving offspring. The normal Y belongs to the normal 2 + 3 pair. |
| 13D / 41-48 | C65 and 4;12 worked problem | Count two balanced and four unbalanced gamete types and calculate their proportions under the given assumptions. |
| 13D / 50-51 | C66 Robertsonian fusion animation | Intact acrocentric chromosomes align near their centromeres. A crossover-like exchange forms the fused long-arm chromosome and short-arm product together, then the short-arm product is usually lost. The following static diagram holds the completed result for discussion. |
| 13D / 52 | C66 | The long arms fuse near their centromeres, leaving a short-arm product that is usually lost. |
| 13D / 53 | Human chromosome 2 fusion | Two ancestral chromosomes join at their telomeres, and one ancestral centromere becomes inactive. |
| 13D / 57-59 | Robertsonian checklist and C67 | Identify the three chromosomes and follow the fusion through the three spindle orientations. |
| 13D / 60-62 | C68 and long-arm counts | Count the long arms in each gamete. The fusion with normal 21 gives the zygote a third 21q after fertilization. |

## Historical conversion map

Reviewed November 9, 2026. Original numbers include hidden slides. Djot numbers refer to
the expanded master including additions and hidden slides. PDF pages omit hidden slides.
The deck names and slide numbers below describe the original conversion.

See [LECT13_REVIEW.md](LECT13_REVIEW.md) for source roles, repairs, and limitations.

## lect13a-2026_genetics_announcements

December 8 announcement inventory after the November 30 refresh. The lecture review records
sources, visibility, and updates still dependent on the lecture date.

| Djot | PDF | Hidden | Title or layout |
| --- | --- | --- | --- |
| 1 | 1 | no | Lecture 13A / Announcements / Dr. Neil Voss / December 8, 2026 |
| 2 | 2 | no | Today's Agenda |
| 3 | 3 | no | Icebreaker |
| 4 | 4 | no | Next Week: December 15, 2026 |
| 5 | 5 | no | Informational Slides |
| 6 | 6 | no | YouTube channel |
| 7 | 7 | no | Stump the Vibe Coder #40 |
| 8 | 8 | no | Discord Server |
| 9 | 9 | no | Office Hours |
| 10 | 10 | no | Ways to Contact Dr. Voss |
| 11 | 11 | no | Message the Instructor Anonymously |
| 12 | 12 | no | Course Content |
| 13 | 13 | no | New, Free OER Textbook |
| 14 | 14 | no | Syllabus Links |
| 15 | 15 | no | PREVIEW Slides |
| 16 | 16 | no | Grading and Assessment |
| 17 | 17 | no | Assignments, Quizzes, and Exams |
| 18 | 18 | no | Graded vs Total Percentage |
| 19 | 19 | no | Exam/Quiz |
| 20 | 20 | no | Exam and Quiz Schedule |
| 21 | 21 | no | Don't Panic |
| 22 | 22 | no | Illness Policy |
| 23 | 23 | no | Exam |
| 24 | 24 | no | Final Exam: December 15 |
| 25 | 25 | no | In-Person Exam Rules |
| 26 | 26 | no | What to Bring to the Exam |
| 27 | 27 | no | Reviewing Old Quiz Questions |
| 28 | 28 | no | Assignments Before the Final Exam |
| 29 | 29 | no | Quiz |
| 30 | 30 | no | Quiz System Information |
| 31 | 31 | no | Optional Group Quizzes |
| 32 | 32 | no | Low Quiz Grades |
| 33 | 33 | no | Weekly Assignments |
| 34 | - | yes | Student Profile |
| 35 | - | yes | Discord Signup |
| 36 | - | yes | Homework Due Dates (Part 1) |
| 37 | 34 | no | Homework Due Dates (Part 2) |
| 38 | 35 | no | General Announcements |
| 39 | - | yes | Spring Registration |
| 40 | - | yes | Spring 2027 Registration |
| 41 | - | yes | Dr. Voss Upcoming Courses |
| 42 | - | yes | Biochemistry Lecture |
| 43 | - | yes | Biochemistry Lab |
| 44 | - | yes | Cellular and Molecular Biology |
| 45 | - | yes | Biology and Ethics in Film |
| 46 | 36 | no | Course Evaluations |
| 47 | 37 | no | Course Evaluations |
| 48 | 38 | no | Course Evaluations |
| 49 | 39 | no | Final Exam Question Reduction |
| 50 | 40 | no | Course Evaluation Response Rate |
| 51 | - | yes | Schaumburg Natural Science Club |
| 52 | - | yes | Schaumburg Natural Science Club |
| 53 | 41 | no | THE END |

## lect13b-chromo_alter_3-inversion

Original: `lect13b-chromo_alter_3-inversion.odp`. Import report: `assets/lect13b-chromo_alter_3-inversion/import_report.json`.

Added slides:

- Djot 2: Learning Objectives.
- Djot 3: Chromosome Abnormalities: Inversions.
- Djot 47: Key Takeaways.

| Source ODP | Source PDF | Djot | New PDF | Hidden | Replace | Title |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 1 | no | no | Lecture 13B / Chromosome Abnormalities: Inversions / Chapter 9 / Dr. Neil Voss / December 8, 2026 |
| 2 | 2 | 4 | 4 | no | no | Alterations of Chromosome Structure |
| 3 | 3 | 5 | 5 | no | no | Inversions |
| 4 | 4 | 6 | 6 | no | no | Inversion |
| 5 | 5 | 7 | 7 | no | no | Ectopic Recombination resulting in inversion |
| 6 | 6 | 8 | 8 | no | no | Homologous chromosome pairing with an inversion |
| 7 | 7 | 9 | 9 | no | no | No crossing over in an inversion loop = good |
| 8 | 8 | 10 | 10 | no | yes | (untitled) |
| 9 | 9 | 11 | 11 | no | no | Paracentric Inversion |
| 10 | 10 | 12 | 12 | no | no | Paracentric Inversion |
| 11 | 11 | 13 | 13 | no | no | (untitled) |
| 12 | 12 | 14 | 14 | no | yes | Paracentric (beside) Inversion |
| 13 | 13 | 15 | 15 | no | no | Pericentric Inversion |
| 14 | 14 | 16 | 16 | no | yes | Pericentric (around) Inversion |
| 15 | 15 | 17 | 17 | no | no | (untitled) |
| 16 | 16 | 18 | 18 | no | no | Pericentric (around) Inversion |
| 17 | 17 | 19 | 19 | no | no | (untitled) |
| 18 | 18 | 20 | 20 | no | no | Summary |
| 19 | 19 | 21 | 21 | no | no | (untitled) |
| 20 | 20 | 22 | 22 | no | no | (untitled) |
| 21 | 21 | 23 | 23 | no | yes | (untitled) |
| 22 | 22 | 24 | 24 | no | yes | (untitled) |
| 23 | 23 | 25 | 25 | no | no | (untitled) |
| 24 | 24 | 26 | 26 | no | no | (untitled) |
| 25 | 25 | 27 | 27 | no | yes | (untitled) |
| 26 | 26 | 28 | 28 | no | no | (untitled) |
| 27 | 27 | 29 | 29 | no | no | (untitled) |
| 28 | 28 | 30 | 30 | no | yes | (untitled) |
| 29 | 29 | 31 | 31 | no | yes | (untitled) |
| 30 | 30 | 32 | 32 | no | yes | (untitled) |
| 31 | 31 | 33 | 33 | no | yes | (untitled) |
| 32 | 32 | 34 | 34 | no | no | Position-effect Variegation (PEV) |
| 33 | 33 | 35 | 35 | no | no | Position-effect Variegation (PEV) |
| 34 | 34 | 36 | 36 | no | yes | (untitled) |
| 35 | 35 | 37 | 37 | no | no | The Sparrow with Four Sexes |
| 36 | 36 | 38 | 38 | no | no | (untitled) |
| 37 | 37 | 39 | 39 | no | no | White Stripe |
| 38 | 38 | 40 | 40 | no | no | Tan Stripe |
| 39 | 39 | 41 | 41 | no | no | (untitled) |
| 40 | 40 | 42 | 42 | no | no | (untitled) |
| 41 | 41 | 43 | 43 | no | no | (untitled) |
| 42 | 42 | 44 | 44 | no | no | How Four Sexes |
| 43 | 43 | 45 | 45 | no | no | (untitled) |
| 44 | 44 | 46 | 46 | no | no | References |
| 45 | 45 | 48 | 48 | no | no | THE END |

## lect13c-chromo_alter_4-translocation

Original: `lect13c-chromo_alter_4-translocation.odp`. Import report: `assets/lect13c-chromo_alter_4-translocation/import_report.json`.

Added slides:

- Djot 2: Learning Objectives.
- Djot 3: Chromosome Abnormalities: Translocations.
- Djot 30: Key Takeaways.

| Source ODP | Source PDF | Djot | New PDF | Hidden | Replace | Title |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 1 | no | no | Lecture 13C / Chromosome Abnormalities: Translocations / Chapter 9 / Dr. Neil Voss / December 8, 2026 |
| 2 | 2 | 4 | 4 | no | no | Alterations of Chromosome Structure |
| 3 | 3 | 5 | 5 | no | no | Translocations |
| 4 | 4 | 6 | 6 | no | no | Translocation |
| 5 | 5 | 7 | 7 | no | no | Translocations |
| 6 | 6 | 8 | 8 | no | yes | Semi-sterility |
| 7 | 7 | 9 | 9 | no | yes | Disorders Caused by Translocations |
| 8 | 8 | 10 | 10 | no | yes | (untitled) |
| 9 | 9 | 11 | 11 | no | no | (untitled) |
| 10 | 10 | 12 | 12 | no | yes | (untitled) |
| 11 | 11 | 13 | 13 | no | no | (untitled) |
| 12 | 12 | 14 | 14 | no | no | (untitled) |
| 13 | 13 | 15 | 15 | no | yes | (untitled) |
| 14 | 14 | 16 | 16 | no | yes | (untitled) |
| 15 | 15 | 17 | 17 | no | yes | (untitled) |
| 16 | 16 | 18 | 18 | no | yes | (untitled) |
| 17 | 17 | 19 | 19 | no | yes | (untitled) |
| 18 | 18 | 20 | 20 | no | yes | (untitled) |
| 19 | 19 | 21 | 21 | no | yes | (untitled) |
| 20 | 20 | 22 | 22 | no | no | (untitled) |
| 21 | 21 | 23 | 23 | no | yes | (untitled) |
| 22 | 22 | 24 | 24 | no | no | (untitled) |
| 23 | 23 | 25 | 25 | no | no | (untitled) |
| 24 | 24 | 26 | 26 | no | no | Typical Quiz Question |
| 25 | 25 | 27 | 27 | no | yes | Typical Quiz Question |
| 26 | 26 | 28 | 28 | no | no | Typical Quiz Question |
| 27 | 27 | 29 | 29 | no | yes | Typical Quiz Question |
| 28 | 28 | 31 | 31 | no | no | THE END |

## lect13d-meiosis_translocation

Original: `lect13d-meiosis_translocation.odp`. Import report: `assets/lect13d-meiosis_translocation/import_report.json`.

Added slides:

- Djot 2: Learning Objectives.
- Djot 3: Meiosis with Translocated Chromosomes.
- Djot 61: Key Takeaways.

| Source ODP | Source PDF | Djot | New PDF | Hidden | Replace | Title |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | 1 | 1 | no | no | Lecture 13D / Meiosis with Translocated Chromosomes / Chapter 9 / Dr. Neil Voss / December 8, 2026 |
| 2 | 2 | 4 | 4 | no | no | Translocation |
| 3 | 3 | 5 | 5 | no | no | Translocations |
| 4 | 4 | 6 | 6 | no | yes | Translocations |
| 5 | 5 | 7 | 7 | no | no | Translocations |
| 6 | 6 | 8 | 8 | no | no | Separation of Translocated Chromosomes During Cell Division |
| 7 | 7 | 9 | 9 | no | yes | Original Chromosomes |
| 8 | 8 | 10 | 10 | no | yes | Translocation Event |
| 9 | 9 | 11 | 11 | no | yes | Translocation Event |
| 10 | 10 | 12 | 12 | no | yes | Translocation Event |
| 11 | 11 | 13 | 13 | no | yes | Duplicate DNA to Form Sister Chromatids |
| 12 | 12 | 14 | 14 | no | yes | Time for Cell Division |
| 13 | 13 | 15 | 15 | no | yes | Time for Cell Division |
| 14 | 14 | 16 | 16 | no | yes | Time for Cell Division |
| 15 | 15 | 17 | 17 | no | yes | Time for Cell Division |
| 16 | 16 | 18 | 18 | no | yes | Time for Cell Division |
| 17 | 17 | 19 | 19 | no | yes | Time for Cell Division |
| 18 | 18 | 20 | 20 | no | yes | Time for Cell Division |
| 19 | 19 | 21 | 21 | no | yes | Time for Cell Division |
| 20 | 20 | 22 | 22 | no | yes | Time for Cell Division |
| 21 | 21 | 23 | 23 | no | yes | Time for Cell Division |
| 22 | 22 | 24 | 24 | no | yes | Time for Cell Division |
| 23 | 23 | 25 | 25 | no | yes | Time for Cell Division |
| 24 | 24 | 26 | 26 | no | yes | Time for Cell Division |
| 25 | 25 | 27 | 27 | no | yes | Time for Cell Division |
| 26 | 26 | 28 | 28 | no | no | Spindle Binding during Cell Division |
| 27 | 27 | 29 | 29 | no | yes | Three Forms of Meiosis for Translocation Heterozygote |
| 28 | 28 | 30 | 30 | no | yes | Three Forms of Meiosis for Translocation Heterozygote |
| 29 | 29 | 31 | 31 | no | yes | Three Forms of Meiosis for Translocation Heterozygote |
| 30 | 30 | 32 | 32 | no | yes | Three Forms of Meiosis for Translocation Heterozygote |
| 31 | 31 | 33 | 33 | no | no | Determine the Possible Gametes |
| 32 | 32 | 34 | 34 | no | yes | Rules of the Three Forms |
| 33 | 33 | 35 | 35 | no | yes | Each Form produces only two different gametes |
| 34 | 34 | 36 | 36 | no | yes | Each Form produces only two different gametes |
| 35 | 35 | 37 | 37 | no | no | Balancing Translocation |
| 36 | 36 | 38 | 38 | no | no | (untitled) |
| 37 | 37 | 39 | 39 | no | yes | Rules of the Three Forms |
| 38 | 38 | 40 | 40 | no | yes | (untitled) |
| 39 | 39 | 41 | 41 | no | yes | (untitled) |
| 40 | 40 | 42 | 42 | no | yes | (untitled) |
| 41 | 41 | 43 | 43 | no | yes | (untitled) |
| 42 | 42 | 44 | 44 | no | yes | (untitled) |
| 43 | 43 | 45 | 45 | no | yes | (untitled) |
| 44 | 44 | 46 | 46 | no | yes | Rules of the Three Forms |
| 45 | 45 | 47 | 47 | no | yes | Rules of the Three Forms |
| 46 | 46 | 48 | 48 | no | yes | (untitled) |
| 47 | 47 | 49 | 49 | no | yes | (untitled) |
| 48 | 48 | 50 | 50 | no | yes | (untitled) |
| 49 | 49 | 51 | 51 | no | yes | (untitled) |
| 50 | 50 | 52 | 52 | no | yes | (untitled) |
| 51 | 51 | 53 | 53 | no | no | Robertsonian Translocations |
| 52 | 52 | 54 | 54 | no | no | Robertsonian Translocations |
| 53 | 53 | 55 | 55 | no | yes | The proposed mechanism for the creation of the long human chromosome 2 by fusion of two shorter chromosomes |
| 54 | 54 | 56 | 56 | no | yes | (untitled) |
| 55 | 55 | 57 | 57 | no | yes | (untitled) |
| 56 | 56 | 58 | 58 | no | no | (untitled) |
| 57 | 57 | 59 | 59 | no | no | (untitled) |
| 58 | 58 | 60 | 60 | no | yes | (untitled) |
| 59 | 59 | 62 | 62 | no | no | THE END |
