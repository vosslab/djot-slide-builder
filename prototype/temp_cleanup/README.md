# Temporary-file rescue and cleanup record

Audit date: November 16, 2026. **Historical snapshot:** rescue was complete and the original
`_temp/` was still intact at that time. This record preserves the November findings and proposal;
it does not describe the current `_temp/` tree.

November 16 recommendation (historical): retain the small collection below and remove the entire
original `_temp/` folder. Its approximately 1.2 GB was mostly review renders, repeated working
copies, extracted images, caches, and test fixtures. You do not need to sort 11,000 loose files
manually.

## Start here

- [Browse 12 recovered SVG samples](svg_gallery.html), or
  [view their one-page preview](svg_gallery.webp). Open any sample to edit the original SVG.
  S01-S06 are small demos/specimen sheets; S07-S12 show earlier chromosome styles. They are
  unapproved prototypes and historical drafts, not exemplars.
- Local `../../LOCAL_ONLY/temp_source_history_2026_11_16.zip` source-history archive: roughly 25 MB,
  containing one verified copy of 1,496 scratch-only source files, including **all 401 unique
  scratch-only SVG variants**, plus four downloaded reference PDFs. This preserves the long tail
  without leaving another loose-file tree. The archive stays in the existing ignored
  `LOCAL_ONLY/` directory because historical sources can contain protected artwork.
- The Biotechnology Set 6 drawing generator was recovered from scratch and now lives beside the
  ten SVGs it generates. See the
  [regeneration instructions](../../biotech/LECT11/djot/assets/set6_drawings/PROVENANCE.md).
  The original script is also inside the archive.
- [Small evidence folder](evidence/): final chromosome acceptance/integration/grouping receipts,
  protected-input notes, and Biotechnology validation/recovery receipts.

## Recovered PDF snapshots

Both `output/pdf/` and `output/odp/` were empty at audit time. These three dated PDF backups were
still in scratch, so they were preserved separately. They are snapshots, not a claim that the
present source still produces identical exports.

| Saved PDF | Pages |
| --- | ---: |
| Local `recovered_exports/lect11a-2026_biotech_announcements.pdf` | 41 |
| Local `recovered_exports/lect11b-2026_group_project.pdf` | 28 |
| Local `recovered_exports/lect11c-set_6_regulation_of_biotechnology.pdf` | 308 |

The current chromosome review exports are `output/odp/chromosome_review.odp` and
`output/pdf/chromosome_review.pdf` at the repository root.

## What can go

| Material in `_temp/` | Finding and recommendation |
| --- | --- |
| Finished SVG copies | 1,477 scratch SVG files exactly match files already elsewhere in the repository. Keep their existing canonical locations. |
| Annual-source image extraction | All 519 extracted Biotechnology images, totaling 218 MB, exactly match members of original ODP/PPTX files already in the repository. Delete the extraction cache. |
| Earlier chromosome variants | The 401 scratch-only SVG contents are preserved in the archive, including rejected and superseded versions. Delete their scattered working copies. |
| Page renders, crops, contact sheets, and old export snapshots | These are derived review material. Keep the selected final receipts and recovered PDFs above; discard the bulk renders and superseded exports. |
| Test trees, font caches, generated math SVGs, and temporary symlinks | Disposable. Math and font caches are recreated as needed. Remove symlinks as links, without following them. |

Existing maintained samples are in the [SVG toolkit guide](https://github.com/vosslab/svg-creative-tools/blob/main/svg_tools/README.md) and
`docs/slide-specs/illustration_examples/svg_toolkit/`. The temporary curve-placement demo was
already an exact copy of its maintained counterpart; it did not need another rescued copy.

## Verification and limits

- The inventory covers **11,127 regular files** and **900 symlinks**. All regular-file hashes and
  the file set remained unchanged throughout this audit. No original scratch file was deleted.
- Parsed **121 current deck roots and 2,949 image placements**, including course decks,
  exemplars, and the prototype. No included source or placed image resolves into `_temp/`,
  and no image was missing. This is an input check, not a fresh LibreOffice build of all decks.
- Every archived source file was SHA-256 checked after compression; the complete ZIP also passed
  its integrity check. All copied SVG samples and recovered PDFs retain their source bytes.
- The rescued generator passed a real isolated 10-output regeneration comparison.
- No full test suite, live playback, or approval of the rescued art was performed.

Historical reports contain `_temp/...` evidence paths. The archive retains original source paths;
`MANIFEST.csv` inside it and [the full inventory](inventory.csv) map paths to hashes and copies
already elsewhere. [Archive manifest](archive_manifest.csv), [rescue receipt](rescue_receipt.json),
[deck-input check](dependency_check.json), and [original-image check](embedded_source_check.json)
provide the detailed evidence. The original paths are historical provenance after cleanup.

The approximately 1.2 GB removal estimate and approximately 33 MB rescue size above describe the
November 16 proposal only.

## December 23 cleanup and current tree

The actual December 23 work selectively removed 33,101 files and 1,576 symlinks in the older
scratch sweep, then 1,618 files and 80 symlinks in the cache cleanup; see the
scratch cleanup record `_temp/cleanup_dec23/README.md` and cache cleanup and archive checks
`_temp/cleanup_dec23/secondlook/README.md`. The current
`_temp/` still contains live checks and tools, including those cleanup records and
`_temp/recording/refresh_clean/`; the November proposal to remove the entire old tree does not
describe this current tree. For rare recovery of removed source, use the local, ignored archives
in `LOCAL_ONLY/`, not public copies: `LOCAL_ONLY/temp_source_history_2026_12_23.zip` has a
`MANIFEST.csv` with original path, archive member, size, hash, reason, and citing maintained paths;
`LOCAL_ONLY/biol301_source_history_2026_12_23.zip` has a `MANIFEST.csv` with original path,
archive member, and hash. The earlier archive, `LOCAL_ONLY/temp_source_history_2026_11_16.zip`,
remains available too.
