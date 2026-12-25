# LECT11 molecule artwork notes

The figures are first-party vector drawings. Quiz intermediates use exact SMILES chemistry inputs, rendered in Ferrum and stored beside the SVGs as CDML. Wedge/hash bonds were added from the SMILES stereochemistry so stereocenters remain visible. Charged pathway forms show carboxylates and phosphate oxyanions at near-neutral pH; G is 1,3-bisphosphoglycerate with an acyl phosphate at C1 and an ester phosphate at C3. Alpha anomers for D, B, J, and K match the old Haworth forms. No compound names or answer labels are embedded in quiz art.

Slide 36 nicotine is rendered in full with RDKit. The NAD and FAD figures show only the redox-active nicotinamide or flavin ring, as in the original comparison; `R` marks the attached ribose/ribityl remainder.

In 2- and 3-phosphoglycerate, the solid C2-O wedge depicts the (2R) forms used in glycolysis.
At C2 the ligand priorities are oxygen, carboxylate carbon, C3, and hydrogen. The first
three run clockwise with the implied hydrogen pointing away. The drawing convention leaves
hydrogens on carbon and oxygen to be inferred from bond orders and charges.
A. D. Smith et al., *Oxford Dictionary of Biochemistry and Molecular Biology* (2000),
entries "phosphoglycerate" and "phosphoglycerate mutase," identifies both glycolytic
intermediates as D-phosphoglycerates with the R configuration.

The editable CDML uses Ferrum's directed single bond `w1` from C2 to oxygen. The SVGs were
updated by hand to match the solid wedge style in GAP and 1,3-BPG.

PubChem CIDs supply structure references. No PubChem image pixels were copied. PubChem advises checking each contributing source's current license; the source-specific terms for the locally cached entries were not verified. The generated vector drawings are original renderings.

| Figure | Structure reference |
|---|---|
| A, 2-phosphoglycerate | [PubChem CID 59](https://pubchem.ncbi.nlm.nih.gov/compound/59) |
| B, alpha-D-glucose-6-phosphate | [PubChem CID 439284](https://pubchem.ncbi.nlm.nih.gov/compound/439284) |
| C, phosphoenolpyruvate | [PubChem CID 1005](https://pubchem.ncbi.nlm.nih.gov/compound/1005) |
| D, alpha-D-glucose | [PubChem CID 79025](https://pubchem.ncbi.nlm.nih.gov/compound/79025) |
| E, glyceraldehyde-3-phosphate | [PubChem CID 439168](https://pubchem.ncbi.nlm.nih.gov/compound/439168) |
| F, pyruvate | [PubChem CID 1060](https://pubchem.ncbi.nlm.nih.gov/compound/1060) |
| G, 1,3-bisphosphoglycerate | [PubChem CID 439191](https://pubchem.ncbi.nlm.nih.gov/compound/439191) |
| H, 3-phosphoglycerate | [PubChem CID 724](https://pubchem.ncbi.nlm.nih.gov/compound/724) |
| J, alpha-D-fructofuranose-6-phosphate | [PubChem CID 21604862](https://pubchem.ncbi.nlm.nih.gov/compound/21604862) |
| K, alpha-D-fructofuranose-1,6-bisphosphate | [PubChem CID 5460763](https://pubchem.ncbi.nlm.nih.gov/compound/5460763) |
| L, dihydroxyacetone phosphate | [PubChem CID 668](https://pubchem.ncbi.nlm.nih.gov/compound/668) |
| Nicotine | [PubChem CID 89594](https://pubchem.ncbi.nlm.nih.gov/compound/89594) |
| NAD+ | [PubChem CID 5893](https://pubchem.ncbi.nlm.nih.gov/compound/5893) |
| NADH | [PubChem CID 439153](https://pubchem.ncbi.nlm.nih.gov/compound/439153) |
| FAD | [PubChem CID 643975](https://pubchem.ncbi.nlm.nih.gov/compound/643975) |
| FADH2 | [PubChem CID 446013](https://pubchem.ncbi.nlm.nih.gov/compound/446013) |

## Visual inspection

All 16 SVGs were rendered with `rsvg-convert` and visually inspected. Quiz structures were compared with their original figures from `all_before.tsv`: carbon counts, ring size, phosphate position/count, carboxylate/charge placement, and the quiz sugar anomers were checked. The slide 36 structures were checked for nicotine's two linked nitrogen rings, NAD ring oxidation state, and flavin ring oxidation state. Ferrum structurally validated each quiz CDML file.
