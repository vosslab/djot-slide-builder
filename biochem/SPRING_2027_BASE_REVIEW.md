# Biochemistry Spring 2027 Base Set

## Inventory

- Source set: 49 lecture ODP candidates from the three `Current-Unit_*` folders.
- Imported: 45 Djot decks with 45 `import_report.json` files under their deck asset folders.
- Announcement skeletons: 12 numbered files, `LECT01`-`LECT12`. Exam weeks do not get a deck or consume a lecture number.
- Theme: `biochemistry`.

## Exam planning prompts

The Spring 2026 announcements list exams between LECT04/05 and LECT08/09. The matching Spring 2027 planning weeks contain Thu Feb 18 and Thu Apr 1, respectively; each exam occupies a full week. These are estimates for instructor confirmation. LECT12 prompts for the official final-exam date and time during finals week beginning Tue May 4.

## Import limits

- `lect01b-ch1-biochem_life.odp`, `lect02e-ch3-amino_acids.odp`, and `lect10d-lipids_3-steroids.odp` fail because generated one-panel slides exceed the six-image limit.
- `lect09c-common_lecture-dna_structure_story.odp` is missing or a broken symlink.

The source decks remain untouched. No slides were split or rewritten. Imported `@replaceme` markers and reports remain for instructor review.

## Validation and remaining work

- `source source_me.sh && python3 deck_tools.py lint biochem/LECT*/djot` passed: 57 Djot sources, 2,450 slides, 1,799 images. Native Djot validation was not run.
- Capacity was checked per `biochem/LECT##/djot` folder (LECT01-LECT12), but every run stopped on `course_links.local.yaml: missing biochemistry.discord` in the local instructor-contact include. No private URL was supplied or added.
- No tests or ODP/PDF builds were run. Topic-to-date mapping and slide-by-slide visual review remain open.
