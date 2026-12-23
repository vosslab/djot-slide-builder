# Lecture 09 development notes

[Image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md)

## [lect09b-membranes_1.djot](lect09b-membranes_1.djot)

- Reading. OpenStax Biology 2e, Mary Ann Clark, Jung Choi, and Matthew Douglas (2018), section
  5.1, "Components and Structure." It supports the fluid mosaic model, phospholipid/protein/
  carbohydrate organization, membrane fluidity, recognition, and receptors. The assigned BPQ is
  `problems/multiple_choice_statements/cell_biology/membrane_diffusion.yml`. The slide adapts
  only the O2 versus Na+ bilayer-permeability contrast and limits the question to an intact
  protein-free bilayer. Water and ethanol are omitted because their permeability is relative.
- Activity. "Predict: What Crosses A Protein-Free Bilayer?" Students choose and record a reason
  individually for 30 seconds, compare for 60 seconds, and revise for 30 seconds before adjacent
  feedback. Barkley and Major (2018), Chapter 2, "Integrating Lectures and Active Learning,"
  section "Asking Students Questions," informs the individual-then-peer response pattern.
- The original membrane sequence, questions and reveal behavior, 29 image assets, and credits
  remain. On p11, OpenStax Figure 5.2 replaced the original `image_004.jpg` placement. The
  original image remains in the assets folder with its embedded Pearson credit. The replacement
  image data comes from `word/media/rId23.so` in
  `biol301/old/OpenStax/biology-2e/5-1-components-and-structure.docx`. OpenStax Biology 2e,
  section 5.1, "Components and Structure":
  https://openstax.org/books/biology-2e/pages/5-1-components-and-structure. The source caption
  credits Rao, A., Ryan, K., Fletcher, S., Hawkins, A., and Tag, A., Department of Biology,
  Texas A&M University. The printed credit reads "Rao, Ryan, Fletcher, Hawkins, and Tag (Texas
  A&M University); OpenStax, Biology 2e (CC BY-NC-SA 4.0). Access for free at openstax.org."
  The labeled integral protein shows a hydrophobic region against the bilayer interior and
  hydrophilic regions extending into fluid on both sides.
  The 2024 PDF and oldviews confirm source pages 7-16, 21-24, 26, 29-30, 33, and 40-43.
  Figure-specific anchors include the repaired phospholipid bilayer at source slide 6, Frye-Edidin
  mixing at source slide 7, the self-labeled protein figure at source slide 21, cell recognition
  at source slide 40, and the ABO / HIV-CCR5 examples at source slides 42-43. Pearson credits
  embedded in the original figures remain except the p11 placement, which uses the recorded
  OpenStax Figure 5.2 replacement described above.
