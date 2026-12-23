# Spring 2027 Course Base Djot Set - Ledger

Plan: [Spring 2027 course base Djot set](../active/spring_course_base_djot_set_2027.md)

## Workstreams

| Work | Owner | Status | Evidence |
| --- | --- | --- | --- |
| BIOL 301 base | Manager with course-lane agents | Complete | 63 lecture imports and 26 dated skeletons; [course review](../../../biol301/SPRING_2027_BASE_REVIEW.md). |
| Biochemistry base | Manager with course-lane agents | Complete | 49 lecture imports and 12 dated skeletons; [course review](../../../biochem/SPRING_2027_BASE_REVIEW.md). |
| Independent course reviews | Fresh course reviewers | Complete | The course reviews record schedule, numbering, content, and output checks. |
| Integration and final evidence | Manager, with fresh Luna 6 reviews | Accepted | Manager verified final sources, ODPs, imports, and output. `spring_final_integration_check` accepted. No GUI review is claimed. |

## Decisions and current evidence

- Use the `Current-Unit` lecture sources named in the plan. The provided ODP sources remain preserved. Scope excludes announcements and syllabus source decks, writing assignments, OpenStax, and older unit folders.
- The manager checked the local calendar and all 38 numbered dates, exam exclusions, and instructions in source and ODP. All 112 content decks, including the 04D gel activity, are dated.
- All 112 import reports and hidden-page positions match their decks. Each of the 150 ODPs is preserved. Both course reviews provide the lecture and skeleton inventories, content flags, interaction evidence, PDF checks, and unresolved review context.
- Current native lint covers 150 Djot sources, 6,351 slides, and 4,096 Djot images. It passed for BIOL 301 (89 sources, 3,669 slides, 2,087 images) and Biochemistry (61 sources, 2,682 slides, 2,009 images). The 150 editable ODPs contain 10,253 draw:text-box elements, including 620 notes and 9,633 elements outside notes. The ODP audit counted 4,232 image links: 4,096 Djot images and 136 equation images. All ZIP checks and image links passed.
- The manager checked 271 native interaction pages: 139 multiple-choice and 132 explicit-reveal pages. They contain 274 steps, including two hidden pages, and have no banners.
- The manager built all 150 PDFs and ODPs serially. The ODPs have 6,351 slides; PDFs have 6,325 visible slides (3,663 BIOL 301 and 2,662 Biochemistry). Of the PDFs, 124 are under 1 MiB and 26 exceed it; the larger set comes from 23 static sources and three animated ODP sources. The PDFs are static. See `output/pdf/` and `output/odp/`; the course reviews link restored samples.
- Fresh Luna 6 reviews accepted `spring_activity_final_quality`, `paired_exercises_spec`, `paired_exercises_quality`, `barrier_spec`, `barrier_quality`, `sizing_motion_review`, and `groel_quality_confirmation`. `spring_cross_course_integration` requested clarification of the two reaction trials versus four previews; `trial_mapping` corrected the ledger. `spring_final_integration_check` accepted the integrated result.
- Biochemistry artwork coverage remains 338 mapped placements. Two matched &Delta;G prediction figures on 05C slides 28-29 are additional to those maps. See the [artwork renewal ledger](biochem_artwork_renewal.md) and the shared [image replacement checklist](../../slide-specs/IMAGE_REPLACEMENT_CHECKLIST.md). Optional motion evidence is in the four-file animated WebP review folder `output/biochem_animated_webp/`. The GroEL motion file is 21.85 MiB. The reaction motion trials remain optional teaching material.
- Earlier imported and recovery flags remain visible as authored except for the recorded recoveries. The course reviews report 1,205 BIOL 301 content flags and 730 Biochemistry content flags, plus 342 separate skeleton markers. The current combined content-flag count is 1,935. Open flags, hidden slides, and tentative exam dates remain review context for later classroom use.
- The two matched &Delta;G figures use the existing `svg-creative-tools` recipe. `LECT18B` and `LECT09C` trace to the shared `00COMMON` ODP. The 109-frame GIF is present in each live ODP. Historical reports remain unchanged.

