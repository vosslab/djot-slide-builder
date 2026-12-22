# Fall 2027 Course Base Djot Set - Execution Ledger

Plan: [fall_course_base_djot_set_2027.md](../active/fall_course_base_djot_set_2027.md)
Authorization: user's explicit request to create base Djot lecture sets for `biol301/` and
`biochem/`, use Luna 6 subagents, and add announcement skeletons.

## Tasks

| ID | Owner | Model | Scope | Status | Dependencies | Verification / evidence | Review |
| --- | --- | --- | --- | --- | --- | --- | --- |
| B301 | `/root/biol301_base` | `gpt-6-luna` | Import 63 BIOL 301 Current-Unit lecture decks and create 26 announcement skeletons; own `biol301/LECT*/` and course review note | Dispatched | Plan | Pending | Fresh spec, then fresh quality reviewer |
| BCHM | `/root/biochem_base` | `gpt-6-luna` | Import 49 Biochemistry Current-Unit lecture decks and create 12 announcement skeletons; own `biochem/LECT*/` and course review note | Dispatched | Plan | Pending | Fresh spec, then fresh quality reviewer |
| INT | Manager | `gpt-6-luna` reviewer | Review combined course outputs, evidence, and complete plan coverage | Pending | B301 and BCHM task acceptance | Pending | Fresh integration review |

## Decisions

| ID | Answer and rationale | Affected tasks | Next action |
| --- | --- | --- | --- |
| D1 | Use the latest folders explicitly called `Current-Unit` in each course. Repository inventory shows BIOL 301 Spring 2024 and Biochemistry Spring 2026. Exclude dated announcements and assignment decks from imports; include date-free weekly announcement skeletons. The user confirmed skeleton announcements. | B301, BCHM, INT | Owners apply this source boundary and report any conflicting source evidence. |
| D2 | Keep outputs as a base. Do not infer Fall 2027 dates or fill course-specific weekly content without the schedule. Preserve importer review markers and record that the slide-by-slide conversion checklist remains open. | B301, BCHM, INT | Owners use dated-free placeholders and report evidence. |
| D3 | Use blue `genetics` default for BIOL 301 because no separate BIOL 301 theme exists in the slide theme set; use explicit `biochemistry` for Biochemistry. | B301, BCHM, INT | Owners apply and verify course theme. |

## Decision propagation

| Task | Updated brief and resulting constraint | Restated interpretation | Application and verification evidence | Pending next-action owner |
| --- | --- | --- | --- | --- |
| B301 | `biol301/` brief: D1-D3; latest Current-Unit Spring 2024 content only, 26 weekly announcement skeletons including Lecture 01, no dated fall details, default blue theme. | Pending | Pending | Fresh Luna 6 implementer |
| BCHM | `biochem/` brief: D1-D3; latest Current-Unit Spring 2026 content only, 12 weekly announcement skeletons, no dated fall details, Biochemistry theme. | Pending | Pending | Fresh Luna 6 implementer |
| INT | Integration brief: accept only the two isolated outputs that passed their own reports and reviews; preserve all recorded limits. | Pending | Pending | Manager after task reviews |

## Questions and blockers

None open. Agents should challenge this source selection if repository evidence identifies a more
recent current lecture sequence or if a source deck conflicts with the boundaries above. The manager
will resolve evidence-backed questions and update affected briefs before dependent work continues.