- Import repair. The original phospholipid diagram's head/tail relationship is restored as
  editable text. "Scamblase" is corrected to "Scramblase" and "more fluid that" to "more fluid
  than." Source slide 42's universal wording is limited to packed red-cell ABO antigens, with
  plasma-antibody compatibility restored to the explanation. Source slide 43 qualifies the
  CCR5 claim so receptor absence is not presented as a universal guarantee of HIV resistance.
  The He Jiankui panel was shortened while retaining the source image and link. Speaker notes
  keep the December 2019 sentence and fine details. The [Supreme People's Court of China notice](https://english.court.gov.cn/2019-12/31/c_761907.htm)
  supports the sentence and fine. Historical import flags in `import_report.json` remain as
  records. The source notes that the flagged content was compared against the 2024 PDF. The
  source PDF comparison retains the He Jiankui image and timeline context.

## [lect09c-membranes_2.djot](lect09c-membranes_2.djot)

Import record. `assets/lect09c-membranes_2/import_report.json`.

- Reading. OpenStax Biology 2e, Mary Ann Clark, Jung Choi, and Matthew Douglas (2018), sections
  5.2, "Passive Transport," 5.3, "Active Transport," and 5.4, "Bulk Transport." These support
  diffusion/osmosis, active and secondary transport, and vesicular movement. The BPQ match map
  and source identify transporter type in
  `problems/biochemistry-problems/membranes/identify_transporter_type.pgml` and driving force in
  `problems/biochemistry-problems/membranes/driving_force_from_gradient.pgml`. The more advanced
  `coupled_transport_perturbation.pgml` was not used.
- Osmolarity activity. Students calculate osmolarity in osmoles per liter from molarity and
  particles per formula unit. The speaker notes distinguish osmolarity (per liter of solution)
  from osmolality (per kilogram of solvent); the NaCl calculation assumes complete dissociation
  and is an ideal estimate.
- The pH prediction on slides 59-60 asks which side has lower pH, then answers that the
  extracellular fluid has higher H+ concentration and therefore lower pH. It is separate from
  the cotransport-gradient exercise on slides 64-65. Slide 64 gives 45 seconds for an individual
  paper commitment, 60 seconds to compare, and 15 seconds to revise or defend; feedback follows on
  slide 65. The standalone "A Root Cell's Nitrate Cotransport" task uses 3 minutes individual,
  3 minutes partner comparison, and 1 minute revision. Its evidence distinguishes H+ moving down
  its gradient from nitrate moving against its gradient. The H+ gradient is the immediate driving
  force. Barkley and Major (2018), Part 3, Chapter 13, "Asking and Answering Questions," section
  "Peer Instruction," informs the response sequence.
- Summary bridge. The one-minute choice links 07D's tracer-leak evidence to 09B's bilayer
  permeability and 09C's protein-mediated transport while distinguishing transmembrane from
  paracellular routes. Instructor inspiration: Lodish et al., _Molecular Cell Biology_, 9th ed.
  (2021), section 20.2, "Tight Junctions Seal Off Body Cavities and Restrict Diffusion of
  Membrane Components" (local copy: `../../old/cell_biology/Molecular_Cell_Biology-2021.md`).
- Source evidence. The original 84-page 2024 PDF, four oldview sheets, imported baseline, and
  import report. The six sodium-potassium pump stages checked against PDF pages 46-51 remain in
  order. Three recovered figures from pages 4 and 12 and pump pages 46-51 retain their embedded
  Pearson marks. The original Servier celery pair remains on slides 33-34. New OpenStax art
  includes figures 4.18, 5.8-5.13, 5.15, 5.17-5.18, 5.20-5.21, and 5.23-5.24. These IDs are
  recorded here for provenance. They were removed from live slide citations. OpenStax credits
  retain creator/modification attribution and the required access phrase. The tonicity figures
  retain all artist attributions, including the Texas A&M affiliation for Tag, Rao, Hawkins, and
  Fletcher. The live short credit uses "M. Ruiz Villareal" for space.
- Figure choices preserve original repeated animal/plant tonicity placements, the red-cell
  figure, and the original Pearson pump diagrams. Figures and explanatory text use separate
  slots. The diagram sequence retains the individual sodium-potassium pump stages and existing
  question/reveal behavior. The source notes preserve each original pump stage and its position.
- The water-intoxication explanation now describes dilutional hyponatremia, osmotic water entry,
  possible brain-swelling symptoms, and the risk of rapid intake exceeding kidney handling. It
  no longer supplies an unsupported universal hourly threshold. Sources checked were the
  [Mayo Clinic, "Hyponatremia - Symptoms and causes"](https://www.mayoclinic.org/diseases-conditions/hyponatremia/symptoms-causes/syc-20373711)
  and the [CDC Yellow Book, "Heat and Cold Illness in Travelers"](https://www.cdc.gov/yellow-book/hcp/environmental-hazards-risks/heat-and-cold-illness-in-travelers.html).
  Jennifer Strange and the "Hold Your Wee for a Wii" case remain in instructor notes. Prevention
  guidance avoids a universal intake rate.
- Updated and recovered art is locally stored under `assets/lect09c-membranes_2/refreshed/`.
  Existing original figure files remain. No source-wide reuse assertion is made for Pearson or
  other inherited classroom art.

### Current Servier artwork

- Slides 33 and 34 use the matching celery-cell figures `celery-blue-servier.svg` and
  `celery-yellow-servier.svg`. Slide 33 shows a distended protoplast in distilled water with water
  arrows pointing in. Slide 34 shows a shrunken protoplast in saltwater with arrows pointing out.
  The SVG metadata records both source slides and the shared edits.
- Both figures adapt the local
  `../../../OTHER_REPOS/bioicons/static/icons/cc-by-3.0/Chemistry/Servier/beaker-empty.svg`
  Servier icon. The source composition removes graduations and a sticker, then adds clear liquid,
  the enlarged celery cell, its rigid wall and protoplast, a water label, and directional arrows.
- Each slide has an editable `@citation` block crediting the adapted beaker to Servier Medical Art
  via Bioicons under CC BY 3.0. The slide text and explanation remain editable in Djot.
- For normalized visual comparison, render the local icon and each live composite at 900 px on
  white with `rsvg-convert --width 900 --background-color white`.
