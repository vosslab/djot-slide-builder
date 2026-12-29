# BIOL 301 illustration review

For current drawn SVG artwork and independent review evidence across both courses, see
[drawn_svg_review.md](drawn_svg_review.md).

The earlier BIOL 301 review covered 99 Djot masters and 1,573 image placements, including 19 hidden placements.
Use [biol301_artwork.tsv](biol301_artwork.tsv) to locate each image, its panel, and its repeated
or hidden uses. Use
[artwork_evidence.tsv](../../../biol301/artwork_evidence.tsv) to trace source and license evidence
for an asset or an individual component. The decisions below reflect review of the figures in
their teaching context. Slide numbers refer to Djot source order.

## Scientific corrections

- **Lectures 01-05.** Replotted neutron counts and encoded isotope stability by shape as well as
  color (02B49). Replaced the extra water phase boundary and distinguished pit-to-pit flow in
  tracheids from flow through a vessel perforation (02C36, 41). Kept the same three units before
  and after polymer assembly (04B6). Connected polysaccharide branches to their parent chains
  and distinguished covalent cellulose links from interchain hydrogen bonds (04C4, 18).
  Restored the kinesin anchor and stepping contact (04E32) and connected the nascent transcript,
  nuclear pore, and ribosome components to their respective paths (05C34-36).
- **Lectures 06-10.** Distinguished DNA replication from chromosome doubling (06B8), held cube
  scale constant for surface-area comparisons (06B19, 23), connected the electron path through
  the TEM specimen to its detector (06C28, 32), and redrew ER and Golgi compartments with
  ribosomes on the cytosolic face and cis and trans on opposite faces (06D31, 35, 38-40, 52).
  Corrected filament growth and intermediate-filament packing, redrew the 9+2 axoneme, and routed
  solute through the gap junction (07B16, 18, 23, 25, 07C18, 07D23). Distinguished the bacterial
  envelopes, showed the intrabilayer fracture plane, and opened the actual vesicle fusion pore
  (08B42-43, 09B18, 09C22). Matched the aquaporin cutaway to the highlighted AQP1 subunit and
  showed one pore per subunit (02C58, 09C7).
- **Lectures 11-16.** Aligned substrate entry with the enzyme pocket and gave catalyzed and
  uncatalyzed curves one equilibrium line (11B5-7, 29-32). Showed simultaneous binding at separate
  pockets and paired the model with rate curves that distinguish pure noncompetitive and mixed
  inhibition (11B60-61, 16C15). Restored water in citrate synthase and
  inorganic phosphate in the GDP and ADP branches of the cycle (12B). Separated the electron
  route from proton flow toward the stroma through ATP synthase (13D10, 16C31). Showed bicarbonate
  as the PEPC substrate in the C4 route (14E6, 16C38), separated PP<sub>i</sub> from cAMP hydrolysis
  (15D12), and traced membrane closure and fusion in autophagy (16B5:12, 16C50).
- **Lectures 17-21.** Matched the capsule, treatments, and outcomes across the Griffith sequence
  (17C6-10). Rebuilt right-handed B-DNA with distinct grooves, aligned the Meselson-Stahl density
  references, and placed the growing 3&prime; ends at the two polymerase cores (18B20, 18C8, 36).
  Distinguished released RNA from continued transcription and marked the poly(A) tail after
  cleavage (19C16, 20C26). Showed linear and lariat intron products and paired anticodons to their
  codons before peptide transfer (20C27, 21C4).
- **Lectures 22-26 and writing.** Restored the two candidate traces on identical density contours
  (22B12). Connected both ribosomes to the same nascent transcript and the 3&prime; overhang to
  telomerase's RNA template (22B31, 22C39, 59, 22E23, 23B12). Anchored immune contacts in opposing
  cell membranes (23C11, 23E8, 17), wrapped continuous DNA around nucleosomes (24C62), separated
  the retroviral envelope, capsid, and two RNA copies, and drew the viroid as one folded circular
  RNA (26C16, 26D10). Marked blade base and tip in the writing exercise (W04:22, 24).

