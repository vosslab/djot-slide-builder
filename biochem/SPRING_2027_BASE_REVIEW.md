# Biochemistry Spring 2027 Base Set Review

## Inventory and build

- 49 lecture sources and 12 announcement skeletons (`LECT01`–`LECT12`): 61 Djot sources total. Import reports are preserved.
- Lecture content: 2,454 slides, 2,434 visible and 20 hidden; 739 actual `@replaceme` flags.
- Announcement skeletons: 9 prompts each; 228 compiled slides.
- Full ODP XML review: all 61 ODPs built. The 98 interaction pages (26 multiple-choice and 72 explicit reveals) have 101 click steps, including 1 hidden page. All active prompt clicks have zero banners.
- Native lint: 61 sources, 2,682 slides, and 2,009 images. The restored proof pair was generated with `--format all`: [PDF](../output/pdf/spring_2027_biochem_restored.pdf) and [editable ODP](../output/odp/spring_2027_biochem_restored.odp). These are review artifacts.
- Rebuilt 27 lecture PDFs; all are flat. Six exceed the 1 MiB goal: 03c, 07c, 09d, and 11c are static; 08b and 09c are animated originals.

## Course schedule and exam evidence

Announcement agendas identify BCHM 355-20 and BCHM 455-20 in SCH 612, Thursdays 2:00–4:30 p.m. Skeleton agendas provide the dates and meeting details.

The Spring 2026 source announcements place exams between LECT04/05 and LECT08/09. The inferred Spring 2027 working schedule places exams on Thu Feb 18 and Thu Apr 1, for instructor confirmation; each exam occupies a full week without a lecture deck or lecture number. The skeletons list Spring Break as Mar 1–7, 2027. Room and meeting times are the instructor-provided fixed details. LECT12 asks for the official final-exam date and time during finals week beginning Tue May 4.

## Content and validation

Earlier fixes regrouped five dense slides into native panels: BCHM01B9, 10; BCHM02E19; and BCHM10D23, 24. Recovery flags were cleared on those five plus BCHM09C42, for six cleared flags across four decks. BCHM10D26's equation bitmap was replaced by native math; the original bitmap is retained. Historical reports are unchanged. The two matched ΔG prediction diagrams on 05C slides 28–29 use the existing `svg-creative-tools` recipe and remain outside the historical artwork maps covering 338 placements. The image assessment remains at 2,009 placements and 1,557 distinct images; see the [05C notes](LECT05/djot/SLIDE_DEVELOPMENT_NOTES.md). Artwork renewal details: [workstream](../docs/active_plans/workstreams/biochem_artwork_renewal.md) and [image assessment](../output/biochem_image_assessment.html).

The 05D slide 6 transition-state answer is restored, and reaction-barrier definitions are consistent on 05B slide 66, 05D slides 6 and 14, and 06xxx slide 3.

Folder capacity diagnostics covered all 12 folders; each command returned status 1. There are 258 concerns: 146 mixed-readability, 1 mixed-flow, 108 paragraph/list, and 3 table.

A 19.5 pt contact paragraph was reported once per folder; there were no direct skeleton warnings. `LECT09C` was imported from the shared `../00COMMON/common_lecture-dna_structure_story.odp`, located in the sibling `00COMMON` directory. Old course symlinks remain broken and untouched. The 109-frame GIF is present in the live ODP. The only undated activity is the [LECT04D gel activity](LECT04/djot/lect04d-youtube-2D_gel.djot); the [LECT05 kinetics activity](LECT05/kinetics_activity.md) is linked here. Historical reports were not rewritten.

## Remaining review

Review the 739 open flags and 20 hidden content slides in context, and inspect the proof pair before classroom use. Exam dates and final-exam details remain working schedule items or prompts in the base set.