## Schedule evidence

The announcement agendas record BIOL 301-20A in SCH 612 on Tuesday 11:00-11:50 a.m. and Thursday 9:30-10:45 a.m. plus 11:00-11:50 a.m. Biochemistry records BCHM 355-20 and BCHM 455-20 in SCH 612 on Thursday 2:00-4:30 p.m. The manager checked all 38 numbered dates and exam exclusions against the local calendar and verified date and instruction content in source and ODP.

The BIOL 301 source announcements place exams between LECT09/10 and LECT16/17. The working Spring 2027 Thursdays are Feb 18 and Mar 25. Biochemistry's Spring 2026 announcements place exams between LECT04/05 and LECT08/09. The working Spring 2027 exam weeks include Thu Feb 18 and Thu Apr 1. These placements remain tentative. Exam days or weeks have no lecture decks or numbers. Finals-week date and time remain fill-ins.

## Latest verification entry

The manager ran `source source_me.sh && pytest tests/`: 177 failures appeared on the initial 10,250-test run. After fixing 150 cover contracts, ASCII issues, guidance, and links, the unchanged suite passed all 10,250 tests. Fresh Luna 6 agents owned the cover edits, escape restoration, document navigation, and gallery refresh. `spring_lint_scope_review` and `spring_lint_quality` passed; the latter identified the stale counts corrected above. Fresh reviewer `spring_2027_final_integration` accepted the combined cleanup after the manager's clean repeat run of 10,250 tests, with no changes to the checked source files.

The complete checklist was verified in 106 Markdown documents, including the updated changelog, and the image gallery HTML. All 112 import slide counts and hidden positions (6 BIOL 301 and 20 Biochemistry) match. The full serial 150-ODP and 150-PDF build results and output totals are recorded above; earlier nine-deck recovery builds are a historical checkpoint superseded by that full build verification.

## Final verification

Final native lint passed for both course trees. The per-folder capacity commands returned status 1 for all 38 lecture folders because the capacity tool reports findings. BIOL 301 had 575 findings (415 mixed-readability, 8 mixed-flow, 152 paragraph/list). Biochemistry had 256 (144 mixed-readability, 1 mixed-flow, 108 paragraph/list, 3 table). The combined 831 findings include 38 shared 19.5 pt contact-slide alerts; none are directly on announcement skeletons. Per-folder logs are in `_temp/servier/final_capacity_*.log`.

```bash
source source_me.sh && python3 deck_tools.py lint --require-native --native-executable "$PWD/_temp/art_jotdown/bin/jotdown" biol301/LECT??/djot/*.djot
```

```bash
source source_me.sh && python3 deck_tools.py lint --require-native --native-executable "$PWD/_temp/art_jotdown/bin/jotdown" biochem/LECT??/djot/*.djot
```

```bash
source source_me.sh && for folder in biol301/LECT?? biochem/LECT??; do python3 deck_tools.py capacity "$folder/djot"; done
```

The builds completed serially:

```bash
source source_me.sh && python3 deck_tools.py build biochem --format all
```

```bash
source source_me.sh && for folder in biol301/LECT??; do python3 deck_tools.py build "$folder" --format all; done
```

All LibreOffice-capable commands were run serially through repository scripts with `sandbox_permissions="require_escalated"`.

## Acceptance disposition

The source coverage, preserved ODPs and import reports, dated fill-in skeletons, lint, capacity run-and-report, and ledger criteria are met. The final integration review accepted the assembled evidence. The bases retain open content flags and skeleton prompts, and topic mapping and slide-by-slide classroom conversion remain out of scope. The files are reusable bases and review artifacts. They carry no classroom-readiness claim.
