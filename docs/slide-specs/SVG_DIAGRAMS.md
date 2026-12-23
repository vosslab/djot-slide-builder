# SVG diagram components

Slides and native ODP text must remain editable. A figure may be a single image object. For a
labeled diagram, use a self-contained SVG with original artwork and vector leaders or arrows.
Labels may be SVG text, vector paths, or part of the image, as appropriate. Compose one artwork
image with its associated labels; labels may extend beyond the image rectangle. Size the SVG
viewport to include those labels and leaders. Keep slide titles, captions, and explanatory prose
in native Djot text boxes. Do not convert a complete slide into a bitmap to preserve its layout.

## Asset contract

- Store SVGs beside the deck's other local assets. Include a title, description, and source slide.
- Supply positive absolute width/height or a finite, positive-size `viewBox`.
- Use a transparent canvas so the slide background shows through. Crop unused outer space while
  keeping labels, strokes and arrowheads clear of the viewport edge. Preserve white fills that
  belong to biological structures, annotation panels or embedded source images.
- Embed PNG/JPEG component artwork with data URIs. Preserve transparency and source geometry.
- When labels are text, use explicit coordinates, fonts, sizes, and subscript positioning.
- Apply the font roles in [HUMAN_GUIDANCE.md](../HUMAN_GUIDANCE.md): Atkinson Hyperlegible Next for
  ordinary SVG text, Atkinson Hyperlegible Mono for monospace and IBM Plex Sans Condensed for
  narrow text. Use the installed families by name; keep font files out of individual SVGs.
- Use simple shapes and paths. Add a text outline only when it improves readability.
- Keep leaders and arrows as vector paths. Use stable group and element IDs where useful.
- Use static, self-contained content; external resources, scripts, and foreign objects are rejected.
- Keep original SVG files in the deck assets. For a source SVG at least 128 KiB, or at least
  12 KiB when it uses linear or radial gradients, ODP export embeds a generated transparent WebP
  at quality 90 and targets a 1600-pixel long edge, subject to rounding. This supports the goal of
  keeping generated PDFs under 1 MiB. The source SVG remains intact. Generated math SVGs follow
  their normal export path.
- SVG sizing reads the viewport directly. LibreOffice produces the PDF with image resolution
  reduced to 80 dpi. The pypdf bookmark pass merges duplicate PDF objects.

An embedded bitmap retains its original resolution; wrapping it in SVG does not add detail.

## Drawing and image-wrapper filenames

- Use `name.drawn.svg` for a reviewed original drawing composed of vector shapes and text.
  Git permits this suffix. Lint and builds reject `image` and `feImage` elements anywhere
  inside it, including nested SVGs and filter definitions.
- Use `name.image.svg` for a reviewed SVG with embedded images. Git permits this suffix.
  Examples include original generator captures and the C31 chromosome staining figure.
- Keep SVGs awaiting provenance review under ordinary `name.svg` filenames, which Git ignores.
  Review ownership and redistribution rights before tracking a figure under either suffix.

If validation finds an image inside `.drawn.svg`, use an ordinary `.svg` filename and retain
the file locally, ignored, until its provenance supports tracking. Do not remove source or
copyright information to pass this check. Git ignore rules do not untrack existing files;
`git rm --cached -- PATH` stops tracking while preserving the local file. This does not remove
previous versions from Git history.

The October 31, 2026 migration renamed 31 reviewed drawings with unchanged bytes and stopped
tracking 38 image wrappers while preserving them locally. The reviewed captures that had file
exceptions now use `.image.svg`, along with the handout preview and C31.

ODP import prefers original metafiles over raster previews and converts them directly to SVG.
Failures and converted figures without live text receive review reasons. The measured behavior
and LibreOffice compatibility corrections are recorded in
[../archive/metafile_vector_followup.md](../archive/metafile_vector_followup.md).

Existing labels already baked into source artwork remain part of the image. Newly reconstructed
labels may use text, paths, or image content. Review labels at presentation scale, particularly
after changing crops or fonts.

### Normalize a drawn SVG

Use the drawing repository's [normalizer](https://github.com/vosslab/svg-creative-tools/blob/main/docs/USAGE.md#normalize-a-viewport)
to fit the viewport and remove a plain canvas-sized background. Copy the finished artwork
into the deck's assets directory. Inspect the exported slide for label legibility, clipping,
and internal white fills after a crop.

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
