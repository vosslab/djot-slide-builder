# BIOL 301 Spring 2027 Base Set Review

## Inventory and build

- 63 lecture sources and 26 announcement skeletons (`LECT01`–`LECT26`): 89 Djot sources total. Import reports are preserved.
- Lecture content: 3,175 slides, 3,169 visible and 6 hidden; 1,208 actual `@replaceme` flags.
- Announcement skeletons: 9 prompts each; 494 compiled slides.
- Full ODP XML review: all 89 ODPs built. The 170 interaction pages (113 multiple-choice and 57 explicit reveals) have 170 click steps, including 1 hidden page. All active prompt clicks have zero banners.
- Native lint: 89 sources, 3,669 slides, and 2,085 images. The restored proof pair was generated with `--format all`: [PDF](../output/pdf/spring_2027_biol301_restored.pdf) and [editable ODP](../output/odp/spring_2027_biol301_restored.odp). These are review artifacts.
- Rebuilt 15 lecture PDFs; all are flat. Five exceed the 1 MiB goal: 02b, 11b, 11c, and 20b are static; 18b is the animated original.

## Course schedule and exam evidence

The announcement agendas identify BIOL 301-20A in SCH 612: Tuesday meetings run 11:00–11:50 a.m.; Thursday meetings run 9:30–10:45 a.m. and 11:00–11:50 a.m. Skeleton agendas provide the dates and meeting details.

The Spring 2024 source announcements place exams between LECT09/10 and LECT16/17. The first exam card in `old/Current-Unit_1-Spring_2024/lect09a-2024_announcements 2.odp` opens Thu Feb 15. The second card in `old/Current-Unit_2-Spring_2024/lect16a-2024_announcements.odp` explicitly opens Thu Mar 21, between the dated LECT16 and LECT17 title slides, though its heading and finish date retain February text. The inferred working schedule places exams on Thu Feb 18 and Thu Mar 25, for instructor confirmation; each replaces the longer Thursday lecture and has no announcement deck or lecture number. The skeletons list Spring Break as Mar 1–7. Room and meeting times are the instructor-provided fixed details. LECT26 asks for the official final-exam date and time during finals week beginning Tue May 4.

## Content and validation

Earlier fixes regrouped seven dense slides into native panels: BIOL04D38, 40; BIOL05D15, 16; and BIOL11C83–85. Recovery flags were cleared on those seven plus BIOL12B4 and BIOL18B42, for nine cleared flags across five decks. BIOL12B4 remains hidden in the lecture and appears only in the proof. BIOL26B15's apparent multiple-choice structure was corrected to one panel with citation; its flag remains. Historical reports are unchanged.

Folder capacity diagnostics covered all 26 folders; each command returned status 1. There are 576 concerns: 416 mixed-readability, 8 mixed-flow, and 152 paragraph/list.

A 19.5 pt contact paragraph was reported once per folder; there were no direct skeleton warnings. The two matched ΔG prediction diagrams on biochemistry 05C slides 28–29 use the existing `svg-creative-tools` recipe and sit outside the historical artwork maps covering 338 placements. The image assessment remains at 2,009 placements and 1,557 distinct images; see the [05C notes](../biochem/LECT05/djot/SLIDE_DEVELOPMENT_NOTES.md). `LECT18B` was imported from the shared `../00COMMON/common_lecture-dna_structure_story.odp`, located in the sibling `00COMMON` directory. Old course symlinks remain broken and untouched. The 109-frame GIF is present in the live ODP. Historical reports were not rewritten.

## Remaining review

Review the 1,208 open flags and six hidden content slides in context, and inspect the proof pair before classroom use. Exam dates and final-exam details remain working schedule items or prompts in the base set.
