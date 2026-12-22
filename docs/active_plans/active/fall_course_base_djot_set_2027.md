# Fall 2027 Course Base Djot Set

## Authorization and outcome

The user's explicit goal authorizes this execution plan: prepare reusable base lecture Djot files
for `biol301/` and `biochem/`, using repository tools and delegated Luna 6 agents. The user also
asked for announcement decks planned as skeletons to fill in.

Create an organized Djot base set from the latest repository folders explicitly named
`Current-Unit` for each course, plus dated-free announcement skeletons. Keep all provided ODP
sources untouched. Treat every generated lecture and announcement file as a working base that
still needs course-calendar and slide-by-slide instructor review before classroom use.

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
- Create 26 BIOL 301 announcement skeletons (lectures 01-26) and 12 Biochemistry skeletons
  (lectures 01-12). Use the `lect##a` convention and the 2027 fall naming convention; use the
  course-intro name for Lecture 01.
- Keep existing `biol301/WRITING_ASSIGN/` material and all other course trees unchanged.

## Deliverables

- Imported lecture Djot sources under `biol301/LECT##/djot/` and `biochem/LECT##/djot/`, with
  adjacent course-local asset folders and importer reports.
- One editable announcement skeleton in each numbered lecture folder. Follow
  `docs/slide-specs/ANNOUNCEMENT_DECK_GUIDE.md` for the opening, the three main sections,
  optional/relevant content slots, and `THE END`. Keep dates, schedules, assessments, links that
  vary by semester, observances, weather, podcast episode, icebreaker selection, and other
  lecture-specific material as clear `@replaceme` prompts. Use only stable existing evergreen
  includes when their content is valid for both courses.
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
3. Every announcement skeleton is source-only, date-free, and has recognizable fill-in prompts.
   No old announcement content or private course URL is carried forward.
4. The repository lint and capacity commands run against both course trees; report exact commands,
   outcomes, and unresolved diagnostics. Do not claim classroom readiness from these structural
   checks.
5. Keep a task ledger with assignment status, evidence, decisions, and required review outcomes.

## Review boundary

This task creates reusable source bases and fill-in skeletons. It does not complete the
slide-by-slide conversion checklist, establish a Fall 2027 course calendar, select dated weekly
content, clear importer review markers, or claim classroom-ready ODP/PDF output. Future schedule
and visual review can complete those items against the real Fall 2027 teaching calendar.

## Execution and verification

Use `source source_me.sh && python3 deck_tools.py import SOURCE.odp --output DEST.djot` for each
trusted ODP, with LibreOffice-capable repo commands run through `sandbox_permissions="require_escalated"`.
Use the repository's course-level `lint` and `capacity` commands after imports. Keep lecture lanes
isolated: one owner for `biol301/`, one owner for `biochem/`; the manager owns this plan, the
ledger, root docs, review routing, and final acceptance.
