# Raster image guide

The instructor prefers to use slide space for details students need to see. Trim wasted white
space around the subject so it can appear larger. Keep the spacing that helps students read
labels or compare images.

Use this guide for photos and other raster assets placed in slides. For editable vector artwork,
see [SVG_DIAGRAMS.md](SVG_DIAGRAMS.md).

## Source and resolution

- Prepare each image from the best authorized original and keep that original recoverable.
  Preserve the proportions, orientation, color, and details students need to see.
- Reserve WebP for instructor-owned images. Keep all PNG files and all third-party assets local
  and ignored by Git. Reference third-party JPEG or PNG files in their original format from
  Djot so local builds can read them directly.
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

Name instructor-owned animated WebP sources with the `.animated.webp` suffix. To include an Impress
fallback, place two consecutive slides with image links such as `assets/motion.animated.webp`
and `assets/motion.animated.gif`. When the GIF is absent, the build detects the matching animated
WebP and encodes the GIF directly into the ODP. PDF export is static. For PDF conversion, the
build stages a copy of the ODP and replaces each animated WebP in that copy with a still of its
opening frame. The authored ODP keeps its animations. A GIF fallback continues to show its
opening frame in the PDF. Playback support for animated assets varies by viewer.

## Review on the slide

Compare the edited image with its original. Check that fine edges, labels, arrows, legends, and
scale bars survive. Copy the reviewed asset into the deck's asset directory and reference it in
Djot. Check the exported PDF at the intended display size, with particular attention to how
transparent edges look on the slide background.
