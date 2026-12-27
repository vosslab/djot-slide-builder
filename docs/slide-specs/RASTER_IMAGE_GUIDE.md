# Raster image guide

The instructor prefers to use slide space for details students need to see. Trim wasted white
space around the subject so it can appear larger. Keep the spacing that helps students read
labels or compare images.

Use this guide for photos and other raster assets placed in slides. For editable vector artwork,
see [SVG_DIAGRAMS.md](SVG_DIAGRAMS.md).
Use the [image replacement checklist](IMAGE_REPLACEMENT_CHECKLIST.md) when selecting or replacing
image content.

## Source and resolution

- Prepare each image from the best authorized original and keep that original recoverable.
  Preserve the proportions, orientation, color, and details students need to see.
- Keep raster artwork in standalone files and reference it directly. Use WebP for original or
  instructor-owned raster artwork. Keep all PNG files and all third-party assets local and
  ignored by Git. Reference third-party JPEG or PNG files in their original format from Djot.
  Add any new labels in native Djot text boxes.
- Reuse one prepared asset when slides differ only in display size. Save separate crops when
  they help students inspect different details.
- Choose resolution for the largest intended slide placement. Keep small originals at their
  native resolution and avoid repeated lossy encoding.
- Keep the source and rights record with the deck notes. Use descriptive alt text and show
  required credits on the slide. Remove private location metadata from distributed images while
  preserving their orientation and color.

## Trimming and background removal

Work on a copy in `_temp/`. Trim empty borders when the crop preserves the subject and meaningful
spacing. When a transparent background helps, choose the script that suits the image.

- `rmimgbg1.sh` uses ImageMagick to flood-fill nearly uniform backgrounds from all four corners
  with 4% fuzz. It trims the result and writes `<stem>-trans.webp` beside the input.
- `rmimgbg2.sh` uses `rembg` with Core ML and CPU providers for backgrounds with shadows,
  gradients, or detail. It streams a PNG cutout to ImageMagick for trimming and writes
  `<stem>-rmimgbg.webp` beside the input.

```bash
mogrify -trim +repage _temp/bordered_image.webp
"$HOME/nsh/junk-drawer/rmimgbg1.sh" _temp/flat_background.png
"$HOME/nsh/junk-drawer/rmimgbg2.sh" _temp/varied_background.jpg
```

Both scripts save transparent WebP at quality 95. Use them on instructor-owned assets.

## Animated images

Name instructor-owned animated WebP sources with the `.animated.webp` suffix. If Impress needs a
GIF fallback, reference the matching `.animated.gif` path in Djot and leave that GIF file absent.
The build finds the sibling animated WebP and encodes a GIF into the ODP. This fallback uses one
image link. Partial transparency in the GIF fallback is rendered over white; fully transparent
pixels remain clear, so partially transparent edges can show a white matte on colored slides. A
direct WebP link embeds the WebP. PDF export is static. For PDF conversion, the
build stages a copy of the ODP and replaces each animated WebP with its opening frame. The
authored ODP keeps its animation, and a GIF fallback also appears as a still in PDF. Playback
support varies by viewer.

## Review motion

- Choose a still or paired highlights when students need to compare endpoints, or when the static
  PDF must carry the full message. Use motion when a transition or rate comparison helps explain
  the task.
- Make the opening frame legible at slide size. Hold useful states long enough to read them, then
  review sampled frames through the transition, the snap, and the ending frame. Check that bonds,
  labels, and other essential marks remain clear throughout.
- Compare WebP in the intended browser, GIF in the intended Impress setup, and MP4 when a video
  player is part of delivery. Inspect the actual delivery conditions because playback support and
  rendering can differ.
- Keep WebP-only review copies outside deck asset folders. The four biochemistry examples are in
  `output/biochem_animated_webp/`. Their animation purposes,
  limits, and source links are in [ANIMATION_GALLERY.md](../ANIMATION_GALLERY.md).

Aim to keep animations comfortably below the 50 MiB warning. This is a practical animation-size
advisory, separate from the 1 MiB goal for PDFs. The optional GroEL viewing aid demonstrates a
smaller file while preserving its turn. It uses 500 640 x 640 viewpoints held for 40 ms each. The
animation plays over 20 seconds at quality 82 and totals 21.85 MiB. Compare source views at the
intended projection size before choosing quality or dimensions. Keep the scene and source frames so the animation can be
recreated. Do not zip the WebP or shorten its duration to make the file appear smaller. See the
[GroEL workflow](BIOCHEMISTRY_IMAGE_TOOLS.md#protein-motion-aids) and
[Lecture 03 notes](../../biochem/LECT03/djot/SLIDE_DEVELOPMENT_NOTES.md). The course copy remains
separate from the lecture slide. SVG originals also remain intact when export creates a WebP for a
large or gradient-heavy figure. See [USAGE.md](../USAGE.md) for the current thresholds and export
settings.

## Review on the slide

Compare the edited image with its original. Check that fine edges, labels, arrows, legends, and
scale bars survive. Copy the reviewed asset into the deck's asset directory and reference it in
Djot. Check the exported PDF at the intended display size, with particular attention to how
transparent edges look on the slide background.
