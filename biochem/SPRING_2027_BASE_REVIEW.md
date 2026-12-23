# Biochemistry Spring 2027 Base Set Review

## Inventory and build

- 49 lecture sources and 12 announcement skeletons (`LECT01`-`LECT12`): 61 Djot sources total. Import reports are preserved.
- Lecture content: 2,454 slides, 2,434 visible and 20 hidden; 730 content `@replaceme` flags. The 12 announcement skeletons contain 108 prompts (9 each); 228 compiled slides.
- All 61 source covers are dated and selectable in the whole-course export, including BCHM 04D.
- Full ODP XML review: all 61 ODPs built. The 101 interaction pages (26 multiple-choice and 75 explicit reveals) have 104 click steps, including 1 hidden page. All active prompt clicks have zero banners.
- Native lint and paired course export: 61 sources, 2,682 slides, 2,662 visible PDF pages, and 2,009 images. Each source has a flat PDF and editable ODP. The restored proof pair was generated with `--format all`: `../output/pdf/spring_2027_biochem_restored.pdf` and `../output/odp/spring_2027_biochem_restored.odp`. These are review artifacts.
- Of the 61 course PDFs, 50 are at or under 1 MiB and 11 exceed it: 03c, 04c, 07c, 08b, 09c, 09d, 11b, 11c, 12b, 12c, and 12d. 08b and 09c are animated originals.

## Course schedule and exam evidence

Announcement agendas identify BCHM 355-20 and BCHM 455-20 in SCH 612, Thursdays 2:00-4:30 p.m. Skeleton agendas provide the dates and meeting details.

The Spring 2026 source announcements place exams between LECT04/05 and LECT08/09. The inferred Spring 2027 working schedule places exams on Thu Feb 18 and Thu Apr 1, for instructor confirmation; each exam occupies a full week without a lecture deck or lecture number. The skeletons list Spring Break as Mar 1-7, 2027. Room and meeting times are the instructor-provided fixed details. LECT12 asks for the official final-exam date and time during finals week beginning Tue May 4.

## Content and validation

Earlier fixes regrouped five dense slides into native panels: BCHM01B9, 10; BCHM02E19; and BCHM10D23, 24. Recovery flags were cleared on those five plus BCHM09C42, for six cleared flags across four decks. BCHM10D26's equation bitmap was replaced by native math; the original bitmap is retained. Historical reports are unchanged. The two matched &Delta;G prediction diagrams on 05C slides 28-29 use the existing `svg-creative-tools` recipe and remain outside the historical artwork maps covering 338 placements. The current image assessment covers 2,009 placements and 1,558 distinct images; historical artwork maps remain untouched. See the [05C notes](LECT05/djot/SLIDE_DEVELOPMENT_NOTES.md). Artwork renewal details: [workstream](../docs/active_plans/workstreams/biochem_artwork_renewal.md), `../output/biochem_image_assessment.html`, and [image replacement checklist](../docs/slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md).

The 05D slide 6 transition-state answer is restored, and reaction-barrier definitions are consistent on 05B slide 66, 05D slides 6 and 14, and 06xxx slide 3.

Folder capacity diagnostics covered all 12 folders; each command returned status 1. There are 256 concerns: 144 mixed-readability, 1 mixed-flow, 108 paragraph/list, and 3 table.

A 19.5 pt contact paragraph was reported once per folder; there were no direct skeleton warnings. The standalone [LECT04 gel activity](LECT04/gel_activity.md) extends the two-dimensional gel and protein-spot work on LECT04C pp. 38 and 98-99; its six-spot exercise is adapted from Neil R. Voss's Biology Problems under CC BY 4.0. The [LECT05 kinetics activity](LECT05/kinetics_activity.md) is also linked here. `LECT09C` was imported from the shared `../00COMMON/common_lecture-dna_structure_story.odp`, located in the sibling `00COMMON` directory. Old course symlinks remain broken and untouched. The 109-frame GIF is present in the live ODP. Historical reports were not rewritten.

## Remaining review

Review the 730 content flags, 108 announcement prompts, and 20 hidden content slides in context, and inspect the proof pair before classroom use. Exam dates and final-exam details remain working schedule items or prompts in the base set.
