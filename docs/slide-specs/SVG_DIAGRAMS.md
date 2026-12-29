# SVG diagram components

In ODP, keep authored slide text editable above transparent objects and slide objects movable;
labels integral to a figure can remain in its image. For a labeled vector diagram, use a
self-contained SVG with vector artwork, leaders, and arrows. Labels may be SVG text or vector
paths and may extend beyond the artwork. Size the SVG viewport to include them. Place raster
artwork directly on the slide with any added labels in native Djot text boxes. Keep slide titles,
captions, and explanatory prose in native Djot text boxes. Build the slide layout in Djot.
Use the [image replacement checklist](IMAGE_REPLACEMENT_CHECKLIST.md) when selecting or replacing
figure artwork.

## Asset contract

- Store SVGs with the deck's other assets. Give each a meaningful title and description, and include source metadata where appropriate. Use portable paths. Keep longer provenance and slide-specific placement details in the linked [slide development notes](AUTHORING_GUIDE.md#slide-development-notes).
- Supply positive absolute width/height or a finite, positive-size `viewBox`.
- Use a transparent canvas so the slide background shows through. Crop unused outer space while
  keeping labels, strokes and arrowheads clear of the viewport edge. Preserve white fills that
  belong to biological structures or annotation panels.
- Never embed raster images in vector artwork. Place original or instructor-owned raster assets
  as standalone WebP files and local third-party raster assets in their original PNG or JPEG
  format. [Raster image guide](RASTER_IMAGE_GUIDE.md)
- When labels are text, use explicit coordinates, fonts, sizes, and subscript positioning.
- Apply the font roles in [HUMAN_GUIDANCE.md](../HUMAN_GUIDANCE.md): Atkinson Hyperlegible Next for
  ordinary SVG text, Atkinson Hyperlegible Mono for monospace and IBM Plex Sans Condensed for
  narrow text. Use the installed families by name; keep font files out of individual SVGs.
- Use simple shapes and paths. Put solid dark labels on a clear field. If artwork runs behind a
  label, use a separate light background shape to keep the text readable.
- Keep leaders and arrows as vector paths. Use stable group and element IDs where useful.
- Use static, self-contained content; external resources, scripts, and foreign objects are rejected.
- Keep original SVG files in the deck assets. For a source SVG at least 128 KiB, or at least
  12 KiB when it uses linear or radial gradients, ODP export embeds a generated transparent WebP
  at quality 90 and targets a 1600-pixel long edge, subject to rounding. This supports the goal of
  keeping generated PDFs under 1 MiB. The source SVG remains intact. Generated math SVGs follow
  their normal export path.
- SVG sizing reads the viewport directly. LibreOffice produces the PDF with image resolution
  reduced to 80 dpi. The pypdf bookmark pass merges duplicate PDF objects.

## PDF rendering

- Declare `font-family`, `font-size`, and `font-weight` separately. LibreOffice can drop
  fonts declared with the `font` shorthand. Use `600`, `700`, or `800` for bold labels.
- Use six-digit hex colors with `fill-opacity` for translucent fills. Use supported digits and
  signs on explicitly positioned subscript and superscript baselines. For negative charges,
  check that the chosen font has the ordinary minus glyph.
- Crop nested Ferrum drawings with an explicit `clipPath` on an untransformed wrapper group.
  Put the content transform inside the wrapper. LibreOffice can ignore nested viewport overflow.
- Validate path data. Each cubic segment needs both control points and an endpoint. Use the
  file and line in the diagnostic to repair the SVG and its owning recipe, then rebuild and
  inspect the exported page.
- Compare actual exported pages with SVG previews at slide and thumbnail sizes. Check crops,
  transparent fills, label weight, and the legibility of numerals, strand-end primes, and charges.
  LibreOffice can paint a contrasting outline over live text despite its SVG `paint-order`.
  Use the repository's headless export workflow and sandbox permissions. [AGENTS.md](../../AGENTS.md)

## SVG filenames

- Use `name.drawn.svg` for a reviewed original drawing composed of vector shapes and text.
  Lint and builds reject `image` and `feImage` elements anywhere inside it, including nested
  SVGs and filter definitions.
- Use ordinary `name.svg` for licensed source artwork and for SVGs awaiting provenance review.
  Confirm each item's ownership and redistribution rights before including it in a deck.

Existing `.image.svg` files are legacy assets and may still import. When updating one, keep
any raster component in a separate file and preserve its attribution.

ODP import selects an original metafile or SVG before an alternate raster preview when both are
present. SVM imports as PNG. EMF and WMF import as SVG. Failed conversions and converted SVGs
without live text receive review reasons. Review these cases against the source when possible.
A failure alone does not show what unseen content needs reconstruction. The measured behavior
and LibreOffice compatibility corrections are recorded in
[../archive/metafile_vector_followup.md](../archive/metafile_vector_followup.md).

Existing labels already baked into source artwork remain part of the image. Use SVG text or paths
for labels in vector drawings and native Djot labels for standalone raster images. Review labels
at presentation scale, particularly after changing crops or fonts.

### Normalize a drawn SVG

