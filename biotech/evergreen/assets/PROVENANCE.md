# Biotechnology recurring images

Images remain local and ignored by Git. They are embedded in the generated ODP/PDF.
Text, captions, meeting details, and hyperlinks remain native Djot.

## Original Zoom graphics

Recovered without image edits from `biotech/LECT11/old/lect11a-2025_announcements.odp`:

| Asset | Authored Slide | ODP Member |
| --- | ---: | --- |
| `zoom_name_badge.png` | 26 | `Pictures/1000000100000263000002AA6C7C9AE0.png` |
| `zoom_rename_participants.png` | 26 | `Pictures/100000010000013F000000F10EEDA545.png` |
| `zoom_profile_menu.png` | 27 | `Pictures/10000001000002FF000003185123ADAA.png` |

The badge is the original stock illustration, including its watermark. The other two images
are the original annotated interface captures. Native procedure text was checked against
[Zoom's display-name instructions](https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0061891)
on November 12, 2026. Historical interface images are not a claim that every current app looks
identical. Exact member hashes are recorded in `_temp/biotech_lect11/refinements/zoom_images.json`.

`zoom_logo.png` is an unchanged copy of the existing Zoom wordmark at
`genetics/LECT04/djot/assets/lect04a-2026_announcements/zoom_biotech.png`.

## Optional textbook cover

`biotechnology_textbook_cover.jpg` was downloaded November 12, 2026 from the instructor-supplied
[CloudFront image](https://d16jkos453if22.cloudfront.net/9780443184840.jpg).
It is the third-edition cover of *Biotechnology: The Technological Applications of Genetics
and Genomics*, ISBN 9780443184840, credited on the cover to David P. Clark, Nanette J. Pazdernik,
Michelle R. McGehee, and Bethany A. Rader. The original JPEG is 391 x 500 pixels, used proportionally.

SHA-256: `3b14ed078de99c8573a6e77daf9d772cda82d7efb7d5496e34e80a030e901adb`.
Both supplied image URLs returned valid cover images. The CloudFront original is the delivered asset.

For figure replacements, see [image replacement checklist](../../../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md).
