# Scientific illustration standard

Use this standard to create and review scientific figures for any course. Start with the
observation, comparison, or prediction the figure needs to support. Choose a representation that
lets students point to the evidence for their answer.

## Choose the representation

- **Experimental evidence.** Keep measurements, scale bars, units, legends, specimen
  orientation, and meaningful image detail. Identify measured points, interpolations, and
  calculated examples in the figure or caption. Credit the source and describe any treatment
  that affects interpretation.
- **Structure-based views.** Use the appropriate deposited assembly, chains, and ligand-bound
  state. Check the silhouette, subunit boundaries, and ligand contacts against the coordinates.
  Align views at the same orientation and scale when comparing states. Preserve genuine 3D
  evidence and distinguish projected coordinates from annotations and inferred paths.
- **Teaching models.** Simplify around the mechanism students need to read. For BIOL 301, use
  Campbell Biology and OpenStax Biology 2e to gauge the level of detail. Keep the participants,
  order of events, and spatial relationships the explanation depends on. Mark generic shapes as
  schematic. Explain extra steps in speaker notes.
  [OpenStax enzyme examples](https://openstax.org/books/biology-2e/pages/6-5-enzymes)

## Design recognizable forms

- Start with references for the organism, prop, or equipment in the intended view and state.
  Use photographs, motion sequences, or equipment diagrams to check proportions, joints,
  surfaces, and contact points. Match the organism's life stage and choose a level of detail
  appropriate to the students' age and course.
- Sketch the silhouette and the negative spaces between limbs, overlapping parts, or the subject
  and its supports. Compare these studies at slide size. Choose the outline, stance, and gaps
  that make the subject and action readable before adding small details, labels, or effects.
- For a sequence, sketch the states together. Keep identifying features and scale consistent,
  then vary the pose, contact points, or arrangement that students need to compare.

## Draw with consistent geometry

- Choose a section, flat projection, or perspective appropriate to the subject. Use one
  coherent view within a panel. In comparable panels, match viewpoint, scale, and orientation
  unless the view itself is the lesson. Draw visible and hidden surfaces consistently.
- Build smooth contours with clean joins and purposeful overlaps. Match curves that represent
  the same rim, surface, or object across panels. Keep vessels, fill surfaces, and occlusions
  consistent with the viewing angle. The Servier beaker example below shows these cues.
- Give silhouettes and important section boundaries clear outlines. Use lighter internal
  detail and leaders so they remain secondary. Keep labels close to their targets, with clean
  leader endpoints and room around type. Use color with shape, position, or text when a
  distinction matters.
- Use a separate path for each arrow. At slide size, leave space between its tip and target
  and make the arrowhead wings distinct from the shaft.
- Inspect letters and symbols against the bands, fills, outlines, and leaders they touch in
  the rendered figure. Check symbols inside shapes and labels at line crossings. View the
  figure in grayscale at teaching size. Outline light data marks or add a second cue for
  identity, such as shape or position.
  [COLOR_CONTRAST_ACCESSIBILITY.md](../COLOR_CONTRAST_ACCESSIBILITY.md)
- Show binding with a plausible contact or a complementary pocket. Across model states, keep
  the same features recognizable and isolate the change being taught. Explain dashed paths or
  guides used for inferred routes or transferred locations.
- Keep the source vector editable and preserve the artwork's proportions. Crop unused space
  while retaining labels and arrowheads. Use a transparent canvas and the repository's type
  and palette conventions. [SVG diagram components](SVG_DIAGRAMS.md)
- Keep raster evidence and vector artwork in separate files and compose them on the slide.
  Use standalone WebP for original or instructor-owned raster artwork. Keep third-party
  photos and plots local in their original PNG or JPEG format.
  [Raster image guide](RASTER_IMAGE_GUIDE.md)

## Generate explicit 2D chemistry

Generate every explicit atom-and-bond drawing with the Ferrum Chemical Forge Rust CLI, including
chemical structures inside published textbook figures, reactions, and answer choices. In a
composite, replace the chemical component and preserve the surrounding experimental evidence,
3D representations, and schematic context. Check credit and adaptation terms for the source.
Molecular silhouettes, formula-only labels, and coordinate-based 3D views retain the tools that
fit their representation.

1. Verify the structure's isomeric SMILES (IsoSMILES) against an authoritative record or the
   cited source. Check connectivity, bond order, charges, protonation, and stereochemistry.
   For reactions, verify the participants and intended atom and charge balance.
2. Use Ferrum for the projection, atom and bond highlights, labels, bond weights, and spacing.
   Validate and render with the Rust CLI. Inspect the exported molecule and try other verified
   Ferrum routes if the first fails. When independent review confirms a limitation, record
   the affected placement, verified input, reproduction command, expected and actual results,
   and local disposition. Preserve the supported lesson and original evidence where its terms
   permit, then continue with other figures.
   [Illustration verification and completion](../active_plans/active/biol301_scientific_illustration_plan.md#verification-and-completion)
3. Place the intact SVG with uniform scaling. Compose the surrounding panels, captions,
   and legends in the slide recipe. Preserve the generated atom, bond, ring, and stereochemical
   geometry. Save the verified IsoSMILES, source, Ferrum version, and generation command.
   Keep hand-entered atom and bond coordinates out of the recipe.
   [Biochemistry image tools](BIOCHEMISTRY_IMAGE_TOOLS.md#ferrum-chemistry-and-sugars)

For **open-chain D-glucose in Fischer projection**, draw CHO at the top and CH2OH at the bottom
of the vertical carbon chain. The C2 through C5 OH groups point right, left, right, right.
Horizontal bonds project toward the viewer and vertical bonds away. For **D-glucopyranose in
the standard Haworth view**, put the ring oxygen to the back right and C1 at the right. Draw
the front edge heavier than the rear edge. C2, C3, and C4 OH groups point down, up, and down,
respectively. The C5 CH2OH group is up. The C1 OH is down for &alpha; and up for &beta;.
Apply those directions in this orientation, and verify the anomer and ring size in the output.
For a sugar with an established code, record the verified `sugar_code` alongside the IsoSMILES.
For a Haworth drawing, also record the ring size and anomer so the recipe identifies the exact
cyclic form.
[IUPAC carbohydrate nomenclature, 2-Carb-5](https://iupac.qmul.ac.uk/2carb/05.html)
[IUPAC Blue Book, Chapter 10](https://iupac.qmul.ac.uk/BlueBook/P10.html)

## Review at slide size

1. Render at the placed size on the slide background. For organisms, objects, or actions,
   hide filenames, captions, titles, and labels. Ask an independent reader new to the brief
   to name the subject, describe its pose or arrangement, and point to any evidence of motion.
   Record the first reading and compare it with the subject and action in the brief and SVG
   description. Resolve any mismatch in the drawing and check it with a fresh reader.
2. Review the labeled figure in its teaching context. Compare the states side by side. Give the
   SVG a descriptive internal title and check that the artwork and alt text support the prompt.
   For a teaching model, ask the reviewer to trace the mechanism or comparison and point to the
   geometry that supports it. For an evidence figure, check identifiers, provenance, axes, units,
   legends, scale, and whether the observations support the stated conclusion.
3. Check hierarchy, overlaps, clipping, and agreement across panels in the placed figure and
   available exports. Check the actual space in the panel and compare label sizes with neighboring
   figures. Adjust the native layout and SVG `viewBox` to use the available room. Check the question
   and reveal together at that size. At a reduced preview size, such as 75%, trace both lines of a
   teaching-critical double bond to their ends and check that an inset points to the same feature
   in the overview. If a reading fails, revise the visible feature that led to it and repeat the review
   at slide size.

### A resting and running bear

Use the same bear proportions in both poses. Give it a heavy torso, short rounded ears,
a blunt muzzle, and broad paws. For a bear resting on its belly, settle its mass low and place
its paws against the ground or fold them under the body. For the running bear, choose a phase
of the stride from a reference sequence. Match the joint bends and paw positions to that phase
and leave clear gaps between the reaching and tucked limbs.

Show each pose on its own at slide size with text and teaching annotations hidden. If the reviewer
sees a dog, rework the head, torso, and paws from the reference. If the running bear looks like it
is standing or floating, reshape the stride and clarify paw positions relative to the ground.
A whole-animal figure can show heat direction when that information is part of the lesson.
Lecture 10B zooms from the running bear to one recovering muscle cell. Show the cell boundary
and describe it in the alt text. Leave the direction and amount of heat transfer for students
to predict from the changes in stored energy.
[lect10b-energy.djot](../../biol301/LECT10/djot/lect10b-energy.djot)

### Examples from lecture assets

**Pass: vessel geometry.** Both dialysis panels use the same beaker view, consistent rims
and liquid surfaces, and distinct marks for retained protein and mobile salt ions. The
schematic additions support the comparison. The original slide credits Servier Medical Art via
Bioicons (CC BY 3.0).
[LECT04B development notes](../../biochem/LECT04/djot/SLIDE_DEVELOPMENT_NOTES.md)

![Matched Servier beakers with a dialysis bag and the distribution of protein and salt before and after equilibration](illustration_examples/dialysis-buffer-exchange-servier.drawn.svg)

**Revise: binding-site teaching model.** The earlier model uses a rounded rectangle and small
notches for every state. The triangular and angular symbols make the two sites findable, but
the shallow distal notch and sharp join leave little visible contact for students to compare.

![Earlier binding schematic with rounded rectangles and shallow angular or semicircular notches](illustration_examples/inhibitor-comparison-before.drawn.svg)

**Pass: binding-site teaching model.** The revision retains one recognizable asymmetric enzyme
contour across the three panels. Each occupied pocket follows its ligand's contact surface.
The last panel shows both ligands bound. The separate rate comparison in the next lecture
figure supplies the kinetic evidence.
[Calculated inhibition curves](../../biol301/LECT11/djot/assets/lect11b-enzymes/inhibition-kinetics.drawn.svg)

![Revised binding schematic showing substrate in the active site, a competitor in the same pocket, and both substrate and a separate-site inhibitor bound](../../biol301/LECT11/djot/assets/lect11b-enzymes/inhibitor-comparison.drawn.svg)