The review keeps experimental micrographs, measured plots, deposited structures, and intentional
quiz contrasts in their teaching roles. It also retains suitable credited noncommercial art where
the figure serves the lesson and the terms allow its use. A Ferrum replacement in a composite
preserves its other evidence, labels, and credits. The
[scientific illustration standard](../../slide-specs/SCIENTIFIC_ILLUSTRATION_STANDARD.md) governs
both new figures and these replacements.

Ferrum replacements include the charged and isomeric carbon examples, the glycinate protonation
comparison, the named amino acids and peptides, the lipid quiz structures, the glycolysis matching
molecules and redox cofactors, and the nucleotide bases. The drawings preserve the morphine
stereocenters (02B30, 70),
the terminal &gamma; phosphate of ATP (03C, 10B), tryptophan's five- and six-membered indole rings
(22B56), and the Gly76 carbonyl to the Lys48 side-chain nitrogen in the ubiquitin linkage (25B21).
In 05D14, a teal highlight traces the same glycerol oxygen into glyceryl 1-monopropionate. The 05D18-21
quiz and feedback now use verified Ferrum structures for B (hydrocortisone acetate), E
(tripalmitin), F ((9Z,12Z)-linoleic acid), and G (propanoic acid).

## Raster wrapper replacements

Separated or replaced 19 SVG raster wrappers on 23 slides in 14 decks. The affected slides were
02B:60, 02B:64, 04D:13, 04E:6, 04E:69, 06C:9, 06C:35, 06C:55, 06D:46, 06D:48, 06D:56, 06D:57,
08B:47, 09B:33, 13C:5, 13D:18, 16B5:2, 16B5:3, 16C:33, 18D:23, 22B:17, 22B:38, and 23C:9.

- 04D:13 uses native Ferrum highlights on phosphatidylcholine. 22B:38 pairs a connected
  Ferrum sucrose Haworth drawing with two separate sugar photos.
- The Golgi identification prompt moves from 06D:46 to the larger TEM on 06D:48. The claim on
  06D:56 describes pigment uptake in the imaged cell. On 06D:57, the same mitochondrion persists
  inside the newly formed double membrane, and the text describes lysosomal fusion.
- 13C:5, 13D:18, and 16C:33 use separate JPEG crops for the chlorophyll insets and measured
  spectra, alongside a Ferrum all-trans &beta;-carotene drawing. 22B:17 gives the measured
  diffraction plot a larger panel.

## Ferrum 26.12 chemistry refresh

The December 27 rebuild started with CLI payload `56a6f1b2dbb6`. The final pass used
`43521feb5940` with its matching Python runtime. The [lecture recipes](../../../biol301/chemistry/README.md) regenerated 163
SVGs used in 215 placements. The [sugar catalog](../../../biol301/LECT04/chemistry/sugars.yaml)
records isomeric SMILES, sugar codes and configurations. RDKit recovered the expected
stereochemistry from both SMILES and V2000 exports for all seven configured single rings
and seven linked sugars. The generic cellotetraose record leaves one center unspecified.
The cellulose figure uses the separate entry with a beta reducing end.

