# BIOL 301 Spring 2027 Base Set

## Inventory

- Source set: 63 lecture ODP candidates from the three `Current-Unit_*` folders.
- Imported: 58 Djot decks with 58 `import_report.json` files under their deck asset folders.
- Announcement skeletons: 26 numbered files, `LECT01`-`LECT26`. Exam Thursdays do not get a deck or consume a lecture number.
- Theme: `genetics`.

## Exam planning prompts

The source Spring 2024 announcements place exams between LECT09/10 and LECT16/17. The first exam card in `old/Current-Unit_1-Spring_2024/lect09a-2024_announcements 2.odp` opens Thu Feb 15. The second card in `old/Current-Unit_2-Spring_2024/lect16a-2024_announcements.odp` explicitly opens Thu Mar 21, between the dated LECT16 and LECT17 title slides. That second card's heading and finish date still contain February text. The corresponding Spring 2027 planning dates are Thu Feb 18 and Thu Mar 25. These are estimates for instructor confirmation; each replaces the longer Thursday lecture and has no announcement deck. LECT26 prompts for the official final-exam date and time during finals week beginning Tue May 4.

## Import limits

- `lect04d-lipid.odp` and `lect05d-chap5_summary.odp` fail because their generated one-panel slides contain seven images.
- `lect11c-glycolysis.odp` and `lect12b-respiration.odp` fail because their generated one-panel slides exceed the six-image limit.
- `lect18b-common_lecture-dna_structure_story.odp` is a broken symlink to a missing `00COMMON` target.

The source decks remain untouched. No slides were split or rewritten. Imported `@replaceme` markers and reports remain for instructor review.

## Validation and remaining work

- `source source_me.sh && python3 deck_tools.py lint biol301/LECT*/djot` passed: 84 Djot sources, 3,405 slides, 1,867 images. Native Djot validation was not run.
- Capacity was checked once per `biol301/LECT##/djot` folder (LECT01-LECT26). Each returned readability or small-text concerns in imported sources; the base set was not revised to clear them.
- No tests or ODP/PDF builds were run. Topic-to-date mapping and slide-by-slide visual review remain open.
