# BIOL 301 content refresh ledger

Plan: instructor-approved Spring 2027 BIOL 301 refresh; execution window 2026-12-23 05:48-15:48 UTC.
Baseline: [Spring 2027 base review](../../../biol301/SPRING_2027_BASE_REVIEW.md).

## Workstreams

| Task | Owner | Status | Dependencies and questions | Verification and evidence |
| --- | --- | --- | --- | --- |
| Baseline snapshot | Fresh course_snapshot agent | Complete | First; capture existing inventory before edits. | `_temp/biol301_refresh/before_native.log`: 89 sources, 3,669 slides, 2,087 images. `_temp/biol301_refresh/before_LECT01_capacity.log` through `before_LECT26_capacity.log`: 549 content concerns plus the same 26 repeated evergreen instructor-contact concerns. Source audits, old-view evidence maps, and BPQ maps are ready locally. |
| OpenStax audit | Fresh openstax_materials agent | Complete | Independent local-source audit; favor compatible Creative Commons material. | `_temp/biol301_refresh/openstax/openstax_source_map.md`; source and credit evidence is available for local review. |
| BPQ audit | Fresh bpq_301_match agent | Complete | Independent local-source audit; map worked BPQ practice to current topics. | `_temp/biol301_refresh/bpq/SPRING_2027_MATCHES.md` and `_temp/biol301_refresh/bpq/GENERATORS.md` are ready. |
| Course inventory | Manager and assigned fresh agents | Complete | Use baseline plus both source audits. | Current inventory, teaching guide, and offline HTML course view are ready; 25 dated paths are present through live19. The inventory includes 63 independently checked reading rows and 22 BPQ adaptations. |
| Three unit refreshes | Manager-routed fresh agents | In progress | Apply D1-D5 with local Update File patches only. | Changed-deck native files, exports, and manager visuals reached resolve111. Final revisions, targeted reviews, and reruns remain open, including the 05D table-fit retry and post-111 work. |
| Standalone BPQ practice | Manager-routed fresh agent | In progress | Keep student tasks separate from keys; solve and transfer approved material. | Two 63-page print packets contain 22 BPQ tasks each; each has 66 bookmarks and 46 links. All 63 reading rows were independently checked; 22D was corrected. Final revisions, review, and reruns remain open. |
| Optional live routes | Manager and route owners | In progress | Preserve the complete source library; make date-specific optional selections. | Twenty-five dated paths are present through live19. The tRNA change is specifically on day 21, not a count of 21 decks. Final revisions, reviews, and reruns remain open. |
| Source tracking | Manager | In progress | Accumulate evidence from source audits and edits. | Tracking remains in progress for source path, license, reuse/adaptation, and slide credit location. |
| Specification review | Fresh independent reviewer | In progress | Review chapter drafts against D1-D5 and resolve findings before quality review. | Changed-deck reviews reached resolve111; final revisions and targeted review remain open. Earlier all-selection passes are historical checkpoints, not completion evidence for current revisions. |
| Quality review | Different fresh reviewer | In progress | Recheck targeted upgrades after edits finish. | Manager visuals and changed-deck quality review reached resolve111; final review and reruns remain open, including the 05D table-fit retry. |
| Integration and verification | Manager; fresh end-to-end reviewer | In progress | Finish chapter metadata, resolve deck findings, then complete escalated full-course verification. | Native files, exports, and visuals reached resolve111. Full-course verification and current rerun remain pending; `tests2.log` remains historical (10,125 passed, 10 failed). |

## Decisions and propagation

