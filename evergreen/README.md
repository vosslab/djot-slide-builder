# Shared evergreen content

For weekly order and conditional display rules, use
[../docs/slide-specs/ANNOUNCEMENT_DECK_GUIDE.md](../docs/slide-specs/ANNOUNCEMENT_DECK_GUIDE.md).

Keep slides, prompt collections, and teaching graphics used across courses here.
Course-specific reusable slides belong in the course's
own `evergreen/` folder; single-lecture content and dated snapshots stay with the lecture.

- [cool_days.csv](cool_days.csv) holds at least one lecture opener for each of the 366 dates.
  Open it as a UTF-8, comma-separated spreadsheet. Each row has a `name`, a visual or discussion
  `hook`, and a `source`. Add or delete whole rows to change the options for a date. Keep the
  column headings when saving the CSV.

  For Mac Geek Gab entries, `episode` gives the episode number, `observance_date` gives the date
  associated with the observance, and `source` links to the show notes, feed, or transcript.
  Additional archive rows use `holiday=yes` for review and opt-in selection.

  - For a date that repeats every year, fill in `month` and `day` as numbers.
  - For a date specific to one year, fill in `month`, `day`, and `year`. Add new Diwali and
    Mardi Gras rows as you confirm dates for future years.
  - For a weekday-based holiday, fill in `month` and `rule`. Examples include `last Monday`,
    `fourth Thursday`, and `Friday after Thanksgiving`.

  Set `holiday` to `yes` for an idea that should appear only with `--include-holidays`.
  The picker gives each matching row equal odds. Use a full date to match year-specific and
  weekday-based entries. A month and day still works for recurring fixed-date ideas.

  ```bash
  source source_me.sh && python3 tools/pick_cool_day.py 11-23
  source source_me.sh && python3 tools/pick_cool_day.py 2025-11-28 --include-holidays
  ```

- [icebreakers.yaml](icebreakers.yaml): reusable icebreaker prompts and concrete examples.
  Choose a fun connection to the week's content and use **Icebreaker** for face-to-face classes,
  including Genetics. Use `layout: prompt` and copy the entry's body fragment below the title;
  its `@prompt` slot inherits Red Dark on white and its `@examples` slot inherits dark gray on an
  ultra light course-color rounded card.
  Check the whole course semester; never repeat a prompt or reword the same question.
  If freshness cannot be established, use a visible REPLACEME prompt and `@replaceme`. New options cover food classification, look-alike
  mix-ups, missing pairs, unhelpful directions, group traditions, and movie perspectives.
  Source paths identify prompt provenance.
- [zoom_guidance.djot](zoom_guidance.djot): recording reminder, meeting etiquette, and
  display-name instructions. Include after the course's own Class Zoom slide for classes
  that meet on Zoom.
- [instructor_contact.djot](instructor_contact.djot): the shared Discord, office hours, contact
  options, and anonymous-message slides. Its chat and anonymous-message graphics are
  `assets/student-chat.drawn.svg` and `assets/anonymous-form.drawn.svg`. Place any dated signup
  assignment in the weekly deck.
- [quiz_guidance.djot](quiz_guidance.djot): optional group attempts and quiz preparation.
  Include after the course's quiz format. Keep point values, worked score examples,
  and timing in the course's own slides.
- [course_evaluations.djot](course_evaluations.djot): survey reminder, login instructions,
  and the full survey URL. Put opening dates in the weekly deck and incentives in the
  course's evergreen slides.
- [youtube_channel.djot](youtube_channel.djot): Informational Slides divider and channel slide.
  Follow it with the selected dated Stump the Vibe Coder fragment from
  [../shared/README.md](../shared/README.md). The channel image is `assets/video-lessons.drawn.svg`.
- [natural_science_club.djot](natural_science_club.djot): club subsection and overview. Include
  after evaluations with `hidden: true` until requested.
- [spring_registration.djot](spring_registration.djot): registration divider and original biotech
  advising reminder, with Registrar and Course Finder links, an upcoming-course summary,
  and individual slides for the spring biochemistry lecture/lab, tentative BIOL 301 teaching
  assignment, and summer film course.
  Keep their course content, activities, and learning format alongside meeting details; see
  [UPCOMING_COURSES_SOURCES.md](UPCOMING_COURSES_SOURCES.md) for source correspondence.
  Show roughly October 15 through
  December 1; refresh the spring year each fall.

Include either group from any course with an explicit repository-relative path:

```djot
=== include: repo:evergreen/youtube_channel.djot

=== include: repo:evergreen/spring_registration.djot
hidden: false
```

Set the registration include to `hidden: true` outside its display window. Each weekly master
controls visibility. Place general announcement groups after course-specific announcements,
with registration and evaluations near the end before THE END. Shared fragments inherit the master's course theme and contain no
`color-theme` declaration. Shared images use `repo:evergreen/assets/<filename>`.

The weather refresh tool is shared, but its saved graphics, captions, and dates stay with the
weekly announcement deck. Stump the Vibe Coder fragments and thumbnails are dated cross-course
content in [../shared/README.md](../shared/README.md), not evergreen material.

See [HUMAN_GUIDANCE.md](../docs/HUMAN_GUIDANCE.md) and
[../docs/slide-specs/DJOT_SLIDE_SYNTAX.md](../docs/slide-specs/DJOT_SLIDE_SYNTAX.md) for authoring rules.
