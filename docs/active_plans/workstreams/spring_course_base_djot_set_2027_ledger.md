# Spring 2027 Course Base Djot Set - Ledger

Plan: [Spring 2027 course base Djot set](../active/spring_course_base_djot_set_2027.md)

## Workstreams

| Work | Owner | Status | Evidence |
| --- | --- | --- | --- |
| BIOL 301 base | Manager with course-lane agents | Complete | 63/63 lecture imports and 26 dated skeletons; [course review](../../../biol301/SPRING_2027_BASE_REVIEW.md). |
| Biochemistry base | Manager with course-lane agents | Complete | 49/49 lecture imports and 12 dated skeletons; [course review](../../../biochem/SPRING_2027_BASE_REVIEW.md). |
| Independent course reviews | Fresh course reviewers | Complete | Both course reviews record independent schedule and numbering checks. |
| Integration and rendered inspection | Manager | Complete | Manager integrated final changes, ran final lint/capacity/build work, and inspected the rendered evidence described below. No independent integration review is claimed. |

## Decisions and evidence

- Use `Current-Unit` source folders: BIOL 301 Spring 2024 and Biochemistry Spring 2026. Keep all ODP sources unchanged. Exclude announcements, syllabus, writing assignments, OpenStax, and older unit folders according to the plan's scope.
- Populate scheduled meetings from the provided calendar and preserve all four agenda patterns: BIOL 301-20A, SCH 612, Tuesday 11:00–11:50 a.m.; BIOL 301-20A, SCH 612, Thursday 9:30–10:45 a.m. and 11:00–11:50 a.m.; BCHM 355-20 and BCHM 455-20, SCH 612, Thursday 2:00–4:30 p.m. There are 26 BIOL and 12 Biochemistry skeletons.
- Retain inferred exam placement as tentative. BIOL's Spring 2024 cards place exams between LECT09/10 and LECT16/17; the second card explicitly opens Thu Mar 21 despite stale February heading/finish text. Estimated 2027 dates are Thu Feb 18 and Thu Mar 25. Biochemistry's Spring 2026 cards place exams between LECT04/05 and LECT08/09; estimated 2027 full exam weeks contain Thu Feb 18 and Thu Apr 1. Finals-week date/time remains a fill-in. Exam dates require instructor confirmation; exam days/weeks have no lecture decks or numbers.
- Each skeleton retains its meeting date and fill-in prompts. Exam details and final exam date/time remain prompts. Calendar content, optional notes and times, and slide-by-slide classroom conversion remain fill-ins or out of scope.
- Imported source and review markers remain visible as authored. Recovery cleared nine BIOL flags: 04D pages 38 and 40, 05D pages 15 and 16, 11C pages 83–85, 12B page 4 (still hidden), and 18B page 42. Six Biochemistry flags were cleared on 01B pages 9 and 10, 02E page 19, 09C page 42, and 10D pages 23 and 24. Historical import reports and earlier flag records remain intact.
- BIOL 26B15 had first produced a misleading “Multiple Choice” traceback. The actual repair corrected the apparent multiple-choice layout to one panel with citation, resolving the error; the source flag remains. Do not treat the earlier traceback as a remaining blocker.
- Final native specification check: `s27_spec_all`. Quality check: `s27_proof_qa` text. Manager's independent rendered inspections: `s27_render_bchm` and `s27_render_biol`. The BIOL render review initially flagged seven absent figures on 05d15; manager resolved this by viewing the individual proof, rebuilding the live PDF p15 (four figures top, three bottom), and counting all seven named ODP placements. The review verified 11c/83 is intentionally untitled. These are manager checks, not an independent integration review.
- All nine PDFs are static. Six companion ODPs have no animation; 04D has four frames, and 18B and 09C each have 109 frames. BIOL18B and BCHM09C trace to broken `00COMMON` source links. All but one of the six static-deck PDFs meet the 1 MiB comparison goal (1,048,576 bytes); the static BIOL 11C glycolysis PDF is 1,184,341 bytes. The animated DNA ODPs also have PDFs above the goal: BCHM09C is 1,064,150 bytes and BIOL18B is 1,099,511 bytes. Classroom use still needs instructor review of open flags, hidden slides, tentative exam dates, and output.

## Final verification

The manager ran these final lint commands across both course trees:

```sh
source source_me.sh && python3 deck_tools.py lint --require-native --native-executable "$PWD/_temp/art_jotdown/bin/jotdown" biol301/LECT??/djot/*.djot
source source_me.sh && python3 deck_tools.py lint --require-native --native-executable "$PWD/_temp/art_jotdown/bin/jotdown" biochem/LECT??/djot/*.djot
```

Both passed. Combined total: 150 Djot sources, 6,351 slides, 4,059 images (no trials included).
All `deck_tools.py` invocations were run with elevated sandbox execution.

Capacity commands:

```sh
source source_me.sh && for folder in biol301/LECT??/djot biochem/LECT??/djot; do python3 deck_tools.py capacity "$folder"; done
```

All 38 lecture folders ran and each capacity invocation returned diagnostic exit code 1. BIOL reported 448 mixed-content, 156 paragraph/list, and 3 geometry diagnostics. Biochemistry reported 166 mixed-content, 122 paragraph/list, 1 geometry, and 3 table diagnostics. The 19.5 pt contact paragraph was reported once per folder; there were no direct skeleton warnings. These capacity diagnostics remain for review and are not lint failures.

The manager ran these serial loops with elevated execution for LibreOffice-capable builds; the five BIOL and four Biochemistry outputs total nine restored decks:

```sh
source source_me.sh && for presentation in biol301/LECT04/djot/lect04d-lipid.djot biol301/LECT05/djot/lect05d-chap5_summary.djot biol301/LECT11/djot/lect11c-glycolysis.djot biol301/LECT12/djot/lect12b-respiration.djot biol301/LECT18/djot/lect18b-common_lecture-dna_structure_story.djot; do python3 deck_tools.py build "$presentation" --format all || exit 1; done
source source_me.sh && for presentation in biochem/LECT01/djot/lect01b-ch1-biochem_life.djot biochem/LECT02/djot/lect02e-ch3-amino_acids.djot biochem/LECT10/djot/lect10d-lipids_3-steroids.djot biochem/LECT09/djot/lect09c-common_lecture-dna_structure_story.djot; do python3 deck_tools.py build "$presentation" --format all || exit 1; done
```

The outputs are review artifacts, not classroom-ready claims. The course reviews link the restored PDFs and editable proofs.

## Acceptance disposition

Acceptance criteria 1–3 are met for source coverage, preserved ODPs/reports, and dated fill-in skeletons. Criterion 4 is met as a run-and-report requirement; capacity diagnostics remain recorded and require contextual review. Criterion 5 is met by this ledger. Classroom-topic mapping, slide-by-slide classroom conversion, remaining review flags, hidden-slide review, and instructor confirmation of inferred exam dates/final details remain open by design.