- **D1 - Preserve existing teaching in order; add and repair with evidence.** Preserve original
  content, figure sequence and repeated placements, speaker notes, questions, reveals, hidden
  states, and slide purposes in their original order. Do not delete or rewrite existing slides;
  make local Update File patches only. Additions are allowed at the appropriate points, including
  new bookends, activities and feedback, teaching, and evidence-led repairs; there is no fixed
  count. Keep the existing course topics, schedule, useful assets, credits, and role. Required
  additions include Learning Objectives in position 2, a meaningful opening section when absent,
  activities and feedback, Summary, and Key Takeaways as the penultimate slide. Repair the original
  `THE END` slide in place as the one final native `theend` closing slide; do not add a duplicate.
  Preserve order and purpose while inserting additions. Explain additions and repairs in `notes.md`.
  Use verified original-PDF
  page mappings from the oldviews evidence maps, never inferred mappings from Djot line numbers.
  Keep `import_report.json` beside the deck assets.
  Citation syntax is an `@citation` line after visible content, then a blank line and the credit text.
  Djot must not contain bare `[text]`, Markdown `**` emphasis, or inline Markdown backticks.
- **D2 - Teach actively and protect answer separation.** Use active learning and worked BPQ practice;
  keep student tasks and keys separate, place prompts before answers, and provide feedback.
- **D3 - Keep verification centralized.** Only the manager runs repository builds or tests, with
  explicit escalation. No agent stages changes or performs Git operations. Two read-only violations
  were disclosed to the owner: `signals_15b` ran `git status`, and `case26eorder` ran `git diff`
  with no output. No writes are known; keep agent work to explicitly enumerated local commands.
- **D4 - Use OpenStax Biology 2e chapter numbering.** Replace Campbell chapter numbers with the
  corresponding OpenStax Biology 2e chapter numbers in refreshed lecture material. Preserve
  lecture IDs and dates, file names and paths, and figure source credits. Use the exact visible cover
  heading `## Chapter N` or `## Chapters N and M`, without an `OpenStax` prefix. Slide 2 names the
  mapped OpenStax Biology 2e section or sections. The centralized finish pass applies these
  references, and reviewers verify them against the crosswalk.
- **D5 - Preserve legacy figure material while improving it responsibly.** Retain credit-preserving
  single-figure and label recovery as legacy classroom material. Prefer verified open artwork only
  when it is a genuinely equivalent or improved replacement; retain the legacy figure and credit
  otherwise.
- **D6 - Keep optional live routes separate from the full library.** Make a dated route for each of
  the 25 meetings across the 63 source decks. Keep selected source blocks in original order and
  include at least one timed exercise with feedback per date. Budget 45 teaching minutes plus 5 for
  Tuesday administration; budget Thursday as 70 plus 5, then 45 plus 5. Preserve every source deck.

| Decision | Affected task | Brief and resulting constraint | Restatement, application, and verification | Next-action owner |
| --- | --- | --- | --- | --- |
| D1 | Inventory, unit refreshes, source tracking | Preserve existing content, figure order and repeated placements, notes, questions, reveals, hidden states, and slide purposes in order; local Update File patches only. Allow insertions for bookends, teaching, activities/feedback, and evidence-led repairs at appropriate points; no fixed count. Repair original `THE END` in place as the single final native `theend` slide. | Approved brief remains `_temp/biol301_refresh/DECK_BRIEF.md`. Changed-deck native files, exports, and manager visuals reached resolve111; final revisions, targeted reviews, and reruns remain open. | Task owners; reviewers verify. |
| D2 | Unit refreshes, standalone practice | This ledger; disjoint decks, student tasks separate from keys, prompts before answers, feedback. | Practice packets have 22 BPQ tasks each, 66 bookmarks and 46 links each. All 63 reading rows were independently checked; 22D was corrected. Final revisions, review, and reruns remain open. | Practice owner and manager. |
| D3 | All verification | This ledger; manager alone runs repo builds/tests with explicit escalation; no Git/staging. | `tests2.log` is historical (10,125 passed, 10 failed), not final green. Two read-only Git-command violations were disclosed to the owner, with no known writes. Current rerun and escalated full-course verification remain pending. | Manager. |
| D4 | Unit refreshes and centralized finishing pass | Use OpenStax Biology 2e chapter numbers in place of Campbell numbers. Keep lecture IDs/dates, paths/names, and figure source credits. Apply exact visible cover headings and mapped reading sections. | All 63 crosswalk rows were checked against publisher contents and section headings. The visible cover heading is `## Chapter N` or `## Chapters N and M`, with no `OpenStax` prefix. Slide 2 names each mapped OpenStax section; 2.1 is the example for 02B only. | Manager-appointed finish owners. |
| D6 | Optional live routes | The complete lecture and announcement library remains intact; each date has a concise selection table. | Twenty-five dated paths are present through live19. The tRNA change is on day 21; this is not a count of 21 decks. Final revisions, review, and reruns remain open. | Manager and route owners. |
| D5 | Unit refreshes and figure work | Preserve credit with legacy single-figure/label recovery; use verified open art for a genuinely equivalent or improved replacement. | Figure and deck changes are included in native/export/visual review through resolve111. Final revisions and targeted review remain open; no final course-build result is claimed. | Manager-appointed figure owners. |

