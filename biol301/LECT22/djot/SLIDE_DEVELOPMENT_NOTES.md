# Lecture 22 development notes

## Protein structure studies

**22C:7.2.** The right-hand BIOL 301
[`ribosome-trna-sites.drawn.svg`](assets/lect22c-translation_4-stages/ribosome-trna-sites.drawn.svg)
uses CC0 1.0 coordinates for a *Thermus thermophilus* 70S ribosome with synthetic mRNA
and three *E. coli* phenylalanine tRNAs. The A76 O3&prime; atoms in P and A are about 8.8 &Aring;
apart. The cutaway and dashed mRNA ends guide reading of the model. The tRNA tips are
unoccupied. The retained left schematic
`tr22_anatomy.drawn.svg` supplies the growing chain and its path through the exit tunnel.
Students name the donor and recipient, then use the close P and A tips and the schematic's
chain on P to compare and revise. Give 15 seconds each for the first response and comparison.
[PDB 6QNR](https://www.rcsb.org/structure/6QNR),
[Rozov et al. (2019)](https://doi.org/10.1038/s41467-019-10409-4),
[Jenner et al. (2010)](https://doi.org/10.1038/nsmb.1790).

**22D:10.2.** The shared 04E and 22D BIOL 301
[`sickle-hemoglobin-contact.drawn.svg`](../../LECT04/djot/assets/lect04e-protein/sickle-hemoglobin-contact.drawn.svg)
replaces the right-hand single-tetramer render from [PDB 2HHB](https://www.rcsb.org/structure/2HHB).
The new drawing projects two intact deoxygenated HbS tetramers. In the enlarged contact, beta
Val6 on one tetramer lies beside beta Phe85 and Leu88 on the other. All three residue outlines
come from the HbS coordinates. Use the sequence change from slide 9 and allow 15 seconds each
to predict and compare how the substitution affects the contact. Oral feedback explains why
nonpolar Val fits the hydrophobic pocket and charged Glu would be less compatible. The retained
OpenStax schematic on the left shows the larger-scale consequence of fiber formation.
[PDB 2HBS](https://www.rcsb.org/structure/2HBS) (CC0 1.0 coordinate data),
[Harrington, Adachi, and Royer (1997)](https://doi.org/10.1006/jmbi.1997.1253),
[OpenStax Biology 2e, Fig. 3.26](https://openstax.org/books/biology-2e/pages/3-4-proteins).

Both activities adapt the individual response, comparison, and revision sequence in Barkley
and Major, *Interactive Lecturing* (2018), "Asking Students Questions."

## December 24, 2026 course artwork

The BIOL 301 course team authored these vector figures. Placement numbers follow the current
Djot decks.

### Ribosome structure and resolution

- **22B:55.1.** `rna-density-cutoffs.drawn.svg` shows equal-scale sections through stacked
  adenines A766 and A767 of 23S rRNA (chain 0 in the _Haloarcula marismortui_ 50S subunit).
  The CC0 coordinates deposited by Ban et al. (2000) for PDB 1FFK orient the shared section.
  The maps use model-weighted 2Fo-Fc coefficients from the wwPDB validation archive for 1FFK.
  Reflections finer than 5.0 or 2.5 Å are excluded before Fourier transformation, and both
  sections contour at 1.5 times their own full-cell RMS variation. Each view covers 10 x 8 Å
  with a 2 Å scale bar.
  [PDB 1FFK](https://www.rcsb.org/structure/1FFK),
  [coordinate file](https://files.rcsb.org/download/1FFK.cif.gz),
  [validation coefficients](https://files.rcsb.org/pub/pdb/validation_reports/ff/1ffk/1ffk_validation_2fo-fc_map_coef.cif.gz).
- Ask which section supports placing two bases. At 2.5 Å, a lower-density gap separates the
  bands that merge at 5.0 Å. The earlier course `diff22-resolution.svg` modeled four nominal
  resolutions and is retired. The 9 and 5 Å whole-subunit views in the history sequence use the
  same PDB entry. Del45's [public-domain lysozyme diffraction image](https://commons.wikimedia.org/wiki/File:Lysozym_diffraction.png)
  appears on 22B:52.1 and 93.1 and as an inset in the 04E beamline diagram.

### Polysomes and translation termination

The polysome model uses new geometry. The termination series extends the course diagram
`tr22_next_ready.drawn.svg` (22C:34.1), which frames continued elongation when a charged tRNA
pairs with a sense codon at A. In the termination frames the register remains GCU upstream,
AUG at empty E, UUC at P with Met-Phe attached to its tRNA, and UAA in A. The Spring 2024
22C lecture (pp. 34, 42-43 and 45) supplied teaching context.
[OpenStax _Biology 2e_, section 15.5](https://openstax.org/books/biology-2e/pages/15-5-ribosomes-and-protein-synthesis).

| Placement | Course artwork and teaching use |
| --- | --- |
| 22C:37.1 | `tr22-polysome-inference.drawn.svg`. The model's ribosomes share a starting position. Longer nascent chains near A indicate movement toward A, which is the 3&prime; end. |
| 22C:45.1, 46.1 | `tr22-stop-in-a.drawn.svg` shows UAA at empty A. On 46, collect predictions before showing why failed cleavage leaves the peptide linked to P-site tRNA. |
| 22C:49.1 | `tr22-hydrolysis-at-p.drawn.svg` locates the hydrolyzed ester bond and shows the linked Met-Phe product after cleavage. |
| 22C:50.1 | `tr22-factor-recognizes-stop.drawn.svg` returns to the moment when the factor recognizes UAA and the peptide remains attached. |
| 22C:51.1, 52.1 | `tr22-products-after-recycling.drawn.svg` inventories six separate components. On 52, ask what can be reused. The tRNA can be recharged with phenylalanine. |

The 22C:38.1 micrograph shows clusters. The RNA paths and growing chains are features of the
model on 37. The Fig. 3A crop keeps the 200 nm scale bar and is also used at 20C:9.1.
[Yi et al. (2019), Fig. 3A](https://doi.org/10.1074/jbc.RA118.006686), CC BY 4.0.

Retired course placements are `tr22-polysome-schematic.svg`, `tr22-stop-codon-arrival.svg`,
`tr22-release-factor-hydrolysis.svg`, `tr22-release-factor-bound.svg`, and
`tr22-termination-dissociation.svg`.

### Mutation outcomes and the Glowzyme assay

Glowzyme, its mRNA excerpts, and its assay results are fictional. The matched ribosome view
isolates the change from UGG to UAG in A. The assay uses equal molar quantities, a no-enzyme
blank, and a reference. At one minute, the blank and reference give 0 and 8 nmol of dye.
Case A and the missense case B both give 8 nmol, early-stop case C gives 0, and frameshift
case D gives 4. The prediction pages show the controls before the variant results. Connect
C's blank-level result to its early stop and limit the activity claim to the assay conditions.
The final cell-count prompt asks students to identify two cellular observations they could measure.

| Placement | Course artwork and teaching use |
| --- | --- |
| 22D:3.1 | `glowzyme-a-site.drawn.svg` pairs the reference UGG with variant C's UAG at A. The shared P-site chain ends in Ser. Students predict the next occupant of A and the fate of the chain before the key on 4. |
| 22D:4.1 | `glowzyme-chain-fates.drawn.svg` keeps the same ribosomes and codon register. Trp is attached to the A-site tRNA at UGG. At UAG, a release factor occupies A and the intact chain ends in free Ser. |
| 22D:14.1 | `mut22-glowzyme-setup.drawn.svg` introduces the assay and its controls with the reference tail from 7-8. |
| 22D:15.1, 16.1 | `mut22-glowzyme-ab-predict.drawn.svg` and `mut22-glowzyme-ab-results.drawn.svg` compare A and B with the reference. |
| 22D:17.1, 18.1 | `mut22-glowzyme-cd-predict.drawn.svg` and `mut22-glowzyme-cd-results.drawn.svg` compare C and D with the reference and blank. |
| 22D:23.1 | `mut22-codon-choices.drawn.svg` asks students to predict three independent one-base changes to CGA. |
| 22D:24.1 | `mut22-codon-outcomes.drawn.svg` checks CGG (silent), CAA (missense), and UGA (nonsense). Slide text connects UGA to coding DNA, and speaker notes check the template. |
| 22D:25.1 | `mut22-peptide-runs.drawn.svg` follows the affected codon into each peptide and locates the first stop. |
| 22D:28.1 | `mut22-triplet-insert.drawn.svg` traces surviving bases across the insertion and reads the new triplets. |
| 22D:29.1 | `mut22-triplet-delete-predict.drawn.svg` leaves the two edited strings ungrouped for students to mark. |
| 22D:30.1 | `mut22-triplet-delete-compare.drawn.svg` checks the first stop and shows that deleting the whole ACC triplet preserves the downstream grouping. |

## December 2026 teaching redesign: 22B-D

22B returns to 06D secretory cargo. Walter and Blobel (1981), [Translocation of proteins across the endoplasmic reticulum II](https://pmc.ncbi.nlm.nih.gov/articles/PMC2111991/), reports selective membrane binding of nascent prolactin versus globin and SRP dependence in a cell-free comparison. This observation does not track the history of an individual ribosome; the signal-targeting model provides the route. The early Haga micrograph, Lake model, and neutron-distance evidence now follow the crystallographic model-building example, preceding the later ribosome history. Their credits and assets are unchanged; the slide numbers below identify the integration snapshot, not the reordered deck.

1FFK and other local Oxillustrate products are course renderings; deposited coordinates are separately CC0. Ban et al. and wwPDB are credited for 1FFK data, and the software license does not transfer to the output. The full render/edit history remains incomplete. 22C uses the translation-stage sequence and release and energy models. 22D opens with the A-site choice between elongation and release. Students then classify DNA and peptide changes, see how the HbS substitution affects tetramer contacts, and use Glowzyme assay results to check activity. They carry separate division and death counts into the independent 22E cell case.

## December 2026 ribosome artwork integration

22B 6 uses Haga, Hamilton and Petermann (1970), Fig. 3, extracted unchanged from the article PDF: © 1970 The Rockefeller University Press, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), [article](https://doi.org/10.1083/jcb.47.1.211), [license record](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2108390/fullTextXML). It shows rat liver ribosomes, not Huxley and Zubay's earlier bacteria. 22B 62 uses Tait and Knowles (1977), Fig. 2, pp. 139-148, extracted unchanged: [article](https://doi.org/10.1083/jcb.73.1.139), [CC BY-NC-SA 4.0 record](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC2109905/fullTextXML). It shows *Paramecium* 80S, separate from Lake's bacterial study.

22B 7 and 61 are original BIOL 301 smoothed modern models generated from [PDB 7K00](https://www.rcsb.org/structure/7K00) coordinate data (CC0); subunits were translated apart, not rotated. They illustrate, but do not reproduce, Lake's plaster models. 22B 63 combines an original course schematic crystal and an original plot based on [PDB 1FFK](https://www.rcsb.org/structure/1FFK) observed amplitudes (CC0); the cropped hk0 plane duplicates symmetry-related positions and brightness and size encode amplitude. It is neither a historical photo nor a detector image. Yonath et al. (1980) describe bacterial 50S crystallization; see [Ramakrishnan's Nobel lecture](https://www.nobelprize.org/uploads/2018/06/ramakrishnan_lecture.pdf). No DOI is asserted. 22B 64-65 use later 1FFK model-weighted 2Fo-Fc validation coefficients filtered to 9 and 5 angstroms, not the historical maps. Original render, map, plot and composition recipes and input checksums are retained in `artwork_recipes/ribosome_history/`; generation details are in `_temp/recording/ribohistory/` and the corrected composition record is in `_temp/recording/history_fix/`. Course-generated renderings are course art; deposited data are separately CC0. The 9/5 comparison changes only the cutoff, not the historical experimental conditions.

The schematics at 22C:7.1 and slides 8-9, 20-21, 24, 26, 28, 30, 32, and 34-35 use original BIOL 301 artwork authored for this lecture with `svg-creative-tools/illustrations/biol301/translation.py` and `svg-creative-tools/svg_tools/ribosome.py`. No publisher artwork or coordinate data are embedded in those schematics. Production and stage verification are recorded in `_temp/recording/ribosome/report.md` and `_temp/recording/translation_fix/report.md`; the latter supersedes the former for slide 20. The schematic eukaryotic initiation sequence places the initiator tRNA on the small subunit before scanning; factors and cap are omitted. The retrieval image gives letters only; the subsequent first cycle retains AUG/Met and UUC/Phe and moves mRNA and tRNAs together. Mechanism: [Hinnebusch and Lorsch 2012](https://cshperspectives.cshlp.org/content/4/10/a011544.full), [eukaryotic initiation review](https://pmc.ncbi.nlm.nih.gov/articles/PMC4461372/), and [OpenStax Biology 2e section 15.5](https://openstax.org/books/biology-2e/pages/15-5-ribosomes-and-protein-synthesis). The shapes and bead counts are schematic.

The codon-reading prompt names mRNA as the strand read 5' to 3' and asks learners to identify the A-site codon and the amino acid its matching tRNA carries. Feedback identifies UUC/Phe, retains AUG with initiator tRNA carrying Met in P, places GCU before the start, and notes that peptide-bond formation has not yet occurred.

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

OpenStax readings are from *Biology 2e* by Mary Ann Clark, Jung Choi, and Matthew Douglas
(2018), CC BY-NC-SA 4.0. OpenStax supports the concepts named below; its license does not extend to other artwork.

## Artwork credits by source slide

The 22B numbers record the earlier integration snapshot. The 22C and 22D numbers and the 22E
headings identify placements in the current Djot. Original course diagrams are credited as
course artwork, with named creators where documented. OpenStax readings supply concepts unless
a figure is identified below. OpenStax CC BY-NC-SA 4.0 includes the NonCommercial term.

| Deck / source slide | Active artwork, source, and license | Changes and shared use |
| --- | --- | --- |
| 22B 4, 9 | PDB 1FKA, Schluenzen et al. (2000), and PDB 1FFK, Ban et al. (2000); [RCSB 1FKA](https://www.rcsb.org/structure/1FKA), [RCSB 1FFK](https://www.rcsb.org/structure/1FFK). Deposited coordinate data are CC0 1.0. | Local course renders use Goodsell Oxillustrate. The individual operator and full edit history are unknown; the software license does not establish figure terms. |
| 22B 6 | Original BIOL 301 coordinate projections of the 70S structure PDB 4V42, Yusupov et al. (2001), [RCSB](https://www.rcsb.org/structure/4V42); coordinates CC0 1.0. | Simulated X-ray-coordinate views are labeled as such, not electron micrographs. The 1960 historical claim is cited to Huxley and Zubay; Moore (2007) provides historical context. |
| 22B 7 | Existing BIOL 301 schematic of approximate 50S and 30S plaster-model shapes; historical context: Moore (2007), [review](https://doi.org/10.1128/ecosalplus.2.5.1). | The mid-1970s date replaces the unsupported 1972 date. The schematic is not a photograph or a measured atomic structure. |
| 22B 8 | Original BIOL 301 conceptual 30S outline; published pair-distance values from Engelman, Moore, and Schoenborn (1975), with later location-mapping context from Langer, Engelman, and Moore (1978). | Generic diagram markers do not identify the proteins in the cited measurements. Published center-to-center values are kept separate from the not-to-scale schematic. |
| 22B 11 | Original BIOL 301 crystal-lattice schematic. | Unit-cell perspective and spacing are illustrative, not measured. |
| 22B 12-13 | Salt photo: Stanislav.nevyhosteny, [Commons record](https://commons.wikimedia.org/wiki/File:Sodium_chloride_crystals.jpg), CC BY-SA 4.0. Sugar-cube photo: Dietmar Rabich, [Commons record](https://commons.wikimedia.org/wiki/File:W%C3%BCrfelzucker_--_2018_--_3586.jpg), CC BY-SA 4.0. Rock-sugar photo: Fran&#231;ois Nguyen, [Commons record](https://commons.wikimedia.org/wiki/File:Single_crystal_rock_sugar.jpg), CC BY 2.0. | The salt lattice and sucrose structure are course diagrams. The sucrose drawing is the maintained Ferrum-rendered BIOL 301 asset; no external artwork creator or license is recorded. |
| 22B 14-18 | Original BIOL 301 schematic progression from a molecular unit to oligomer-like assemblies and crystal repeats. | Generic protein-shaped units are conceptual, not a named protein or measured structural data. Internal interfaces and crystal contacts are distinct; crystal packing alone does not establish biological oligomerization. |
| 22B 19 | Protein crystals: CSIRO, 2003, [Commons record](https://commons.wikimedia.org/wiki/File:CSIRO_ScienceImage_1427_Protein_Crystals.jpg), CC BY 3.0. DNase I crystals: Alex McPherson, University of California, Irvine, [NIGMS image 2410](https://nigms.nih.gov/image-gallery/2410); [gallery license](https://www.nigms.nih.gov/image-gallery/list?page=17) CC BY-NC-SA 3.0. Commons tags the image as public domain, but federal authorship is not established. | Course slide use; crop or other image changes are not documented. |
| 22B 21-32 | Hanging-drop, PEG, and crystallization diagrams are original BIOL 301 art by Neil Voss. Evidence: McPherson and Gavira (2014), [IUCr article](https://journals.iucr.org/f/issues/2014/01/00/en5545/); Muschol and Rosenberger (1997), [Biophysical Journal](https://doi.org/10.1016/S0006-3495(97)78785-2). No third-party figure is copied. | Newly drawn course diagrams; no external image license applies. The MiraLAX bottle is unbranded illustrative course art, not a product image or endorsement. |
| 22B 34 | Original BIOL 301 conceptual illustration. | Replaces a portrait with unverified reuse terms; original creator is not recorded. |
| 22B 35-40 | Great Salt Lake: NASA ISS040-E-043230 (2014), via [USGS](https://www.usgs.gov/media/images/great-salt-lake-earths-orbit), public domain. Dead Sea four-image group: UN-derived map (public domain), Eric Gaba / NordNordWest relief map (CC BY-SA 3.0), Juandev shore image (CC BY-SA 3.0), Jan Helebrant shore-crystal image (CC0 1.0); [individual source records](https://commons.wikimedia.org/wiki/File:JordanRiver_en.svg), [relief](https://commons.wikimedia.org/wiki/File:Dead_Sea_terrain_location_map.jpg), [shore](https://commons.wikimedia.org/wiki/File:Dead_Sea,_stones_covered_by_salt.JPG), [crystals](https://commons.wikimedia.org/wiki/File:2010-06-17_14-44-28_Israel_Dead_Sea_JH_(52794304148).jpg). Yellowstone spring: Supercarwaar, [Commons](https://commons.wikimedia.org/wiki/File:Grand_Prismatic_Spring,_Yellowstone_NP.jpg), CC BY-SA 4.0. Yellowstone aerial: Jim Peaco / NPS, [Commons](https://commons.wikimedia.org/wiki/File:Grand_prismatic_spring.jpg), public domain. Vent: W. R. Normark and Dudley Foster / USGS, [Commons](https://commons.wikimedia.org/wiki/File:BlackSmoker.jpg), public domain. Chernobyl: Jesse Allen / NASA Earth Observatory, [Commons](https://commons.wikimedia.org/wiki/File:Chernobyl,_Ukraine.jpg), public domain. Micrograph: Floc'h et al., Figure 1a, CC BY 4.0; see replacement note below. | 22B 36-40 reuse documented 08B assets. Vent is habitat context, not a Thermus image; Chernobyl is satellite context, not the source of the micrograph. |
| 22B 42-52 | Original BIOL 301 diagrams on 42-45, 47, 50-52. Slide 46 diffraction photo: Del45, [Commons record](https://commons.wikimedia.org/wiki/File:Lysozym_diffraction.png), public-domain dedication. Slide 49 density image: Bassophile, [Commons record](https://commons.wikimedia.org/wiki/File:Example_of_electron_density_map.png), CC BY 2.5 (also offered under CC BY-SA 3.0 and GFDL 1.2+). | Original diagrams replace legacy course art. Slides 46 and 49 use their sourced images unchanged. Slide 49 retains its 1-sigma contour, 2.7 Å resolution, and residue context. Slides 50-51 are conceptual comparisons, not measured data. |
| 22B 53 | John Kendrew with myoglobin model: MRC Laboratory of Molecular Biology, photographer and capture date not stated; [Commons record](https://commons.wikimedia.org/wiki/File:KendrewMyoglobin.jpg), CC BY 2.5. | Used as the source photograph; no image edit recorded. Commons upload date is not the capture date. |
| 22B 54-55 | Goodsell / RCSB PDB 101, [myoglobin](https://pdb101.rcsb.org/motm/001), coordinates [PDB 1MBN](https://www.rcsb.org/structure/1MBN) and [PDB 1PMB](https://www.rcsb.org/structure/1PMB); [hemoglobin](https://pdb101.rcsb.org/motm/41), coordinates [PDB 2DHB](https://www.rcsb.org/structure/2DHB). Goodsell illustrations CC BY 4.0. | Myoglobin JPEG converted to WebP without crop. Hemoglobin GIF first frame converted to WebP; source GIF retained. The Goodsell artwork is CC BY 4.0; PDB coordinates are CC0 1.0. These are later coordinate-based models, not Kendrew's original physical model. |
| 22B 56-60 | Original course diagrams based on Kendrew et al. (1960), [DOI](https://doi.org/10.1038/185422a0); slide 56 also follows the [1968 Richards box public-domain photo record](https://commons.wikimedia.org/wiki/File:Original_Richards_box_photo.jpg). | Independently drawn diagrams, not reproductions of the historical data plates. The Richards box photo download returned HTTP 429; no photo is placed. |
| 22B 61-65 | Original BIOL 301 schematics based on Yonath and Wittmann (1980), [DOI](https://doi.org/10.1038/285344a0), and Ban et al. (1998), [DOI](https://doi.org/10.1016/S0092-8674(00)81455-5), and (1999), [DOI](https://doi.org/10.1038/23641). | Abstract course diagrams, not reproductions of published maps or photographs. No third-party figure license applies. |
| 22B 66-69, 76-77, 83-84 | Local Goodsell Oxillustrate renders from RCSB coordinate models: PDB 1FFK (Ban et al. 2000), 1FKA (Schluenzen et al. 2000), 1FJG (Carter et al. 2000), and 4V42 (Yusupov et al. 2001); [RCSB 1FFK](https://www.rcsb.org/structure/1FFK), [1FKA](https://www.rcsb.org/structure/1FKA), [1FJG](https://www.rcsb.org/structure/1FJG), [4V42](https://www.rcsb.org/structure/4V42). PDB coordinate data CC0 1.0. | Renders are locally generated, labels are not baked in, and paired 1FFK views rotate the same model. 1FJG omits mRNA chain X and ligands. 4V42 is the historical 5.5 Å model, with mRNA and three tRNAs but no nascent chain. Coordinates are not published figure artwork. |
| 22B 78-82, 86, 88, 91, 93 | Original BIOL 301 schematics; slides 78-82 preserve the five-part course learning sequence. Slide 90 is an editable table, not artwork. | Course diagrams are schematic and not-to-scale where the notes say so. No external figure is copied. |
| 22C image placements 5, 7.1, 8-9, 11, 14, 17-22, 24, 26, 28, 30, 32, 34-35, 37, 39, 43, 45-46, 49-53, 55, 59-60 | Original BIOL 301 course diagrams, with editable titles, labels, and captions in Djot. OpenStax section 15.5 is the concept source. | Course authorship. Repeated source art remains grouped by placement in the Djot map. |
| 22C:7.2 | Original BIOL 301 drawing after [PDB 6QNR](https://www.rcsb.org/structure/6QNR) coordinates, CC0 1.0. | The left exit-tunnel schematic and the right coordinate drawing support different parts of the chain-transfer comparison. |
| 22C 38; shared with 20C 9 | Xu Yi, Eric J. Vajaria, Yong Chen, Daniel J. Dickinson, and David W. Taylor (2019), Fig. 3A, [article](https://doi.org/10.1074/jbc.RA118.006686), CC BY 4.0. | Cropped panel A from the published composite to remove panel B and its plot; yellow cluster circles and 200 nm bar retained. Both course placements share the same crop. It is a micrograph; individual mRNA strands are not resolved. |
| 22D 3-4, 9, 11, 14-18, 23-25, 28-30, 34-36 | Original BIOL 301 ribosome, sequence, cell, Glowzyme assay, and gene-expression diagrams. | Course-authored artwork. The A-site prompt and key use the 22C palette and orientation. The fictional assay measures activity under the stated conditions. |
| 22D 10 (current) | Left panel by Rao, Tag, Ryan, and Fletcher, Texas A&M University, [OpenStax Biology 2e, Fig. 3.26](https://openstax.org/books/biology-2e/pages/3-4-proteins), CC BY-NC-SA 4.0. Right panel is original BIOL 301 artwork from [PDB 2HBS](https://www.rcsb.org/structure/2HBS) coordinates, CC0 1.0. | Left matches the local section 3.4 DOCX exactly. Right shows a contact between two HbS tetramers, using the shared 04E asset. The retired [PDB 2HHB](https://www.rcsb.org/structure/2HHB) Goodsell Oxillustrate render and `mut22-hemoglobin-2hhb.scene.json` remain in the deck asset directory. |
| 22D 12 (current) | Ed Uthman blood-smear photograph, original Flickr [record](https://www.flickr.com/photos/78147607@N00/5610746554), CC BY 2.0; reused inside OpenStax Biology 2e Fig. 3.27, [protein chapter](https://openstax.org/books/biology-2e/pages/3-4-proteins), CC BY-NC-SA 4.0 (NC applies); scale-bar data Matt Russell. Book contact index confirms Fig. 3.27 is in `3-4-proteins.docx` and records the Ed Uthman and scale-bar credits. | Reused OpenStax composite unchanged from its local source copy; actual blood-smear photo is evidence, not a schematic. |
| 22E, *Feedback: Count Up, Rate Down* | Original course chart `c22e-rate-vs-count.drawn.svg`, artist unrecorded. Rates from CDC NCHS Data Brief 427, Fig. 4, [source](https://www.cdc.gov/nchs/data/databriefs/db427-tables.pdf#page=4). Data are public domain. | Chart separates counts from age-adjusted rates. |
| 22E, *Six Capabilities in the 2000 Model* | Original BIOL 301 course diagram summarizing the six hallmarks described by Hanahan and Weinberg (2000), [article](https://pubmed.ncbi.nlm.nih.gov/10647931/). | Plain-language capability cards in `c22e-original-six.drawn.svg`. |
| 22E, *The Nine Capabilities* | Douglas Hanahan, Cell (2026), Fig. 1, [article](https://doi.org/10.1016/j.cell.2025.12.049), CC BY 4.0. | Source figure and labels retained unchanged. |
| 22E, epithelium, Ras, p53, and oncogene activation | Original BIOL 301 course diagrams `c22e-tissue-order-and-growth.drawn.svg`, `c22e-ras-signaling.drawn.svg`, `c22e-p53-checkpoint.drawn.svg`, and `c22e-oncogene-activation.drawn.svg`. | OpenStax Biology 2e sections 10.4 and 16.7 support the concepts. |
| 22E, *Telomeres* | Telomere FISH photo by Hesed Padilla-Nash and Thomas Ried, NCI, [NIGMS Image Gallery](https://www.nigms.nih.gov/image-gallery/2626), under the gallery-wide [CC BY-NC-SA 3.0 terms](https://creativecommons.org/licenses/by-nc-sa/3.0/). | Photo used unaltered for noncommercial teaching. Adjacent telomerase mechanism is original course art by Neil Voss, concept checked against OpenStax section 14.5 (CC BY-NC-SA 4.0, NC applies to source text). |

Unresolved credits in the 22B snapshot include the artist for slide 34, the photo edit history
for slides 12-13 and 19, and the full render history for slides 4 and 9. The replacements in
that snapshot on slides 6-8 and 11-18 identify historical evidence, PDB coordinates, and course
schematics. The current source record supplies no Pearson attribution for those assets.

## [lect22b-translation_3-ribosomes.djot](lect22b-translation_3-ribosomes.djot)

Slides 6-8 replace unattributed archival images. Slide 6 summarizes the 1960 negative-stain
observation from Huxley and Zubay; the new artwork is a separate computation from the later 5.5 Å
PDB 4V42 X-ray coordinates. Slide 7 follows Moore's history of James Lake's mid-1970s coarse
models; the course schematic represents approximate subunit shapes. Slide 8 cites the published
30S pairwise distance examples. Its generic diagram is conceptual and does not encode named
proteins or their measured positions.

Slides 11-13 use original course lattice diagrams alongside credited salt and sugar photographs.
The crystal unit-cell perspective is illustrative. The sucrose structure is a course drawing, not
a third-party figure; the Commons photos retain their named creators and license links on slide.

Slides 14-18 are original course schematics. They show countable generic units, then repeat those
units across crystal cells. Their geometry is conceptual, not protein structure data. The distinct
interface and crystal-contact marks do not establish natural oligomerization.

For slides 4 and 9, and later coordinate-based PDB placements, the RCSB deposited coordinates are
CC0 1.0. Cite the structure entry and identify Goodsell Oxillustrate as the rendering software. These are course renderings; software terms do not establish their license. Slides 66-69 and 77, 83-84 use the entries and render
details recorded in the artwork table; verify authorship and figure terms separately.

Section 15.5, "Ribosomes and Protein Synthesis," supports the small subunit's mRNA-binding role,
the large subunit's peptide-bond role, and the cited 30S/50S and 40S/60S examples. It supports
these structure-function claims, not every ribosome count or organism-specific detail in the
deck. On slide 28, the "Ribosome Snapshot" asks students to match labeled small and large
subunits to their roles. Give 2 minutes to write and 2 minutes to compare or check solo, then
advance to slide 29 for 1 minute of revision with the reasoning key in view. The former
`subunit22-landmarks.drawn.svg` placement is retired:
its fine labels were unreadable on the PDF. The replacement reuses course 1FJG and 1FFK molecular
views, with editable labels and concise functional clues, from a bacterium and an archaeon;
they are not a matched-scale pair. The clues summarize established functions, not observations
from these views. Adjacent feedback resolves the match and limits shape inference; it does not preview the stages taught in
22C. No BPQ material was used. The standalone transfer item is 22B, "Route a secreted protein," in
the linked Unit 3 practice.

The active five-scene small-subunit diagrams on 22B slides 78-82 are new course schematics.
Original Spring 2024 PDF pages 71-75 are source context, not reused figure artwork. Source credit
does not establish reuse rights for inherited images.

The active electromagnetic spectrum art on 22B slide 42 is a refreshed original course schematic;
it replaces the legacy figure. Slides 42-52 use the active sources and changes recorded in the
artwork table above. Slides 50-51 are conceptual, not measured data.

Slides 78-82 replace the five broken small-subunit assembly figures with a new five-scene
schematic progression. Scenes 1-5 use `fold-1.drawn.svg` through `fold-5.drawn.svg`, based on
original Spring 2024 PDF pages 71-75. The older recovered and archival assets remain available;
the new drawings are the in-deck replacements. The figures are conceptual comparisons, not a
claim about assembly timing, order, binding sites, or experimental procedure. Their dots are
representative proteins, not a protein count. The E. coli 30S teaching model uses one 16S rRNA
of 1542 nucleotides and 21 proteins, credited on slides 78 and 82 to
[BioNumbers BNID 101439](https://bionumbers.hms.harvard.edu/bionumber.aspx?id=101439) and
[Thomas Steitz's Nobel lecture, slide 4](https://www.nobelprize.org/uploads/2018/06/steitz-lecture-slides.pdf#page=4).
The adjacent archival comparison table lists 22 small-subunit proteins; its basis is unresolved
here and it is not the count used by this 21-protein core model. Section 15.5 supports the
small subunit's mRNA-binding role.

## Objective check 22B

On 9-11, teach the repeating crystal, measured diffraction pattern, and calculated density.
On 12, give students the fitted atom positions in B. They choose and justify one of two equally
good fits to the mesh, trace measurement to fitted positions, and name the extra input for the map.
Spend 40 seconds writing, 25 comparing or checking solo, and 25 on the oral key and revision.
The better-supported model respects known bond lengths as well as the density. Measured diffraction
intensities and phase estimates give the electron-density map that constrains the fitted positions.
The question replaces the spoken panel comparison within the six-minute structure block.
On 21, locate the subunits and bound RNAs in the 70S reconstruction. Weaver, *Molecular Biology*,
5th ed. (2012), Box 9.1 and
Figure B9.1, supports the measurement-to-map-to-model sequence. Stephen Neidle, *Principles of
Nucleic Acid Structure* (2008), section 1.2.1, explains the phase and resolution limits.

On slide 31, students match two cell descriptions to bacteria or eukaryotes and to 70S or
80S, then explain the difference in timing. Take 20 seconds to write, 15 to compare or trace
the RNA route independently, and 10 to check the reveals and revise. A bacterial 70S
ribosome can read the emerging transcript in the same compartment. A nuclear transcript in
a eukaryote must reach cytosolic 80S ribosomes after export. Slide 31 reuses the original
BIOL 301 bacterial coupling drawing as delayed feedback. The check uses 45 seconds of the
existing final two minutes. Protect the five-minute snapshot across slides 28-29 and the exam and quiz
exclusion on 23. Carry the eukaryotic mRNA route to the initiation model in 22C and to the
secreted-protein problem on Unit 3 practice p. 48.

Concept check: T. A. Brown, _Genomes_, 2nd ed. (2002), sections 10.1.1 (bacterial coupling),
10.5 (nuclear export), and 11.2.1 (70S and 80S). The same book's section 11.2.2, "Initiation of
translation," and chapter 11 heading "Peptidyl transferase is a ribozyme" support the snapshot's
mRNA-binding and peptide-bond assignments. The short response and immediate key follow
the guidance for practice and feedback in Marsha C. Lovett et al., _How Learning Works:
Eight Research-Based Principles for Smart Teaching_, 2nd ed. (2023), chapter 6.

## [lect22c-translation_4-stages.djot](lect22c-translation_4-stages.djot)

The earlier editable accuracy table reproduced rounded values from Table 39.4, *Biochemistry:
A Short Course*, second edition (W. H. Freeman, 2013). It is retired. The new native exercise
independently selects an illustrative per-residue error probability of 0.002 and lengths of 200
and 600, then calculates (1 - p)^n as approximately 0.670 and 0.301. The prompt precedes its
feedback and makes the constant-rate and independence assumptions explicit. These are model
inputs, not measured error rates; the result does not measure speed.

Section 15.5 supports initiation, A/P/E-site movement, peptide-bond formation, stop-codon
recognition, release-factor action, hydrolysis, and subunit dissociation. The reading does not
supply this deck's simplified total energy model. In "Predict: Failed Release," students write
for 1 minute, compare with a partner or check alone for 1 minute, and revise for 1 minute; the
next slide explains that failed cleavage leaves the polypeptide linked to the P-site tRNA.
The editable 100-residue accounting gives 400 ATP equivalents: ATP-to-AMP activation costs 2
equivalents per residue, and the table separately counts initiation, delivery, translocation,
and one modeled bacterial RF3 GTPase cycle. Peptide-release hydrolysis is not that GTP cost.
Other costs and organismal variation are excluded. The standalone 22C transfer task adapts
`PROBLEMS/biology-problems/problems/multiple_choice_statements/molecular_biology/translation_accuracy.yml`.
The practice task credits Neil R. Voss, *Biology Problems* (CC BY 4.0).

Slide 26 asks students to read the mRNA 5' to 3' from AUG, identify the mRNA codon at A, and
use a three-codon lookup to name the amino acid the incoming tRNA should carry. The original
figure and its text alternative present the same site and triplet order. Slide 27 is the step
divider. On slide 28, UUC specifies Phe, AUG pairs with the initiator tRNA carrying Met in P, and
GCU is upstream of the start codon. This is codon recognition before peptide-bond formation.
The question adapts
`PROBLEMS/biology-problems/problems/molecular_biology-problems/translate_genetic_code.py`.
The BPQ question-text license is CC BY 4.0, separate from the original BIOL 301 diagrams.

### Objective check 22C

Use physical slide 30's existing elongation walkthrough. Have students sketch or write where
both tRNAs move after translocation by one codon and identify which carries Met-Phe. Ask them
to trace each tRNA before advancing through the step divider on slide 31. On slide 32 the
empty tRNA paired with AUG is at E, the Met-Phe tRNA paired with UUC is at P, and the next
codon is at A. Students compare with the frame and revise. On slide 34 the empty tRNA has
left, and site A is ready to bind the next tRNA if it exposes a sense codon.

The frames use the original BIOL 301 drawings `tr22_peptide_bond.drawn.svg` and
`tr22_translocation.drawn.svg`. Weaver, *Molecular Biology*, 5th ed. (2012), section 18.3,
Figure 18.10, follows A-to-P and P-to-E motion after peptide-bond formation.

Physical slide 46 uses the original BIOL 301 drawing `tr22-stop-in-a.drawn.svg` for two linked
tasks. Students predict what stays attached if cleavage fails and explain how normal release
works. Give 1 minute solo and 1 minute to compare or recheck, then show slide 47 for the final
minute of revision. The factor recognizes UAA at A. Without cleavage, Met-Phe remains linked to
the P-site tRNA. In normal release, hydrolysis breaks that link and frees intact Met-Phe. Slide 49
then locates the hydrolyzed bond in the original course drawing `tr22-hydrolysis-at-p.drawn.svg`.
James D. Watson, Tania A. Baker, Stephen P. Bell, Alexander Gann, Michael Levine, and Richard
Losick, *Molecular Biology of the Gene*, 7th ed. (2013), chapter 15, "Termination of Translation,"
pp. 544-545, distinguishes A-site recognition from hydrolysis of the link to the P-site tRNA.

### Earlier artwork and accounting

The old Spring 2024 PDF pages 4-6, 18, 23, 25, 27, 29, 34, 36, 42-43, 45, 53, and 54 are
source context; the current 22C map uses original course diagrams. The failed-release prompt is
sequenced from the stop-state on page 42, followed by release/hydrolysis on page 43 and later
subunit disassembly on page 45. Those source images are not placed in the current map. Pages 42-43
do not state publisher or year, so no attribution or reuse license is assigned here. The energy
equation's linked sources support energy-equivalent accounting and the bacterial RF3 cycle, not a
universal cost for every organism.

## [lect22d-translation_5-mutations.djot](lect22d-translation_5-mutations.djot)

The title and objectives take 30 seconds. Give the matched A-site prompt and key on 3-4
90 seconds. Give 25 seconds to write, 15 seconds to compare or check solo, and 50 seconds
with the illustrated key to revise. Use 1 minute for the DNA edit check and peptide terminology
on 5-6. On 7-8, budget 2 minutes to translate, classify, and propose an assay comparison, 3 minutes to
compare with a partner or check independently, and 1 minute to revise with the key in view.
The matched comparison uses equal molar amounts of reference and B under the same conditions.
Page 50 uses the same reference and A-C sequences and the reference-versus-B activity test.
[Unit 3 student practice](../../practice/UNIT_3_STUDENT.md#22d---translate-a-toy-coding-sequence),
[Unit 3 key](../../practice/UNIT_3_KEY.md#22d---translate-a-toy-coding-sequence).

Allow 3 minutes for the HbS sequence, structure, and cell evidence on 9-13 and 4 minutes for
the Glowzyme assay on 14-18. Slide 19 gives students 30 seconds to name division and death
as separate counts over the same interval. Jump to 40 for a 30-second recap before opening
the independent 22E case. The live route skips 20-39. Slide 26 retains the translation-accuracy
BPQ and its visible credit, "Adapted from Neil R. Voss, Biology Problems (CC BY 4.0)." The source
question is `PROBLEMS/biology-problems/problems/multiple_choice_statements/molecular_biology/translation_accuracy.yml`.

Legacy sequence examples were checked against Spring 2024 PDF pages 5, 12-14, and 21-23.
The current sequence and mutation diagrams are original course art. See the artwork credits
above for the external HbS figures.

### Earlier codon and chair examples

Spring 2024 pages 12-14 and 21-23 used the example from Pearson Fig. 17-23. Later course redraws
retained its `AUG AAG UUU GGC UAA` sample and edit sites. Those redraws formerly occupied
17-19 and 27-29. The current codon and triplet examples are on 23-25 and 28-30. The native
summary table on 22 credits the standard genetic code.

Five earlier course drawings formerly occupied 22-26 and used the chair, damaged chair, stool,
and rubber duck analogy from Spring 2024 pp. 16-20. The provenance of the archived toy images
(`image_010` through `image_014`) remains unknown. Both generations of analogy figures are now
historical sources. The current Glowzyme activity comparison occupies 14-18.

## Objective check 22D

On 3, the original BIOL 301 [Glowzyme A-site figure](assets/lect22d-translation_5-mutations/glowzyme-a-site.drawn.svg)
uses the 22C ribosome palette and orientation. The shared register puts GGU in E, UCU in P, and
UGG or UAG in A. The P-site tRNA carries a chain ending in Ser. Give 25 seconds to write
what enters A and what happens to the chain, then 15 seconds to compare or check solo.

On 4, the original BIOL 301 [Glowzyme chain fates figure](assets/lect22d-translation_5-mutations/glowzyme-chain-fates.drawn.svg)
keeps the same image dimensions and codon positions. Use the remaining 50 seconds to point
to the Trp end attached to the A-site tRNA before translocation and to the free Ser end
after water cleaves the ester bond to the P-site tRNA. The release factor promotes that
cleavage. UAG adds zero amino acids. Ask students to revise one prediction. The sequence
shows which residue C lacks. The later assay measures how much activity C retains.

OpenStax sections 15.1 and 15.5 and Lodish et al., _Molecular Cell
Biology_, 7th ed. (2013), chapter 4, support the standard codon meanings and the mechanisms
of chain extension, release, and premature termination.
[OpenStax section 15.1](https://openstax.org/books/biology-2e/pages/15-1-the-genetic-code),
[section 15.5](https://openstax.org/books/biology-2e/pages/15-5-ribosomes-and-protein-synthesis).

On 5, align each sample to the Glowzyme coding DNA reference. Sample 1 loses C in TCT,
sample 2 replaces the middle G of TGG with A, and sample 3 gains A after GGT. Sample 2
accounts for variant C's UAG. Sample 3 accounts for D's shift after Gly on 7-8. Allow 15
seconds to classify, 10 to compare or align independently, and 5 to revise after the reveal.
Use 30 seconds for sequence-effect terminology on 6.
Study slides 29-30 extend the alignment to one-base and three-base deletions and check codon
grouping. The editable DNA examples use mutation terminology from T. A. Brown, _Genomes_,
2nd ed. (2002), chapter 14, and OpenStax section 14.6.
[OpenStax section 14.6](https://openstax.org/books/biology-2e/pages/14-6-dna-repair).

The response, comparison, and revision sequence adapts Barkley and Major, _Interactive
Lecturing_ (2018), "Asking Students Questions." The immediate key lets students revise
within the activity, following Lovett et al., _How Learning Works_, 2nd ed. (2023), chapter 6.

## [lect22e-cancer_1_defined.djot](lect22e-cancer_1_defined.djot)

OpenStax sections 10.4, "Cancer and the Cell Cycle," and 16.7, "Cancer and Gene Regulation," give
cell-cycle and gene-regulation context. *Cell-Division Control: Read the Evidence* and *Feedback:
Follow the Lost Signal* return to evidence: group B keeps dividing
after a stop signal, and later cells retain damage. Students identify the failed response and
cite both observations; the example names no mutation or individual outcome. The standalone transfer is
22E, "Track a checkpoint response," in the linked practice. No BPQ material was used.

The original BIOL 301 pictogram `assets/lect22e-cancer_1_defined/c22e-cell-gains-and-losses.drawn.svg`
appears on *The Difference Was Cell Loss*. Each icon counts one cell added or lost during the
fictional interval in *When Should a Cell Divide?*. The paired icons balance additions against
losses, leaving six unmatched additions in Dish B. Pairing represents arithmetic.

In the study section, *Six Capabilities in the 2000 Model* precedes *The Nine Capabilities* and
*How New Capabilities Arise*. *How an Oncogene Can Arise* and *Telomeres* connect the framework to
course mechanisms. *Historical Transfer: Death Counts and Rates* and *Feedback: Count Up, Rate
Down* compare CDC figures from Data Brief 427, Figure 4. U.S. cancer deaths rose from 599,601
in 2019 to 602,350 in 2020. The age-adjusted rate fell from 146.2 to 144.1 deaths per 100,000
standard population. Age adjustment applies a common age distribution, while the total count
can rise as a population grows or ages.

### Earlier 22E sequence and figure records

The numbers in this subsection describe the earlier cancer deck. Slides 8-10 compared leading
causes of death across 2019-2021. Neil Voss drew the slide 8 chart using public-domain values from
CDC NCHS NVSR 72(13), Table B, [source](https://www.cdc.gov/nchs/data/nvsr/nvsr72/nvsr72-13.pdf).
Slide 18 used Mikael Haggstrom's original 737 x 565 [histology image](https://commons.wikimedia.org/wiki/File:Histopathology_of_invasive_squamous_cell_carcinoma.jpg), unchanged, under CC0 1.0.
Slides 19, 21-22, 25-26, 33, 35, 39-40, and 45 used original course diagrams. OpenStax sections
10.4, 14.5, and 16.7 and Hanahan (2026) supplied concepts. Former slide 11 placed the historical
age-adjusted rate figure with a count-versus-rate challenge.

The earlier opening cancer slide distinguished SEER's 39.2% lifetime diagnosis estimate (2021-2023) from
annual mortality rank: cancer ranked second in 2024, with 619,876 deaths versus 683,491 from heart
disease. Sources: CDC NCHS FastStats, "Leading Causes of Death"; NCI SEER, "Cancer of Any Site."

Slides 12-15 retained the six concepts from the historical 2000 framework, then gave their
2026 terms: sustaining proliferative signaling, evading growth suppressors, resisting cell death,
enabling replicative immortality, inducing or accessing vasculature, and activating invasion and
metastasis. The three concept slides cited Hanahan and Weinberg (2000) and Hanahan (2026).
Slide 12 replaced the old JPEG with `c22e-original-six.drawn.svg`. The course refresh
recipe draws six labeled cards from primitives. Hanahan and Weinberg supply the framework.

Slides 16-17 bridged the original six to Hanahan's 2026 nine-capability framework. Slide 16
reproduced Hanahan, *Cell* (2026), Figure 1, under CC BY 4.0. Alt text named all nine
capabilities, and speaker notes pointed out metabolism, immune evasion, and phenotypic plasticity.
Slide 17 distinguished those three additions from enabling characteristics and described their
history. Metabolism and immune evasion were added in 2011, phenotypic plasticity
was proposed in 2022, and the 2026 framework consolidates nine. Speaker notes retained the five
enabling-characteristic names and both contexts (the tumor environment and systemic
interactions). Capabilities describe functions, not a universal diagnostic checklist or sequence.

Later slides connected the framework to course biology. Slide 18 distinguished less differentiated
appearance from evidence of an actual cell-state switch. The apoptosis discussion qualified
replicative immortality. Slides 43-44 asked
students to identify evading growth suppressors from functional evidence of continued division
after a stop signal and persistent damage, without guessing a mutation. The cancer-gene effects
and telomere material on slides 45-46 connected to one or more capabilities. The slide 49 takeaway
directed students to infer a capability from functional evidence about cell behavior.
Hanahan (2026) supports these framework connections.

Slides 29, 31-32, and 45 separated cancer-contributing gene classes from a complete cause,
distinguished protein amount from per-molecule activity, and preserved the different outcomes of
relocation, amplification, and control-region versus coding-region mutations. Slide 45 asked how
telomere maintenance can support replicative immortality. The diagrams were original course art.
Pearson figures belong to the Spring 2024 source. The OpenStax license applies to its source text.

### Cell growth graph exercise

"Which Cell Count Levels Off?" and its feedback follow "What Can Cancer Cells Do?" and
precede "The Cell Count Went Up. Show Me Why." Students sketch or describe two lines in panel C
after day 3 and focus on days 10 to 13. The open diamonds mark the control. The filled squares
mark one group with the added active H-Ras variant. Both groups come from Barrett's esophageal
lining cells with reduced p53. The control count changes little from day 10 to day 13 while the
filled squares keep rising. The x-axis places observation days at equal distances
despite unequal intervals, so the task uses direction and named days. A changing count shows
net growth. Independent observations of division and death would distinguish their effects.

Xi Zhang, Chunhua Yu, Kathleen Wilson, Hui Ying Zhang, Shelby D. Melton, Xiaofang Huo,
David H. Wang, Robert M. Genta, Stuart J. Spechler, and Rhonda F. Souza (2010).
*Malignant Transformation of Non-Neoplastic Barrett's Epithelial Cells through Well-Defined
Genetic Manipulations*. *PLOS ONE* 5(9), e13093.
[Article](https://doi.org/10.1371/journal.pone.0013093).
[Figure 3 and legend](https://doi.org/10.1371/journal.pone.0013093.g003).

PLOS describes the article as released under a Creative Commons public-domain declaration.
Crossref identifies the license as CC0 1.0. Figure 3 contains the authors' measurements and
carries no separate credit. Both slides use the complete 2872 by 2048 publisher PNG at
`assets/lect22e-cancer_1_defined/zhang-2010-cell-growth-fig3.png`. The feedback slide puts an
editable outline around the panel C label and credits that addition below the image.
[Crossref license record](https://api.crossref.org/works/10.1371/journal.pone.0013093).
[CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
[Complete source PNG](https://journals.plos.org/plosone/article/figure/image?download=&id=10.1371%2Fjournal.pone.0013093.g003&size=large).

The 3 min 25 s orientation, individual sketch, partner or solo check, revision, and transfer
adapt Barkley and Major, *Interactive Lecturing* (2018), "Asking Students Questions."
Marker shapes and a named panel keep attention on the relevant comparison within the full
figure, following Zeiger, *Essentials of Writing Biomedical Research Papers* (2000),
chapter 8, and Alley, *The Craft of Scientific Presentations* (2003), chapter 4.

## Objective check 22E

On slide 5, students write one definition that covers leukemia and a malignant solid tumor.
Give 20 seconds to write, 10 to compare or test the wording against both examples, and 5
to revise after feedback. Listen for a group of diseases and abnormal cell growth outside
normal controls. This takes the place of the oral definition and leads into the normal
growth controls on slide 6. The definition returns in the 23B opening case, where students
distinguish net growth from stronger evidence of malignancy.

Concept check: Raymond W. Ruddon, _Cancer Biology_, 4th ed. (2007), chapter 1, "What Is Cancer?"
The retained National Cancer Institute citation on the slide provides the leukemia and solid
tumor context.

Slides 8-9 replace the signal walkthrough and short guesses with 90 seconds of mechanism
checks. On 8, use 25 seconds to write, 15 to compare or check solo, and 15 to revise after the
oral key. X can still relay division signaling after the cue ends because its Ras remains
active at equal Ras amounts. On 9, use 15 seconds to write, 10 to compare or check solo, and
10 to revise after the oral key. A failed p53-dependent pause can let a damaged cell divide
before repair and pass damage or resulting changes to its descendants. These examples isolate
two ways cell-cycle control can weaken. The A and B dish observations that follow leave the
molecular cause open. Alberts et al., *Molecular Biology of the Cell*, 5th ed. (2008), chapter
17, "Abnormal Proliferation Signals Cause Cell-Cycle Arrest or Apoptosis, Except in Cancer
Cells" and Figure 17-63, supports persistent Ras signaling and damage-linked arrest. The oral
keys prompt targeted revision as described by Lovett et al., *How Learning Works*, 2nd ed.
(2023), chapter 6.

On slide 3, use the fictional Glowzyme assay as a handoff. Dye output measured enzyme activity.
The separate colon-lining case measures additions by division and losses by apoptosis.
On slides 10-11, students name the capability and predict B's net cell change relative to A
at equal losses during A's pause. Keep 2 minutes to write and 2 to compare before showing
slide 11. Give the final minute to check the two observations and revise the prediction.
B continues dividing and its descendants retain damage, which supports evasion of growth
suppression. With equal losses, B's continued division yields a higher net change during the
pause. These two records return in 23B. The cases and data are original teaching examples.

Concept source for slides 3 and 10-11: Stephen R. Bolsover et al., _Cell Biology: A Short
Course_, 2nd ed. (2004), chapter 19, "Cell Cycle and Control of Cell Number," including
the discussion of the G1/S control point and the "Apoptosis" heading.

## Practice and source notes

Standalone student prompts and worked feedback are in [UNIT_3_STUDENT.md](../../practice/UNIT_3_STUDENT.md)
and [UNIT_3_KEY.md](../../practice/UNIT_3_KEY.md). Use the student file for the prompt and the
key for the supported answer, likely error, and feedback; neither file replaces the in-class
slides or speaker notes.

### Reproduce the ribosome-history artwork

The recipes are optional, independent of the normal slide build. From the repository root, place
these source files in an input directory using the filenames below. The first four are PDB 1FFK
(coordinates, validation coefficients, and structure factors) and 7K00 (coordinates); the last two
are the source articles for the unchanged EM figure extractions. Compare downloaded files against
`artwork_recipes/ribosome_history/input-sha256.txt` from within that input directory. Archive files
can change; a mismatch requires review before claiming the recorded output was reproduced.

| Input filename | Stable source |
| --- | --- |
| `1ffk.cif.gz` | [PDB 1FFK coordinates](https://files.rcsb.org/download/1FFK.cif.gz) |
| `1ffk-2fofc.cif.gz` | [1FFK validation map coefficients](https://files.rcsb.org/pub/pdb/validation_reports/ff/1ffk/1ffk_validation_2fo-fc_map_coef.cif.gz) |
| `1ffk-sf.cif.gz` | [1FFK structure factors](https://files.rcsb.org/download/1FFK-sf.cif.gz) |
| `7k00.cif.gz` | [PDB 7K00 coordinates](https://files.rcsb.org/download/7K00.cif.gz) |
| `rat-s3.pdf` | [Haga et al., PMC2108390 article PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC2108390.1/PMC2108390.1.pdf) |
| `paramecium-s3.pdf` | [Tait and Knowles, PMC2109905 article PDF](https://pmc-oa-opendata.s3.amazonaws.com/PMC2109905.1/PMC2109905.1.pdf) |

Install Gemmi 0.7.5, NumPy, SciPy and Pillow in an optional environment. With files in
`_temp/ribosome-input` and a writable `_temp/ribosome-output`, run:

```bash
recipe=biol301/LECT22/djot/artwork_recipes/ribosome_history
source source_me.sh && python3 -B "$recipe/render_maps.py" _temp/ribosome-input _temp/ribosome-output
source source_me.sh && python3 -B "$recipe/render_model.py" _temp/ribosome-input _temp/ribosome-output
source source_me.sh && python3 -B "$recipe/render_diffraction.py" _temp/ribosome-input _temp/ribosome-output
source source_me.sh && python3 -B "$recipe/make_figure.py" _temp/ribosome-output
```

The diffraction recipe produces the standalone 1FFK reflection plot. The schematic recipe takes only an output directory and writes the separate crystal SVG. The
article images are extracted separately; the method and page numbers are recorded in the artwork
integration notes above and `_temp/recording/ribohistory/report.md`.

### Radiation-tolerance micrograph

22B's radiation slide and 08B slide 28 use `deinococcus-floch-fig1a.jpg`, the 638 x 637 px
image object extracted without resampling from page 3 of Floc'h, Lacroix, Servant, Wong, Kleman,
Bourgeois and Timmins, "Cell morphology and nucleoid dynamics in dividing *Deinococcus
radiodurans*," *Nature Communications* 10, 3815 (2019), [Figure 1a and article](https://doi.org/10.1038/s41467-019-11725-5). The paper's open-access statement grants
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and says third-party material has a
separate credit line. The December 23, 2026 review checked the Figure 1 caption on page 3 and the
license on the final page of the [published PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC6707255/pdf/)
and confirmed the caption has no separate credit. `pdfimages -f 3 -l 3 -j` extracts the JPEG as
the first image on that page. The extracted panel omits numbers printed as separate PDF text
objects. The original asterisks mark paired cells with asynchronous division stages. The 2 µm
bar remains intact and is identified in slide text. The image shows live cells with Nile
Red-stained membranes. The NASA image supplies site context. The retired USU/DOE Commons image
remains in the asset folder with its unsupported public-domain claim documented in the catalog.

### December 2026 fit repair: 22B

The Ribosome Snapshot uses the same 1FJG and 1FFK course renders as two image-only objects, side by side in the left panel; native text identifies their organisms and subunits. The repair-a-claim task, five-minute response sequence, and separate reasoning check remain. The radiation slide uses `image-comparison` to keep the NASA and Floc'h images in separate upper slots and their editable context and scale statements in lower slots. No image was changed. Projected legibility and fit await assembled export review.

### December 2026: 22B optional crystal-packing story

The optional extension now asks students to predict which arrangement gives sharp diffraction
spots, then connects ordered repetition to reinforcement at particular angles. The later clear
versus cloudy and evaporation comparisons distinguish appearance and concentration from proof
of lattice formation; the contact row is a one-dimensional schematic. The final lysozyme image
is the same public-domain-dedicated Del45 image used earlier in the deck. Course diagrams are
original BIOL 301 artwork; the retired diagrams remain in their asset directory. The new
`xtal22-order-vs-disorder.drawn.svg` repeats the same protein symbol in both arrangements;
`xtal22-clear-cloudy.drawn.svg` shows separate samples with matching symbols and diffuse particles.
Both are conceptual, not to scale. McPherson and
Gavira (2014), [Introduction to protein crystallization](https://journals.iucr.org/f/issues/2014/01/00/en5545/),
is the existing conceptual source. Actual spot quality depends on crystal order and measurement;
spots are not direct photographs of atoms, and their intensities alone omit phase information.

The opening asks for a written prediction before the next page supplies feedback. As a design
choice for this self-study extension, that sequence adapts Barkley and Major, *Interactive
Lecturing* (2018), "Linked Lecturettes," step 3, which suggests a question or quick write between
short explanatory segments. Projected fit and export behavior require assembled-deck review.


### Table sugar molecular diagram

The standalone sucrose Haworth diagram uses the stereochemical SMILES from
[ChEBI:17992](https://www.ebi.ac.uk/chebi/searchId.do?chebiId=CHEBI:17992).
Ferrum renders the six-membered glucose ring at left and the five-membered fructose ring
at right, joined by the glycosidic oxygen. Generate the native artwork with:

```bash
"$HOME/nsh/RUST/ferrum-chemical-forge/build/bin/ferrum" haworth 'OC[C@H]1O[C@@](CO)(O[C@H]2O[C@H](CO)[C@@H](O)[C@H](O)[C@H]2O)[C@@H](O)[C@@H]1O' -o _temp/sucrose-haworth.svg
```

The slide SVG crops the page to the rendered ink using the bounds helper in
`biol301/chemistry/ferrum.py`. Native slide text identifies the rings and linkage.
