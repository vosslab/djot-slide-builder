# Lecture 15 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

OpenStax passages below are by Mary Ann Clark, Jung Choi, and Matthew Douglas (2018), *Biology
2e*. Barkley and Major (2018), *Interactive Lecturing: A Handbook for College Faculty*, section
"Asking Students Questions," grounds individual commitment, peer explanation, and revision as
design rationale.

## December 24, 2026 course artwork

### Receptor models

The BIOL 301 course team drew the receptor models in
[assets/lect15c-cell_comm_2-reception/](assets/lect15c-cell_comm_2-reception/). They use a common
membrane cross-section and independently drawn receptor shapes. [OpenStax *Biology 2e*, section 9.1](https://openstax.org/books/biology-2e/pages/9-1-signaling-molecules-and-cellular-receptors)
supplies the concepts. Spring 2024 Lecture 15C pp. 35, 56-60, and 63-65 and Lecture 16C pp. 109 and
111 supply the earlier GPCR, receptor tyrosine kinase (RTK), and ligand-gated ion channel (LGIC)
comparisons.

| Current placement | Original BIOL 301 model | What to trace |
| --- | --- | --- |
| 15C:11.1 | `gpcr-chain-topology.drawn.svg` | Follow one chain through seven numbered crossings from its extracellular N terminus to its cytosolic C terminus. |
| 15C:15.1 | `rtk-model-bound-monomers.drawn.svg` | Each separated receptor binds a ligand outside. |
| 15C:16.1 | `rtk-model-paired-receptors.drawn.svg` | The ligand-bound pair brings the kinase domains close. |
| 15C:17.1 | `rtk-model-partner-phosphorylation.drawn.svg` | Each kinase transfers phosphate from ATP to an example tyrosine on the partner tail. |
| 15C:18.1 | `rtk-model-relay-docking.drawn.svg` | An SH2 adaptor docks on one of the phosphorylated tyrosines. |
| 15C:20.1-22.1 | `lgic-model-closed.drawn.svg`, `lgic-model-open.drawn.svg`, `lgic-model-reset.drawn.svg` | Ligand binding at a side pocket opens a continuous ion path. Ions that crossed remain in the cytosol after closure. |
| 15C:50.1 and 16C:44.1 | `rtk-model-recap.drawn.svg` | Review the four RTK states in one membrane strip. |

15C:12.1 follows with a folded complex. See [Protein structure studies](#protein-structure-studies).
16C:45.1 applies the same three LGIC states to a
[course recap](../../LECT16/djot/assets/lect16c-chapter_8-11-review/lgic-model-recap.drawn.svg).

The earlier course models occupied the same 15C slots. They were `gpcr-seven-transmembrane.drawn.svg`
(11), `rtk-ligand-binding.drawn.svg`, `rtk-dimerization.drawn.svg`, `rtk-autophosphorylation.drawn.svg`,
and `rtk-relay-recruitment.drawn.svg` (15-18), `lgic-closed-state.drawn.svg`, `lgic-open-state.drawn.svg`,
and `lgic-reset-state.drawn.svg` (20-22), and `rtk-activation-review.drawn.svg` (50).

### Phosphate switches

- **15D:3.1, A Phosphate Changes Protein Activity.** OpenAI Codex drew
  [phosphorylation-opposite-activity.drawn.svg](assets/lect15d-cell_comm_3-transduction/phosphorylation-opposite-activity.drawn.svg)
  for BIOL 301. Compare increased activity of relay kinase 2 with decreased activity of
  glycogen synthase after phosphorylation. The model uses qualitative activity states. Discuss
  free energy for the full coupled reaction. [Glycogen metabolism reference](https://www.ncbi.nlm.nih.gov/books/NBK534820/).
- **15D:4.1 and 23.1, kinase and phosphatase reactions.** OpenAI Codex drew
  [phosphate-transfer-and-release.drawn.svg](assets/lect15d-cell_comm_3-transduction/phosphate-transfer-and-release.drawn.svg)
  for BIOL 301. Follow ATP into and ADP out of the kinase reaction, then water into and inorganic
  phosphate out of the phosphatase reaction. The same model returns in Study Figures.
  [OpenStax *Biology 2e*, section 9.2](https://openstax.org/books/biology-2e/pages/9-2-propagation-of-the-signal).

These models replace Neil R. Voss's `phosphorylation-energy.drawn.svg` and `kinase-transfer.drawn.svg`
at 15D:3.1 and 4.1, and the course team's `phosphorylation-cycle.drawn.svg` at 15D:23.1.
Spring 2024 Lecture 15D pp. 4-5 and 8 supplied context for the earlier teaching sequence.

### Ferrum composition and source records

The December 28 illustration pass used Ferrum Chemical Forge 26.12.0 with a line width of
3.1, atom font size of 21, bond width of 8, and wedge width of 12 in Ferrum document units.
The [course Ferrum helper](../../chemistry/ferrum.py) validates each CDML document, renders it
through the CLI, and composes whole structures with uniform scaling. The revised SVGs record
the source and isomeric SMILES in their metadata. Visible captions use Atkinson Hyperlegible Next.

- `steroid-13-eicosanoids.drawn.svg` groups three ring-containing mediators above two open-chain
  leukotrienes in a 1250 x 610 view. Ferrum highlights ring bonds in `#91dfcf`. The PubChem CIDs in
  reading order are 5280723, 5280497, 5282411, 5280492 and 5280879.
  [Lipid catalog](../../LECT04/chemistry/lipids.yaml)
- `steroid-15-overview.drawn.svg` places cholesterol (CID 5997) at left. In the 1090 x 600 view,
  the right grid shows testosterone (6013), estradiol (5757), cortisol (5754) and aldosterone (5839)
  in reading order. [Lipid catalog](../../LECT04/chemistry/lipids.yaml),
  [carbon catalog](../../LECT03/chemistry/carbon.yaml)
- `steroid-18-pathways.drawn.svg` aligns cholesterol (5997), pregnenolone (8955) and progesterone
  (5994) above the three selected branches in a 995 x 630 view. The precursors use full structures.
  [Lipid catalog](../../LECT04/chemistry/lipids.yaml),
  [KEGG steroid hormone biosynthesis](https://www.kegg.jp/pathway/map00140)
- `steroid-21-structures-aromatase.drawn.svg` places cholesterol (5997) above two reaction rows.
  The upper row shows androstenedione (6128) to estrone (5870) and the lower row shows testosterone
  (6013) to estradiol (5757). The enzyme labels sit above the corresponding arrows in the
  980 x 730 view. [Lipid catalog](../../LECT04/chemistry/lipids.yaml),
  [carbon catalog](../../LECT03/chemistry/carbon.yaml)
- The unplaced [trenbolone acetate card](assets/lect15c-cell_comm_2-reception/steroid-19-trenbolone-acetate.drawn.svg)
  uses the [PubChem CID 66359](https://pubchem.ncbi.nlm.nih.gov/compound/66359) stereoisomer
  (8S,13S,14S,17S). Its [lipid catalog entry](../../LECT04/chemistry/lipids.yaml) includes the
  equivalent isomeric SMILES with both ring-junction hydrogens explicit. Ferrum 26.12.0 draws their
  solid and hashed wedges, the red oxygen labels, and the four (S) annotations. Rebuild this card with
  `source source_me.sh && python3 -c 'from biol301.LECT04.chemistry import lipids; lipids.archived_trenbolone()'`.
  The *Trenbolone* slide uses the separate `recording/` version.
- `camp-structure.drawn.svg` places cAMP (6076) in a 1025 x 444 panel at (32, 49) within a
  1100 x 570 view. The 3&prime; and 5&prime; leaders use Ferrum CDML positions at zero-based SMILES indices
  2 and 0 respectively with the same transform as the structure.
  [Signaling molecule catalog](../../LECT13/chemistry/light.yaml)
- `pip2-cleavage.drawn.svg` places a membrane schematic above the Ferrum structures in a
  1050 x 774 view. The PIP&#x2082; (5497157, 18:0 and 20:4 tails) panel is (12, 199, 693, 262), DAG
  (6438587) is (12, 489, 673, 233), and IP&#x2083; (21761708) is (716, 476, 312, 247), in x, y, width,
  height order. The IP&#x2083; panel leaves space between the lowest oxygen and the product label.
  Ferrum's matched-view recipe supplies the geometry. Phosphorus highlights use
  `#ffd079` at zero-based PIP&#x2082; indices 24, 36 and 41 and IP&#x2083; indices 7, 13 and 18.
  [Signaling molecule catalog](../../LECT13/chemistry/light.yaml)

The [reception recipe](../chemistry/reception.py) composes the steroid and eicosanoid comparisons
from the L04 lipid and course-wide molecule catalogs. Run the following commands from the
repository root. The first rebuilds the steroid overview and pathways in both locations, the
aromatase figure, and the recording's trenbolone card. The second rebuilds both eicosanoid
copies. The third regenerates the four odorant question and answer figures with their original
captions and centered double bonds. The fourth rebuilds cAMP and PIP&#x2082;.

```bash
source source_me.sh && python3 -c 'from biol301.LECT04.chemistry import lipids; lipids.reception()'
source source_me.sh && python3 -c 'from biol301.LECT04.chemistry import lipids; lipids.eicosanoids()'
source source_me.sh && python3 -c 'from biol301.LECT04.chemistry import lipids; lipids.odorants()'
source source_me.sh && python3 -m biol301.LECT15.chemistry.signaling
```

## Protein structure studies

- **15C:12.1, beta2-adrenergic receptor and Gs.** The
  [BIOL 301 cutaway](assets/lect15c-cell_comm_2-reception/gpcr-g-protein-coupling.drawn.svg)
  shows where BI-167107 binds in the outer half of the receptor and where the G alpha s alpha5
  helix docks below the membrane. The agonist and the helix positions follow the deposited
  agonist-bound, nucleotide-free complex. The membrane orientation follows OPM. The bilayer
  and the cutaway are schematic. The drawing omits the T4 lysozyme fusion and Nb35 nanobody
  used for crystallization. [PDB 3SN6](https://www.rcsb.org/structure/3SN6),
  [wwPDB CC0 coordinate policy](https://www.wwpdb.org/about/usage-policies),
  [Rasmussen et al. (2011)](https://doi.org/10.1038/nature10361),
  [OPM orientation](https://www.oprlm.org/proteins/419).
- Students use the docking site and nucleotide-free state to place the snapshot after GDP
  release and before GTP binding in the working cycle. The cutaway replaces
  `beta2-gs-3sn6.image.webp`, the earlier BIOL 301 view of the published assembly with
  course-assigned chain colors. Both views credit the rendering tool. Its upstream source
  code carries AGPL-3.0 and its upstream non-code materials carry CC BY 4.0.
  [Goodsell Oxillustrate](https://github.com/vosslab/goodsell-oxillustrate-rs).
- The topology model on 11 still shows the seven crossings, and the cycle on 13 still
  shows the full sequence.

## [lect15b-cell_comm_1-intro.djot](lect15b-cell_comm_1-intro.djot)

Section 9.1, "Signaling Molecules and Cellular Receptors," supports signal types and
receptor-dependent target response. The match list has no ready-to-use BPQ for this introduction.
"Which Cell Responds?" follows the endocrine figure: 60 seconds for an individual choice and
evidence, then 45 seconds for partner explanation and revision. Adjacent feedback distinguishes
a hormone's blood route from receptor-dependent response. A bridge leads to Lecture 15C.

Original flow remains: direct connections and recognition, paracrine, synaptic, and endocrine
signals, hormone examples, yeast mating-factor exchange and fusion, and bacterial aggregation.

Slide 10 revises Neil R. Voss's original BIOL 301 course drawing to show separate cell membranes.
The drawing widens the synaptic cleft for readability. The impulse arrow ends inside the axon
terminal, and free transmitter dots sit between the two cells. Receptors span the target cell's
membrane with empty binding pockets facing the cleft. In "Can the Transmitter Still Bind?" (slide
10), students have 20 seconds to point to a binding pocket and make a prediction. The answer
appears on the same slide as the drawing. Matching transmitter already in the gap can still bind
when vesicle release stops. Slide 11, "Read the Rest of the Route," then traces signal movement
and relay. Bolsover et al.,
*Cell Biology: A Short Course*, 2nd ed. (Wiley, 2004),
chapter 16, "Intracellular Signaling," Review Questions Q5
(`Cell_Biology_A_Short_Course_Second_Edition-Bolsover-2004.md:11411`) prompted the distinction
between electrical arrival and the presynaptic events it triggers. The course question uses a
new release-block case to test access to the target receptors.

Slide 9 replaces a tiny panel of three stacked legacy diagrams with one unchanged OpenStax
*Biology 2e* section 9.1, Figure 9.2 image in a two-panel overview. The visual shows autocrine,
gap-junction, paracrine, and endocrine signaling. The matching activity uses this figure to
compare routes in four new cases. The visible credit follows the OpenStax license
directions on PDF page 4; the source figure and section wording were checked on page 258. The
asset is `assets/lect15b-cell_comm_1-intro/openstax-9-1-forms-of-signaling.jpg`, copied from
`biol301/old/OpenStax/biology-2e/9-1-signaling-molecules-and-cellular-receptors.docx`,
`word/media/rId28.so` (SHA-256
`6bdd9b232c37b923fec9732a3567afe02ca0a3bc1a7d9c0bc8360c96b51f4eb1`).

## [lect15c-cell_comm_2-reception.djot](lect15c-cell_comm_2-reception.djot)

Section 9.1 supports ligand specificity, intracellular receptors, transcription effects, and
GPCR, RTK, and LGIC activation. The hormone material frames hormones as signals carried to
distant target cells; in vertebrates, endocrine glands release them into the blood. A target's
receptors determine whether it responds. "Predict the Receptor's First Move" asks students to
match all three cases and predict one early measurable change for each (90 seconds individual,
60 seconds to compare or check and revise). Slide 24 keys the three changes after the break.

The adapted receptor-clue material is from
`problems/matching_sets/cell_biology/cell_receptors.yml` in the Biology Problems
repository and is visibly credited as Neil R. Voss, *Biology Problems* (CC BY 4.0). It supports
receptor activation comparisons, not the retained steroid, odor, sports, or other examples.
The receptor summary was corrected: ligand-bound cytoplasmic receptors can move to the nucleus
and regulate gene expression. Receptor location alone does not determine outcome. Captions on
20 image-heavy slides were condensed, mixed image/text slots were separated, and all 31 mapped
repair flags were addressed.

In the optional *Hormone Structures and Context* section, *Trenbolone* separates receptor binding
from measured animal outcomes. It cites the FDA and the binding paper by Wilson et al. (2002),
https://pubmed.ncbi.nlm.nih.gov/12441365/. *Fast Twitch Muscle Cells* qualifies fast glycolytic
fibers and connects them to androgen-receptor signaling (OpenStax, *Anatomy and Physiology*, ch. 10).
*Gynecomastia* defines the condition and uses Meat Loaf's film work as historical context. The slide
cites Endotext and obituaries.

Earlier 15C slides 17 and 19-22 covered these examples in a different order. The archived U.S.
anabolic-steroid use estimate was from Pope et al. (2014), https://pubmed.ncbi.nlm.nih.gov/24112239/.
The earlier cattle statement specified weight gain (FDA), the Sochi example named substances
(McLaren report, Part II, p. 44), and the aggression discussion cited the Chegeni et al. (2021)
review, https://pubmed.ncbi.nlm.nih.gov/33745011/.

## Objective check 15C

Before showing the diagrams on physical slides 4 and 5, give students 20 seconds on slide 3 to
sketch a surface receptor and an intracellular receptor. Use 10 seconds to compare or check the
solid ligand arrows and dashed signal arrows. Trace the existing original BIOL 301 diagrams on
slides 4 and 5 and have students revise both routes. At the surface receptor, the ligand stops at
the outer face while the receptor relays information inside. In the second sketch, the steroid
itself diffuses across to bind the intracellular receptor. Students then apply the same spatial
reasoning to aldosterone on slide 6 and to the cytosolic relay on slide 9. The model follows Bruce
Alberts, Alexander Johnson, Julian Lewis, Martin Raff, Keith Roberts, and Peter Walter,
*Molecular Biology of the Cell*, 4th ed. (2002), chapter 15, Figure 15-3, and
[OpenStax *Biology 2e*, section 9.1](https://openstax.org/books/biology-2e/pages/9-1-signaling-molecules-and-cellular-receptors).

## [lect15d-cell_comm_3-transduction.djot](lect15d-cell_comm_3-transduction.djot)

Section 9.2, "Propagation of the Signal," supports relay, phosphorylation, amplification, and
second messengers. "Sort the Signal Pathway" takes one minute for an individual four-role record
and one minute for pair comparison and revision. Feedback distinguishes epinephrine as first
messenger from cAMP as second messenger.

The matched BPQ item "Which one of the following is an example of a second messenger?" comes from
`problems/multiple_choice_statements/cell_biology/secondary_messenger.yml`. The cAMP/epinephrine distinction is adapted and visibly credited. It does not supply other pathway examples.

Slide 18 replaces the crowded legacy cAMP table with a native comparison of epinephrine,
glucagon, and the typical olfactory cAMP route. It makes the cAMP rise explicit and notes that
downstream targets vary with receptor and cell context. Speaker notes preserve the wider legacy ligand catalogue as historical
context, retaining its caveat that receptor subtypes may use different transduction mechanisms;
it is not presented as a universal ligand classification. The olfaction example is qualified to
the typical olfactory route and cites https://www.ncbi.nlm.nih.gov/books/NBK11039/.

Slide 25 replaces a confusing raster pathway diagram with a native retrieval comparison: light
lowers cGMP in rods, typical olfactory signaling raises cAMP, canonical mammalian sweet signaling
uses PLC/IP~3~/Ca^2+, and vasopressin receptor subtype distinguishes V2/cAMP from V1a/PLC/IP~3~/Ca^2+.
Speaker notes qualify the examples and cite the receptor, taste, and olfaction sources:
https://www.ncbi.nlm.nih.gov/sites/books/NBK279157/,
https://pmc.ncbi.nlm.nih.gov/articles/PMC11105013/, and
https://www.ncbi.nlm.nih.gov/books/NBK11039/. Slide 20 now uses a new calcium-reset drawing to distinguish ATP-powered calcium export and ER
uptake from mitochondrial uptake driven by inner membrane potential. The linked concept reference is the 2021 Physiological Reviews article, https://journals.physiology.org/doi/10.1152/physrev.00041.2020.
The earlier source used slides 22-24 for the staged IP~3~/ER sequence. In the live sequence,
the ER channel remains closed after IP~3~ forms and opens when IP~3~ binds. The subsequent
channel-block prediction tests which downstream effects depend on calcium release. The preceding
cleavage slide uses the exact OpenStax *Biology 2e* Figure 9.13 image from the section 9.2 source
DOCX (`word/media/rId56.so`; SHA-256
`028778fb1a549260cc3449408508eb508ab40ace86c62bcd8c220cd9405b06ab`); the slide displays the
OpenStax attribution and license.

## Figure provenance before the course pass

- 15B: Slides 10 and 18 use OpenStax *Biology 2e* Figures 9.2 and 9.4, respectively, as exact source images; no image changes. Source: [section 9.1](https://openstax.org/books/biology-2e/pages/9-1-signaling-molecules-and-cellular-receptors). License: [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), including NonCommercial and ShareAlike. Slides 21 and 25 use external art: Murtey and Ramasamy's budding yeast SEM ([Wikimedia file](https://commons.wikimedia.org/wiki/File:Saccharomyces_cerevisiae_SEM.jpg), CC BY 3.0, unchanged) and Michiel Vos's *Myxococcus xanthus* fruiting-body image ([paper](https://doi.org/10.1371/journal.pbio.0030398), [file](https://commons.wikimedia.org/wiki/File:Myxococcus_xanthus.png), CC BY 2.5, unchanged). Other refreshed slides 11-14 and 19, 22-24 use original BIOL 301 diagrams based on OpenStax concepts; no OpenStax figure pixels are incorporated. The OpenStax license applies to source text and concepts, not the course artwork.
- 15C: The refreshed vector diagrams on slides 5-6, 13, 15, 18-22, 24-40, 43-51, 58-62, and 65-67 are original BIOL 301 artwork; no external figure art is copied. The chemical structures are local RDKit renderings of PubChem records (data source, not image source). The two odor clue plates on slides 45 and 47 were generated with OpenAI image generation; source terms are [OpenAI Terms of Use](https://openai.com/policies/terms-of-use/), with no CC or NC license. Slide 37 uses a course rendering of RCSB PDB 3SN6 with Goodsell Oxillustrate. The [PDB data](https://www.wwpdb.org/about/usage-policies) are CC0 1.0; the renderer is credited as a tool. The assembly is shown without chain-coordinate edits or cropping. OpenStax section 9.1 and other cited chapters are concept references, not sources of copied artwork.
- 15D: Slides 5-10, 14-17, and 22-24 use new original BIOL 301 diagrams; slide 14's cAMP structure is an RDKit rendering from [PubChem CID 6076](https://pubchem.ncbi.nlm.nih.gov/compound/6076), not copied art. Slide 20 retains the original course calcium-reset drawing; its [Physiological Reviews source](https://doi.org/10.1152/physrev.00041.2020) supports the scientific concept. Slide 21 retains the exact OpenStax Figure 9.13 image, unchanged, from [section 9.2](https://openstax.org/books/biology-2e/pages/9-2-propagation-of-the-signal), under CC BY-NC-SA 4.0 including NonCommercial and ShareAlike. OpenStax is the image source for slide 21; elsewhere it is a concept reference.

## Spring 2027 course pass

The deck-by-deck notes and earlier provenance use the previous source order. Find those topics by
the headings below. Recordings pause before the feedback slides. Students can write, type, work with a
partner, or check their own written evidence. The question sequence follows Barkley and Major,
*Interactive Lecturing: A Handbook for College Faculty* (2018), section "Asking Students Questions."

- **15B, A Yeast Cell Changes Shape through Feedback: Reach Is Not Reception.** The opening SEM
  is the unchanged Murtey and Ramasamy budding-yeast image. The three original Codex course
  illustrations have unique `*-2027.drawn.svg` names in
  `assets/lect15b-cell_comm_1-intro/refresh/`. Production records are
  `_temp/recording/yeast/{report.md,recipe.py}` for factor exchange and diploid, and
  `_temp/recording/plantyeast_fix/{report.md,recipe.py}` for contact. Factor names identify the
  producing cell. The factor arrows go to matching receptors on the other mating type. The
  contact plate omits receptor glyphs and retains two cell boundaries and nuclei. The diploid
  plate has one continuous outline and one nucleus. The timing and morphology are schematic.
  Original active files were preserved. For biology evidence see Michaelis and Herskowitz,
  Jenness et al., and Hagen et al. [a-factor production](https://pubmed.ncbi.nlm.nih.gov/6353246/),
  [&alpha;-factor binding](https://pubmed.ncbi.nlm.nih.gov/6360378/),
  [a-factor reception](https://pubmed.ncbi.nlm.nih.gov/6436496/).
- **15C, Eicosanoid Structures, Steroid Structures, Routes From Cholesterol, Trenbolone.**
  The [lipid recipe](../../LECT04/chemistry/lipids.py) draws all five eicosanoids in Ferrum from
  the [molecule catalog](../../LECT04/chemistry/lipids.yaml). Green marks bonds in rings. Compare
  the three ring structures with the two open-chain leukotrienes. The original RDKit
  drawings and viewport repairs below describe the earlier course pass.
  The progesterone pathway uses the distinct `structures` repair with a
  normalized viewport and visible junction and arrowheads. It shows selected multistep routes.
  Original Codex course layouts and RDKit draws from PubChem isomeric SMILES are documented in
  `_temp/biol301_refresh/public/full/15Csteroids/notes.md`. The eicosanoid CIDs are 5280723,
  5280497, 5280492, 5282411 and 5280879. Steroid example CIDs are 5997, 5754, 5839, 6013
  and 5757. The pathway's drawn compounds are 5997, 8955 and 5994. Trenbolone acetate is
  CID 66359. Earlier review files were in `_temp/recording/chemistry/` and
  `_temp/recording/structures/`. [KEGG pathway reference](https://www.kegg.jp/pathway/map00140).
- **15C, Predict the Receptor's First Move through What Changed First?** Preserve the 90-second
  individual response and 60-second check. Use these for three receptor matches and an early
  readout prediction for each so every student checks all three mechanisms from OpenStax section
  9.1. Take the Thursday break between the two slides. At 11:00, use slide 24 to check GTP-bound
  G protein, RTK tyrosine phosphorylation and ion flux through the ligand-gated pore. In the
  typical mammalian smell example, a second messenger gates an ion channel after the first GPCR
  event.
- **15C, Does the Receptor Matter? and Cells with 1A1 Respond.**
  The Thursday graph exercise follows the olfactory cascade and precedes *Order These GPCR Steps*.
  Students trace the 1A1 and mock lines in the top-middle plot and write one clue to the receptor's
  role in 90 seconds. They compare or recheck for 60 seconds and revise. Both slides outline the
  1A1 label with an editable shape to locate the correct panel. The printed mock label is in the
  top-left plot. In the top-middle plot, the mock line runs close to the horizontal axis. Feedback
  and transfer take 60 seconds. The reporter's rising light output supports a receptor-dependent
  response in cultured cells. Perceived odor strength and neuronal ion flow would need separate
  measurements.
  Naoko Saito, Emi Yamano, Akira Ishii, Masaaki Tanaka, Junji Nakamura, and Yasuyoshi Watanabe
  (2018), "Involvement of the olfactory system in the induction of anti-fatigue effects by
  odorants," *PLOS ONE* 13(3), e0195263. The complete 1,951 x 1,387 PNG is unchanged in
  `assets/lect15c-cell_comm_2-reception/saito-2018-odor-receptor-response-fig3.png`.
  Figure 3 reports the authors' measurements and carries the article's CC BY 4.0 terms. The figure
  and legend have no separate credit or restriction.
  [Article DOI 10.1371/journal.pone.0195263 and copyright statement](https://doi.org/10.1371/journal.pone.0195263),
  [Figure 3 legend](https://doi.org/10.1371/journal.pone.0195263.g003),
  [publisher PNG](https://journals.plos.org/plosone/article/figure/image?download=&id=10.1371%2Fjournal.pone.0195263.g003&size=large),
  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **15D, Where Does the Calcium Signal Stop?** The hypothetical state of the ER channel tests
  which effects can disappear after PLC has already made IP3 and DAG. The earlier exact
  textbook Figure 9.13 stays in the live sequence, credited with its NonCommercial and
  ShareAlike terms. The course drawings retain course credits. The build owner should inspect
  the chemistry figures, the thin junction and annotations in the normalized steroid pathway,
  the yeast labels and notes, and the revised question and answer placements in ODP and PDF.

## Objective check 15B

On physical slide 9, students classify four unfamiliar paths and mark a clue in each. Give
30 seconds alone, 10 to compare or recheck A and B, and 10 to reveal the key and revise. Use the
existing route comparison time. A crosses a channel between two cells (direct). B diffuses locally
through tissue fluid (paracrine). C travels through blood to distant cells (endocrine). D loops
back to the sender (autocrine). The path supplies the classification. Receptor matching determines
which exposed cells can receive a signal. Slide 10 offers immediate transfer to a chemical synapse.

Harvey Lodish et al., *Molecular Cell Biology*, 9th ed. (2021), section 15.1, "Signaling Molecules
Can Act Locally or at a Distance," Figure 15-2, supports distinguishing routes by path and
destination. The gap-junction case follows the unchanged credited OpenStax *Biology 2e* Figure 9.2
already on this slide. The four cases are new course prompts.

On physical slide 5, replace the contact-picture narration with a receptor-loss prediction.
Give 35 seconds to draw and label both factor routes, 15 to compare, and 20 to key and revise.
The a cell still produces a-factor, which the &alpha; cell receives. The &alpha; cell grows toward the
a cell. The &alpha; cell still sends &alpha;-factor, and the a cell lacks the receptor it needs to bind it
and grow a projection. Slide 4 supplies the usual reciprocal exchange. The contact drawing shows
the usual pair with two boundaries before fusion. The secretion and receptor assignments follow
the local slide 4 annotation and the production, binding and reception studies cited in the
[spring course notes](#spring-2027-course-pass).

## Objective check 15D

On physical slide 7, students sketch the complete route introduced on slides 5 and 6. Give 35
seconds alone, 15 to compare or recheck an arrow, and 10 to reveal the key and revise. Use the
existing kinase relay sketch time. The bound receptor activates the relay, which activates
kinase 1. Kinase 1 phosphorylates kinase 2, kinase 2 phosphorylates kinase 3, and kinase 3
phosphorylates the target that drives the response. If a phosphatase keeps the final target
dephosphorylated, its activity falls and the response weakens. Revisit slide 3 to contrast the
removal of an inhibitory phosphate. Students trace another relay on slides 9 and 10 and locate a
blocked step on slides 17 and 18.

Bruce Alberts et al., *Molecular Biology of the Cell*, 5th ed. (2008), chapter 3, Figure 3-64,
explains phosphate transfer and removal and shows that the effect on activity depends on the
protein and modified site. Slide 7 reuses the original BIOL 301 `kinase-response.drawn.svg`.

On physical slide 19, use the response-figure narration time to compare two cells with the same
cAMP and DAG and different calcium pulses. Give 25 seconds to trace both branches, 15 to compare,
and 20 for the oral key and revision. cAMP activates PKA in both cells. DAG stays in the membrane.
The cell missing the calcium pulse has lower phosphorylation by the conventional PKC in this
model. Have students add the calcium input to the PKC they traced from DAG. The drawing's
calmodulin route gives a second example of what raised cytosolic calcium can do. Slides 10-12
establish cAMP production and action. Slides 14-18 and the local OpenStax Figure 9.13 supply the
PLC, IP&#x2083;, DAG and ER channel sequence. The slide 18 speaker key specifies the dual dependence
for conventional PKC. The new cases use that dependence as a given.

