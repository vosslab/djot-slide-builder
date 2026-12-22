# Spring 2027 Course Base Djot Set - Ledger

Plan: [Spring 2027 course base Djot set](../active/spring_course_base_djot_set_2027.md)

## Workstreams

| Work | Owner | Status | Evidence |
| --- | --- | --- | --- |
| BIOL 301 base | Manager; Luna 6 skeleton and evidence agents | Skeletons complete; 58/63 imports; 5 source blockers documented | 26 lecture skeletons date and number regular meetings around two exam Thursdays. |
| Biochemistry base | Manager; Luna 6 skeleton and evidence agents | Skeletons complete; 45/49 imports; 4 source blockers documented | 12 lecture skeletons date and number regular meetings around two exam weeks. |
| Independent course review | Fresh Luna 6 reviewer for each course | Complete | Both reviewers found no schedule or numbering mismatch. Manager checked the BIOL source cards directly and recorded the stale February text on the second exam card. |
| Integration review | Manager after course reviews | Complete | Counts, exam gaps, themes, report totals and both lint outputs reconcile. |

## Decisions and evidence

| ID | Decision |
| --- | --- |
| D1 | Use the current source folders: BIOL 301 Spring 2024 and Biochemistry Spring 2026. Preserve original ODPs. |
| D2 | Use the 2027 dates from `LOCAL_ONLY/University_Important_Dates_Spring_2027-Spring_2027.csv`; skip Spring Break (Mar 1-7). BIOL meets Tue/Thu; Biochemistry meets Thu. |
| D3 | Use the `genetics` theme for BIOL 301 and `biochemistry` for Biochemistry. |
| D4 | Exam days have no lecture announcement or lecture number. BIOL 301's 2024 announcements show exams between LECT09/10 and LECT16/17; the LECT16 exam card has stale February heading/end-date text but explicitly says it opens Thu Mar 21. The 2027 planning slots are Thu Feb 18 and Thu Mar 25. Biochemistry's 2026 announcements show exams between LECT04/05 and LECT08/09; the 2027 planning slots are full weeks containing Thu Feb 18 and Thu Apr 1. These 2027 placements are estimates for instructor confirmation. The final exam is during finals week beginning Tue May 4 and has no lecture number. |
| D5 | Importer blockers remain visible: BIOL 301 imported 58/63; four sources exceed the one-panel six-image limit and one source is a broken symlink. Biochemistry imported 45/49; three sources exceed the same limit and one source is a broken symlink. Do not split or rewrite source slides; leave these exceptions documented. |
| D6 | Use native repository import, lint, and capacity tools only. No LibreOffice export/build was run. Any LibreOffice-capable or `soffice` command requires `sandbox_permissions="require_escalated"`. |

## Verification status

- BIOL 301 lint: passed, 84 Djot sources, 3,405 slides, 1,867 images. Native Djot validation was not run.
- Biochemistry lint: passed, 57 Djot sources, 2,450 slides, 1,799 images. Native Djot validation was not run.
- Import coverage is incomplete: 5 of 63 BIOL 301 and 4 of 49 Biochemistry source decks remain blocked, so plan acceptance criterion 1 is not met. The nine cases are listed in the course review notes.
- Capacity: all 26 BIOL lecture folders report existing importer/readability or small-text concerns. Biochemistry capacity is blocked by the missing local `biochemistry.discord` course-link value. No private URL was added.
- No pytest run. No PDF or ODP build/export. Course topic mapping and slide-by-slide visual review remain open.