## Execution notes

Checkpoint 2026-12-23 11:40 UTC: The current inventory, teaching guide, and offline HTML course
view are ready. Twenty-five dated paths are present through live19. The tRNA change is specifically
on day 21, not a count of 21 decks. The inventory maps readings for all 63 lecture rows, independently
checked against publisher contents and headings. Its visible chapter heading rule is `## Chapter N`
or `## Chapters N and M`; slide 2 names the mapped OpenStax Biology 2e section(s).

Changed-deck native files, exports, and manager visuals reached resolve111. Final revisions,
targeted reviews, and reruns remain open, including the 05D table-fit retry and post-111 work.
No complete course build or current green test result is claimed. The verified book-image digest
at 11:35 UTC was 45 unique images across 54 placements; that checkpoint count is not asserted as
current after 11:35.

Two 63-page print packets contain 22 BPQ tasks each and have 66 bookmarks and 46 links each. All
63 reading rows were independently checked; the 22D correction is included. Final revision, review,
and reruns remain pending.

Historical test evidence: `tests2.log` records 10,125 passed and 10 failed; it is not a final green
result. One failure was a raw prime in 22C, corrected afterward; one was the 20 GiB checkout budget
(20.0 GiB reported); eight concerned unrelated Markdown targets verified present but excluded by
no-Git test discovery. `tests1.log` is earlier history (10,059 passed, 76 failed: 62 cover-format
and 14 link-document failures). Current rerun and escalated full-course verification are pending.

Actual render evidence overrides a green capacity result. Further visual review and rerun are pending.
Legacy figure rights are not fully known; make no claim that all material is CC-licensed. The
manager owns repository builds, tests, and evidence. Two read-only Git-command violations were
disclosed to the owner: `signals_15b` used `git status`, and `case26eorder` used `git diff` with no
output. No writes are known. Restrict agent work to explicitly enumerated local commands.
Specification acceptance criteria for D1 include checking each submitted deck: original content,
figure sequence/repeated placements, notes, questions, reveals, hidden states, and slide purposes
remain in order; only local Update File patches are used; permitted insertions occur at appropriate
points; slide 2 objectives, meaningful opening, purposeful activities and feedback, Summary,
penultimate Key Takeaways, final native `theend`, no fixed count, explanation of additions, valid citation placement,
exact education-section evidence, mapped rather than inferred legacy PDF pages, the single repaired
original closer, and student-visible chapter references matching D4. First-cycle review has passed
for all 63 decks; targeted upgrade rechecks and final visual inspections remain open as recorded
above. Keep D5 credit with recovered legacy figures unless verified open art is genuinely
equivalent or improved.
The baseline review reports 63 lecture sources, 26 skeletons, 1,205 content flags, 234 skeleton
prompts, and six hidden content slides. These are starting counts, not refresh results. Earlier native
checks recorded 89 sources, 3,669 slides, and 2,087 images; those are historical baseline counts,
not current course totals. Preserve the 10-hour window. The manager routes independent work to fresh
`gpt-6-luna` agents at the smallest capable requested model, following the manager contract. Each
brief states its single outcome, owned files, dependencies, evidence required, and an invitation to
raise a clarification, challenge, decision, or escalation. Resolve premise and source questions from
local evidence where possible; leave unsupported status or content pending.
