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
- Create one BIOL 301 announcement skeleton for each lecture meeting from Tuesday, January 19
  through Thursday, April 29, skipping Spring Break and the two Thursday exam meetings (26
  skeletons). Create one Biochemistry skeleton for each lecture Thursday over the same period,
  skipping Spring Break and the two full exam weeks (12 skeletons). BIOL lecture periods are
  approximately 50 minutes on Tuesday and 125 minutes total on Thursday; Biochemistry meets
  Thursday 2:00-4:30 p.m. Use the user-provided course details and
  `LOCAL_ONLY/University_Important_Dates_Spring_2027-Spring_2027.csv` for dates. Classes end
  Monday, May 3; the final-exam period begins Tuesday, May 4. Exams do not get lecture decks or
  consume a `LECT##` number.
- Preserve the `lect##a` convention. Use `lect01a-biol301_course_intro.djot` and
  `lect01a-biochem_course_intro.djot` for the first class; use 2027 course-announcement names for
  later lecture meetings.
- Keep existing `biol301/WRITING_ASSIGN/` material and all other course trees unchanged.
- Each course has three exams: two during the semester and one in finals week. Spring 2024 BIOL
  301 announcements place exams Thu Feb 15 between lectures 9 (Tue Feb 13) and 10 (Tue Feb 20),
  and Thu Mar 21 between lectures 16 (Tue Mar 19) and 17 (Tue Mar 26). The second exam card has
  stale February text in its heading and finish date, but explicitly gives Thu Mar 21 as the opening
  date. Follow that placement in 2027: the inferred exam Thursdays are Feb 18 and Mar 25, with no
  deck or lecture number for either exam.
  Spring 2026 Biochemistry announcements list exams Thu Feb 19 between lectures 4 (Feb 12) and 5
  (Feb 26), and Thu Apr 2 between lectures 8 (Mar 26) and 9 (Apr 9). Follow that weekly pattern in
  2027: full exam weeks containing Thu Feb 18 and Thu Apr 1, with no deck or lecture number for
  either week. These 2027 placements are estimates, not confirmed exam dates. The third exam is in
  finals week beginning Tue May 4; its exact date and time remain open.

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
- In the lecture skeleton immediately before each inferred exam week, prompt for exam details and
  mark the placement for confirmation. Do not create an announcement deck or lecture number for
  exam days. In each course's final regular meeting, prompt for the final exam's official date and
  time.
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
3. Every scheduled lecture date has one correctly dated announcement skeleton; exam days have none
   and do not increment lecture numbers. Each has recognizable fill-in prompts. No old announcement
   content or private course URL is carried forward.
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

All in-scope lecture ODPs now have corresponding Djot sources: 63/63 BIOL 301 and 49/49
Biochemistry. The course reviews record inventory counts and validation evidence. All 26 BIOL 301
and 12 Biochemistry announcement skeletons are present with meeting dates. Their agenda lines name
these four class meetings:

- BIOL 301-20A - Tuesday, 11:00-11:50 a.m., SCH 612.
- BIOL 301-20A - Thursday, 9:30-10:45 a.m., SCH 612.
- BIOL 301-20A - Thursday, 11:00-11:50 a.m., SCH 612.
- BCHM 355-20 and BCHM 455-20 - Thursday, 2:00-4:30 p.m., SCH 612.

Lecture-topic mapping and slide-by-slide classroom conversion remain out of scope.

## Execution and verification

Final native lint and per-folder capacity commands, outcomes, and diagnostics are recorded in the
[working validation section of the execution ledger](../workstreams/spring_course_base_djot_set_2027_ledger.md#final-verification).
These are capacity findings, not failed source lint.

The manager ran the biochemistry build and BIOL 301 folder builds serially with elevated execution
for LibreOffice-capable builds. The explicit inputs and invocations are recorded in the ledger. The
earlier nine-deck recovery samples are a historical checkpoint; current verification covers all 150
ODP/PDF pairs. Neither build nor structural checks establish classroom readiness.