| Placement | Current treatment |
| --- | --- |
| 02C, 03C, 04C, 04D, 05D | Ferrum produces open-chain Fischer projections, both glucose anomers, the beta chair and quiz views. The classification question keeps the two unspecified configurations. |
| 03C29, 05C19, 10B16 | The ATP views share one orientation. The alpha, beta and gamma labels sit beside the highlighted phosphorus atoms. The base stays unnamed in the 05C identification prompt. |
| 04E | Gly-Ala and Ala-Ser-Val run from the amino end on the left toward the carboxyl end on the right. Ferrum marks the peptide bonds in gold. |
| 04B, 04C, 22B | Complete Haworth graphs show the glycosidic oxygen of maltose, lactose and sucrose. The reaction models distinguish the oxygen in water from the oxygen in the bridge. |
| 04C15, 35, 38 | Maltotriose models a short stretch of amylose. A six-residue glycogen fragment marks the 1-6 bridge. The cellulose projection sits beside a model of hydrogen bonds between chains. |
| 05C, 05D | The free pentoses use `ARRDM` and `AdRDM`. The A-G detail numbers the first ribose. Names sit beside each base in the A-G-C strand. Free sugars and bases have separate comparisons. The ester question tracks one oxygen in teal. |
| 11C, 12B | Ferrum draws all ten glycolysis steps and both phase overviews. Ordinary open-chain structures keep the phosphate groups that the Fischer command cannot place. Consistent chain orientation makes the C3-C4 split visible in step 4. The cofactor details highlight C4 of NAD and N1 and N5 of FAD before and after reduction. |
| 13C, 13D, 16C | Ferrum's coordination example places Mg in the chlorin ring. The absorption spectra retain their original credit. |
| 15C, 15D | Green ring bonds distinguish three cyclic eicosanoids from two open-chain leukotrienes. Ferrum's matched PIP2, DAG and IP3 views preserve the acyl chains and highlight phosphorus. |
| 19C | Alpha-amanitin and rifampicin use the verified molecular inputs. The photograph and bound structure remain separate evidence. |

The final pass changed 77 SVGs across 99 placements and 10 editable CDML files.
All ten recipes ran. All 186 ordinary catalog entries retained their isomeric graphs
through CDML and SMILES export. Every input bond appeared in both the ordinary and
skeletal SVG checks. This allowed removal of explicit hydrogen workarounds from 11
entries. Hydrogen atoms used in the lesson remain explicit.

Review covered contact sheets of the changed figures and enlarged views of ATP, RNA,
peptide bonds, cofactors, Calvin cycle intermediates and eicosanoids. Ferrum draws the
atom and bond highlights. The slide recipes supply the teaching labels and arrange
whole structures. The overview panels give context for the detailed reaction slides.

The 05C antiparallel strand and 25B ABH figures are connectivity diagrams with symbols for
whole residues. The 18B Watson-Crick contacts use the measured 1BNA coordinate frame.
Preserve that geometry when comparing the two base pairs.

Two external code tables swap L-psicose (`MKLLLM`) and L-tagatose (`MKRRLM`). The verified
L-psicose OH sequence is left, left, left. The L-tagatose sequence is right, right, left.
The [original handoff](ferrum_26_12_handoff.md) describes an earlier build.

## Verification and limits

Lint passed for 99 masters and 3,363 source slides. The inventory recorded 1,573 placements,
996 distinct SVG paths, and zero asset problems. The credit check covered 1,443 placements
in 73 academic and writing masters, with zero pending placements and zero stale records.
The 130 placements in shared announcement masters were outside the credit check.

Before the chemistry refresh, the course team rebuilt 14 affected ODP and PDF pairs. Independent scientific and visual reviews checked
all 23 affected pages in the rebuilt PDFs. The static review proof is
`output/biol301_artwork_review.pdf`.

An earlier build exported 99 ODP and PDF pairs. Text checks of those PDFs found placeholder
prompts only on reusable announcement pages. Scientific review of those exported samples
included 02B30 morphine, 04D13 phosphate cis cue, 04D25 ester detail, 05C12 cytosine
1H and explicit thymine H, 05D14, 06C13/24/28/32/54, 11B60-61, 12B39, and 18D7.

That earlier review screened contact sheets against source slides and inspected selected figures
at larger sizes. Standalone SVG checks included XML, viewBox, local references, and librsvg
renders. Chemistry reviews checked relevant molecular graphs, stereocenters, charges, and
reaction bookkeeping against recorded sources. Live playback and room projection remain
unverified.