The [normalizer](https://github.com/vosslab/svg-creative-tools/blob/main/docs/USAGE.md#normalize-a-viewport)
fits a static drawing's viewport to its painted bounds and removes a plain canvas-sized
background. Bioicons includes Servier Medical Art icons, and its per-item record identifies the
creator and license. For example, `Chemistry/Servier/beaker-empty.svg` is credited to Servier
under CC BY 3.0. Check the matching record in
`OTHER_REPOS/bioicons/static/icons/icons.json` and retain the original icon unchanged for
comparison.

An icon can identify equipment without teaching its operation. A teaching diagram needs the
relationships, labels, and boundaries students must interpret. An evidence figure preserves
source data and visual meaning. Select an icon family that matches the subject, then adapt only
what the teaching purpose requires. The lecture examples use `specific-activity-servier.svg` on
[LECT04G slide 29](../../biochem/LECT04/djot/lect04g-chromatography_2.djot),
`gradient-loading-servier.svg` on [LECT04E slide 18](../../biochem/LECT04/djot/lect04e-centrifugation.djot),
and `paper-chromatography-servier.svg` on [LECT04B slide 31](../../biochem/LECT04/djot/lect04b-purification.djot).
Their placement notes are in
[LECT04 slide development notes](../../biochem/LECT04/djot/SLIDE_DEVELOPMENT_NOTES.md).

Keep an untouched source copy and preserve the icon's proportions when placing it. Crop unused
outer space with `rsvg-convert` previews and `svg_tools.normalize_svg` in `_temp/`. Inspect the
standalone icon and the composed SVG at the intended size. Check bounds, clipping, white fills
that belong inside the artwork, and stroke visibility. Copy reviewed finished artwork into the
deck's local assets directory. Credit the original creator, source, license, and changes in the
figure metadata and visible attribution where required. A CC BY 3.0 item does not establish
rights for other items in the collection.

This example checks the Servier beaker against a real composition used on the specific-activity
slide. Run it from the slide-builder root. It creates a fresh scratch directory under `_temp/`.

```bash
set -eu
root="$PWD"
mkdir -p "$root/_temp"
scratch="$(mktemp -d "$root/_temp/servier.XXXXXX")"
icon="$root/OTHER_REPOS/bioicons/static/icons/cc-by-3.0/Chemistry/Servier/beaker-empty.svg"
composed="$root/biochem/LECT04/djot/assets/lect04g-chromatography_2/specific-activity-servier.svg"
cp "$icon" "$scratch/servier-beaker-original.svg"
cp "$icon" "$scratch/servier-beaker.drawn.svg"
rsvg-convert --width 800 --background-color white \
  --output "$scratch/beaker-before.png" "$scratch/servier-beaker.drawn.svg"
(cd "$HOME/nsh/svg-creative-tools" && \
  source source_me.sh && \
  python3 -B -m svg_tools.normalize_svg "$scratch/servier-beaker.drawn.svg" && \
  python3 -B -m svg_tools.normalize_svg --write "$scratch/servier-beaker.drawn.svg")
rsvg-convert --width 800 --background-color white \
  --output "$scratch/beaker-after.png" "$scratch/servier-beaker.drawn.svg"
rsvg-convert --width 1200 --background-color white \
  --output "$scratch/specific-activity-composed.png" "$composed"
```

The `.drawn.svg` working copy is for this normalizer's input contract. Keep the reviewed asset
suffix that fits the vector artwork, either ordinary `.svg` or `.drawn.svg`. This source icon
already fits its painted bounds, so the report says `no changes`.
Keep slide text in native Djot text boxes and ordinary ODP text. Follow the
[master image replacement checklist](IMAGE_REPLACEMENT_CHECKLIST.md) when selecting or replacing
figure artwork.

## Comparison layout

`image-comparison` gives two diagrams equal-width upper slots and two native captions a shared
lower row. Caption measurement determines the lower row height; diagrams receive the remaining
space and retain their aspect ratios. Each upper slot accepts one image. Each lower slot accepts
one or two paragraphs. A title is optional. Ordinary `four-panels` behavior is unchanged.

```djot
=== layout: image-comparison

# M checkpoint

@top-left

![Stop state](assets/checkpoint_stop.svg)

@top-right

![Go-ahead state](assets/checkpoint_go.svg)

@bottom-left

Without full chromosome attachment, a stop signal is received.

@bottom-right

With full chromosome attachment, a go-ahead signal is received.
```

Keep short identifying labels within the SVG. Keep conclusions, conditions, and teaching prompts
in the caption slots. If a figure depends on shared stage labels, preserve those labels when
splitting it; a single larger SVG can be preferable to two ambiguous fragments.

## Definition emphasis

Use `[*Sister chromatids*]{underline=true}` for bold, underlined terms. Selective color composes
with both: `[*Homologous chromosomes*]{color=blue underline=true}`. The definition remains plain
text. Inherited ODF bold and underline are retained by import; explicit normal/none resets prevent
formatting from leaking into the rest of a paragraph. Unknown span attributes are rejected.

## Visual acceptance

Record rejected LLM drawings and their repair targets in
[../SVG_REPAIR_BACKLOG.md](../SVG_REPAIR_BACKLOG.md). Keep exact asset paths and distinguish
completed removals from drawings still in use with replacement recommended.

Start with one candidate, one original SVG and one direct preview at intended display size.
Brief artist and manager review checks taught relationships, labels, leaders, subscripts,
transparency and figure boundaries. Keep captions and surrounding prose native; use the known
image frame when available.

Use extra sizes, independent review or a targeted consumer/export check for a concrete concern:
a known LibreOffice SVG failure, crop, overlay, reveal or uncertain image frame. Inspect only the
placement and context needed to resolve it. Complete ordinary art milestones through the brief
review and image-URL integration; classroom, playback, printing and instructor feedback are optional.

Keep source provenance in [slide development notes](AUTHORING_GUIDE.md#slide-development-notes).
Use `@speaker-notes` for instructor delivery cues. Retain `@replaceme` where teaching relationships
or reveals still need reconstruction, and record unresolved targets with a reason.

Lecture 06 results and remaining work are recorded in
[../../genetics/LECT06/djot/LECT06_REVIEW.md](../../genetics/LECT06/djot/LECT06_REVIEW.md).
