# Spring 2027 Course Base Djot Set

## Authorization and outcome

The user's explicit goal authorizes this execution plan: prepare reusable base lecture Djot files
for `biol301/` and `biochem/`, using repository tools and delegated Luna 6 agents. The user clarified
that Spring 2027 is the target term and asked for announcement decks planned as skeletons to fill in.

Create an organized Djot base set from the latest repository folders explicitly named
`Current-Unit` for each course, plus dated announcement skeletons for the scheduled class meetings.
Keep all provided ODP sources untouched. Treat every generated lecture and announcement file as a
working base that still needs course-topic and slide-by-slide instructor review before classroom use.

## Source selection and boundaries

- BIOL 301 instructional sources: all lecture ODP files other than announcements and syllabus
  decks in `biol301/old/Current-Unit_1-Spring_2024/`,
  `biol301/old/Current-Unit_2-Spring_2024/`, and
  `biol301/old/Current-Unit_3-Spring_2024/` (63 source decks).
- Biochemistry instructional sources: all lecture ODP files other than announcements in
  `biochem/old/Current-Unit_1-sp2026/`, `Current-Unit_2-sp2026/`, and
  `Current-Unit_3-sp2026/` (49 source decks).
- Do not import annual announcements, the BIOL 301 syllabus, or writing-assignment ODPs. Those
  contain seasonal/course logistics or duplicate the separate `WRITING_ASSIGN` materials.
- Do not import `biol301/old/OpenStax/`, other historical folders, or
  `biochem/old/OLD-Unit_4-sp2024/`. The chosen `Current-Unit` folders are the latest explicitly
  current lecture sequences present in each course tree.
- Create one BIOL 301 announcement skeleton for each Tuesday and Thursday class meeting from
  Tuesday, January 19 through Thursday, April 29, skipping the Spring Break week of March 1-7
  (28 skeletons). Create one Biochemistry announcement skeleton for each Thursday class meeting
  over the same period (14 skeletons). BIOL 301 lecture periods are approximately 50 minutes on
  Tuesday and 125 minutes total on Thursday; Biochemistry meets Thursday 2:00-4:30 p.m. Use the
  user-provided course meeting details and
  `LOCAL_ONLY/University_Important_Dates_Spring_2027-Spring_2027.csv` for dates. Classes end
  Monday, May 3; the final-exam period begins Tuesday, May 4.
- Preserve the `lect##a` convention. Use `lect01a-biol301_course_intro.djot` and
  `lect01a-biochem_course_intro.djot` for the first class; use 2027 course-announcement names for
  later class meetings. The last two BIOL 301 and Biochemistry dates do not have corresponding
  content-source folders, so create announcement skeletons without lecture content files for them.
- Keep existing `biol301/WRITING_ASSIGN/` material and all other course trees unchanged.
- Each course has three exams: two during the semester between content transitions, plus one in
  finals week. Based on the source-unit boundaries and meeting sequence, use these fill-in slots:
  BIOL 301 on Thu Feb 18 (after Unit 1) and Thu Mar 25 (after Unit 2), each replacing the longer
  Thursday lecture; Biochemistry during the weeks of Feb 15 and Mar 22 (Thu Feb 18 and Mar 25
  meetings), each taking the whole week. These midterm placements are informed guesses, not
  confirmed exam dates. The finals-week exam is in the week beginning Tue May 4; its exact date and
  time remain open.

## Deliverables

- Imported lecture Djot sources under `biol301/LECT##/djot/` and `biochem/LECT##/djot/`, with
  adjacent course-local asset folders and importer reports.
- One editable announcement skeleton per scheduled meeting, under its numbered lecture folder.
  Put the real meeting date on its title slide. Follow
  `docs/slide-specs/ANNOUNCEMENT_DECK_GUIDE.md` for the opening, the three main sections,
  optional/relevant content slots, and `THE END`. Keep agendas, assessments, links that vary by
  semester, observances, weather, podcast episode, icebreaker selection, and other lecture-specific
  material as clear `@replaceme` prompts. Use only stable existing evergreen includes when their
  content is valid for both courses.
- At each inferred semester exam slot, state the unit transition, the full exam block, and that the
  placement is to be confirmed. In the final regular meeting skeleton, prompt for the final exam's
  official date and time.
- Course-level import/review notes with input and output inventories, import counts, validation
  evidence, unresolved importer markers, and an explicit statement that calendar population and
  slide-by-slide visual acceptance remain open.
- BIOL 301 uses the repository's default blue Genetics theme because no separate BIOL 301 theme
  exists; Biochemistry uses `color-theme: biochemistry`.

## Acceptance criteria

1. Every in-scope ODP has exactly one corresponding Djot source in its numbered course folder;
   no ODP source is changed or moved.
2. Each importer report is preserved beside the generated deck assets and reconciles authored,
   visible, and hidden source slides. Import warnings and `@replaceme` markers are called out in
   the course review notes, not silently cleared.
3. Every scheduled class date has one correctly dated announcement skeleton. Each has recognizable
   fill-in prompts. No old announcement content or private course URL is carried forward.
4. The repository lint and capacity commands run against both course trees; report exact commands,
   outcomes, and unresolved diagnostics. Do not claim classroom readiness from these structural
   checks.
5. Keep a task ledger with assignment status, evidence, decisions, and required review outcomes.

## Review boundary

This task creates reusable source bases and dated fill-in skeletons. It does not complete the
slide-by-slide conversion checklist, map all lecture topics to class dates, select other dated weekly
content, confirm the inferred semester exam dates, clear importer review markers, or claim
classroom-ready ODP/PDF output. Future course-topic and visual review can complete those items
against the Spring 2027 teaching schedule.

## Execution and verification

Use `source source_me.sh && python3 deck_tools.py import SOURCE.odp --output DEST.djot` for each
trusted ODP, with LibreOffice-capable repo commands run through `sandbox_permissions="require_escalated"`.
Use the repository's course-level `lint` and `capacity` commands after imports. Keep lecture lanes
isolated: one owner for `biol301/`, one owner for `biochem/`; the manager owns this plan, the
ledger, root docs, review routing, and final acceptance.
