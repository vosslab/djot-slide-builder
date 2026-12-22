# Fall 2027 Course Base Djot Set - Execution Ledger

Plan: [Spring 2027 course base Djot set](../active/fall_course_base_djot_set_2027.md)
Authorization: user's explicit request to create base Djot lecture sets for `biol301/` and
`biochem/`, use Luna 6 subagents, add announcement skeletons, and the user's correction that the
target is Spring 2027.

## Tasks

| ID | Owner | Model | Scope | Status | Dependencies | Verification / evidence | Review |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B301 | `/root/biol301_finish` | `gpt-6-luna` | Finish 63 BIOL 301 Current-Unit lecture imports, repair/create 28 dated announcement skeletons, and write course review note; own `biol301/LECT*/` and course review note | In progress | D4-D6 | Partial outputs present; original worker handed off 58 imports, 26 invalid skeletons, and 5 import failures | Fresh spec, then fresh quality reviewer |
| BCHM | `/root/biochem_remainder` | `gpt-6-luna` | Finish 49 Biochemistry Current-Unit imports and create 14 dated announcement skeletons; own `biochem/LECT*/` and course review note | In progress | D4-D6 | Original worker verified 49 inputs and identified first import failure; new worker to complete independent outputs | Fresh spec, then fresh quality reviewer |
| IMP | `/root/import_diagnosis` | `gpt-6-luna` | Read-only diagnosis of importer failures; recommend source-faithful single-slide representation | In progress | D4 | Native reader probe found 7 images on BIOL pages 38/40 and 11 images on Biochemistry pages 9/10 | Manager decides next action |
| INT | Manager | `gpt-6-luna` reviewer | Review combined course outputs, evidence, and complete plan coverage | Pending | B301 and BCHM task acceptance | Pending | Fresh integration review |

## Decisions

| ID | Answer and rationale | Affected tasks | Next action |
| --- | --- | --- | --- |
| D1 | Use the latest folders explicitly called `Current-Unit` in each course. Repository inventory shows BIOL 301 Spring 2024 and Biochemistry Spring 2026. Exclude dated announcements and assignment decks from imports; include date-free weekly announcement skeletons. The user confirmed skeleton announcements. | B301, BCHM, INT | Owners apply this source boundary and report any conflicting source evidence. |
| D2 | Keep outputs as a base. Do not infer Fall 2027 dates or fill course-specific weekly content without the schedule. Preserve importer review markers and record that the slide-by-slide conversion checklist remains open. | B301, BCHM, INT | Owners use dated-free placeholders and report evidence. |
| D3 | Use blue `genetics` default for BIOL 301 because no separate BIOL 301 theme exists in the slide theme set; use explicit `biochemistry` for Biochemistry. | B301, BCHM, INT | Owners apply and verify course theme. |
| D4 | When an ODP fails the importer, continue every independent source and the announcement work. Record exact source and error; do not split or rewrite a slide. The manager owns investigation and any source-faithful remedy. | B301, BCHM, IMP, INT | Owners continue unaffected work; IMP diagnoses current failures. |
| D5 | Keep LibreOffice and PDF/export work paused. Current source imports and lint/capacity commands do not invoke LibreOffice. The manager checked processes with escalation: no `soffice` process was active; a LibreOffice QuickLook thumbnail helper was present. | B301, BCHM, IMP, INT | Owners use only native import/lint/capacity steps; manager routes any LibreOffice-capable command through escalation if later needed. |
| D6 | Spring 2027 replaces Fall 2027. Use the user-provided academic calendar and class meeting details: BIOL 301 meets Tuesday/Thursday, January 19-April 29, skipping March 1-7 (28 meetings); Biochemistry meets Thursdays, January 21-April 29, skipping March 1-7 (14 meetings). Put those dates on announcement skeletons; keep weekly course content as prompts. | B301, BCHM, INT | Owners map meeting number to date sequentially and report schedule exceptions. |

## Decision propagation

| Task | Updated brief and resulting constraint | Restated interpretation | Application and verification evidence | Pending next-action owner |
| --- | --- | --- | --- | --- |
| B301 | `biol301/` brief: D1-D3 and D6; latest Current-Unit Spring 2024 content only, 28 scheduled meeting skeletons including two after lecture-content sources end, dates mapped from Jan 19 and skipping Spring Break, default blue theme. | Pending | Pending | Fresh Luna 6 implementer |
| BCHM | `biochem/` brief: D1-D3 and D6; latest Current-Unit Spring 2026 content only, 14 Thursday skeletons including two after lecture-content sources end, dates mapped from Jan 21 and skipping Spring Break, Biochemistry theme. | Pending | Pending | Fresh Luna 6 implementer |
| INT | Integration brief: accept only the two isolated outputs that passed their own reports and reviews; preserve all recorded limits. | Pending | Pending | Manager after task reviews |
| B301 | Updated finish brief: D4-D5; preserve valid imported files, repair only invalid skeleton structure, continue other independent imports, and report all five failed source paths without splitting. | Pending | Pending | Fresh replacement implementer |
| BCHM | Updated remainder brief: D4-D5; import the 48 sources other than `lect01b-ch1-biochem_life.odp`, create all 12 skeletons, and report failures without splitting. | Pending | Pending | Fresh replacement implementer |
| IMP | Read-only investigation brief: D4-D5; inspect source geometry/content for all current over-six-image failures, determine whether existing supported layouts can preserve each source slide without splitting or compositing. | Pending | Pending | Fresh Luna 6 investigator |
| B301 | Updated finish brief: D4-D6; keep course imports and skeletons independently progressing, use Spring 2027 dates in all 28 meeting skeletons, repair syntax, and report any importer failures. | Pending | Pending | Fresh replacement implementer |
| BCHM | Updated remainder brief: D4-D6; import all independent sources, use Spring 2027 dates in 14 Thursday skeletons, and report any importer failures. | Pending | Pending | Fresh replacement implementer |

## Questions and blockers

None open. Agents should challenge this source selection if repository evidence identifies a more
recent current lecture sequence or if a source deck conflicts with the boundaries above. The manager
will resolve evidence-backed questions and update affected briefs before dependent work continues.
