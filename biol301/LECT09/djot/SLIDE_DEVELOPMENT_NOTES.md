# Lecture 09 development notes

Use the [image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md) when updating slide artwork.

## `lect09c-membranes_2.djot`

Import record: `assets/lect09c-membranes_2/import_report.json`.

### Current Servier artwork

- Slides 33 and 34 use the matching celery-cell figures `celery-blue-servier.svg` and
  `celery-yellow-servier.svg`. Slide 33 shows a distended protoplast in distilled water with water
  arrows pointing in; slide 34 shows a shrunken protoplast in saltwater with arrows pointing out.
  The SVG metadata records both source slides and the shared edits.
- Both figures adapt the local
  `../../../OTHER_REPOS/bioicons/static/icons/cc-by-3.0/Chemistry/Servier/beaker-empty.svg`
  Servier icon. The source composition removes graduations and a sticker, then adds clear liquid,
  the enlarged celery cell, its rigid wall and protoplast, a water label, and directional arrows.
- Each slide has an editable `@citation` block crediting the adapted beaker to Servier Medical Art
  via Bioicons under CC BY 3.0. The slide text and explanation remain editable in Djot.
- For normalized visual comparison, render the local icon and each live composite at 900 px on
  white with `rsvg-convert --width 900 --background-color white`.
