# Weekly announcement decks

Use this guide when preparing or reviewing `lect##a` announcement decks. It collects the current
working structure from [../HUMAN_GUIDANCE.md](../HUMAN_GUIDANCE.md). HG retains the instructor's stated
preferences; this file is the practical guide, not a requirement to show every reusable slide.

Use [COLOR_GUIDE.md](COLOR_GUIDE.md) and
[VOICE_GUIDE.md](VOICE_GUIDE.md) for color and wording. The content-deck structure in
[PEDAGOGY_GUIDE.md](PEDAGOGY_GUIDE.md) is separate from the announcement sequence here.

A conversion usually starts with two announcement decks: the most recent current-year
`lect##a`, which may be from an earlier lecture, and the target lecture's `lect##a` from the
prior year. Use the current-year deck for current formatting and course information, and the
prior-year deck for useful week-specific activities and reminders. Combine them into the target
lecture's current-year announcements, checking dates and relevance against the current schedule.
Use an existing dated master as the working draft. After a renumbering, check the cover, agenda,
and lookahead against the teaching date, and find any scheduled topic whose deck still lives in
a different numbered folder. Record that deck's location in the lecture review.

Name weekly masters `lect##a-YYYY_<course>_announcements.djot`, using the course's short
directory name, such as `biotech`, `biostats`, or `genetics`. For example, use
`lect04a-2026_biotech_announcements.djot` and `lect13a-2026_genetics_announcements.djot`.
Week 1 uses a course-intro name without a year, such as `lect01a-genetic_course_intro.djot`.
Use `lect##a-<course>_agenda.djot` for agenda-only decks. ODP and PDF exports use the master filename.

## Opening before sections

1. Title page: lecture number/letter, Announcements, instructor, and lecture date.
2. Today's Agenda: topics and activities in the current content decks.
3. Today is ...: one observance selected for the lecture date, with a short hook.
4. Weather: saved NWS Chicago stories, one slide per published option.
5. Icebreaker: fun content-related prompt, with concrete examples and suggestions.
6. Next Week: dated lookahead to the next week of class; use Next Class when a break intervenes.

Keep this opening before the first section divider. For each weekly `lect##a` announcement deck,
run `source source_me.sh && python3 tools/pick_cool_day.py YYYY-MM-DD` with the lecture date.
Reuse or save the selected slide under [../../shared/README.md](../../shared/README.md) and include
it in the weekly master. Give it sourced trivia and a relevant image when available.
Use the [image replacement checklist](IMAGE_REPLACEMENT_CHECKLIST.md) when selecting or replacing
that image.

Choose a fun icebreaker question tangentially related
to some aspect of the week's content. Check all earlier icebreakers in the same course and semester, including source decks
when Djot is unavailable. Never repeat a prompt or reword the same question. The manager
is responsible for this check; recent-lecture checks alone are insufficient. Select or adapt a prompt from
[../../evergreen/icebreakers.yaml](../../evergreen/icebreakers.yaml), write one for the topic, or
use the instructor's explicit choice. The popular-culture question is a fallback for weeks
without a topic idea, only if it has not already been used that semester. If the manager
cannot find a fresh prompt or establish that it is unused, put `@replaceme` on the slide
and `REPLACEME: choose an unused icebreaker for this semester.` in `@prompt`. Keep the
placeholder visible; do not substitute a repeat. Retained hidden alternatives are not
evidence of classroom use; resolve uncertain use conservatively with the placeholder.
Record the chosen prompt and the semester sources checked in the lecture review.
Use **Icebreaker** as the title for face-to-face classes, including Genetics.
Use `layout: prompt` with `@prompt` for the main question and `@examples` for participation cues,
concrete examples, and suggestions. Write plain text in both slots to inherit the course theme's
icebreaker colors and typography.
Present examples as sample responses, and use
instructor answers when supplied. The catalog's body fragments contain both required slots.
See [QUESTION_LAYOUTS.md](QUESTION_LAYOUTS.md#open-prompts-and-icebreakers) for the format.
Use the current course schedule for the lookahead's dates, deadlines, and events.
Keep a relevant break/no-class reminder, then outline the next class meeting
with separate topics, quiz, and homework-due bullets. Omit deadlines and exam dates
from later weeks.

## Today's agenda

Use the instructor's original agendas and slide-deck titles as the wording model. Agenda bullets
are short topic labels, usually a few words: **Karyotypes**, **Sex Dosage**, **Natural Selection**.
Put mechanisms, comparisons, and worked details on the teaching slides.

- Preserve the instructor's voice and recognizable topic names. Start with the original agenda;
  use the current deck titles to update its coverage.
- Group content topics and their activities under the appropriate chapter or unit.
  Keep chapter labels as parent bullets and brief topic labels as nested bullets.
- Include the day's group activity, quiz, vote, or movie selection when scheduled.
  Name the quiz on the agenda and keep attempt instructions on the quiz-format slide.
- Keep homework deadlines on their dedicated slides, off the agenda. Retain a quiz-status
  reminder when the quiz has moved from the previous schedule.
- Follow the current content and teaching order when topics move between lectures. Use the course
  schedule for dated activities and assessments, and record conflicts between numbered content
  bundles and calendar weeks in the lecture review.
- Choose a layout that keeps the chapter grouping and brief topic labels readable. Inspect the rendered
  agenda for wrapping and fit.

Chapter labels belong in the agenda body; the announcement cover's topic remains **Announcements**.
When a numbered content bundle has no announcement deck or assigned teaching date, an agenda-only
source can supply its topic map. Record its status in the lecture review and add dated logistics
when the teaching week is assigned.

## Three main sections

Keep participation activities within their main sections. The icebreaker belongs in the opening,
an assessment vote belongs with Quiz under Course Content, and movie selection belongs under
General Announcements. Use subsection cards for the votes and movie selection while retaining
the three main section dividers.

### Informational Slides

Use `layout: section` for the divider, followed by:

1. YouTube channel.
2. Selected Stump the Vibe Coder episode, with its matching video and game/tool links.
3. Discord server information.
4. Office hours.
5. Ways to contact the instructor.
6. Anonymous-message form.

Use the root [../../evergreen/youtube_channel.djot](../../evergreen/youtube_channel.djot) first,
then an explicit `repo:shared/stump_the_vibe_coder/<YouTube ID>.djot` include for the selected
episode. The shared fragment owns the thumbnail, title, video link, and game/tool destination.
The master owns the dated episode choice, so historical decks stay pinned. Do not copy an episode
slide or thumbnail into a course folder. Episode 39 uses the destination explicitly labeled
`Project:`, Red Dead Cell Counter, rather than Plaque Attack.

Include the evergreen **Discord Server** slide in Informational Slides. Put a second slide,
**Discord Signup**, with the dated credit-bearing assignments. Keep the server slide visible
throughout the semester and hide the signup slide after the deadline.

Preserve the contact slide's four colored options: Office hours (green), Discord (red),
Email (blue), and Anonymous Google Form (purple). Keep response details nested under their
option and retain hanging list indents. Format visible email addresses as italic `mailto:`
links, for example `[_nvoss@roosevelt.edu_](mailto:nvoss@roosevelt.edu)` in Djot.
The former Gmail warning was a 2019 issue and is retired.

Preserve the established first-person contact and anonymous-message wording. Keep explanatory
text in regular dark type. Give the contact details the slide's full width, and organize related
lines together. The anonymous-message slide pairs plain instructions with the original form image
and a visible clickable form URL.

### Classroom Zoom and recording

BIOL 480 Biotechnology has a classroom Zoom link in Fall 2026. Include the full group when
class meets on Zoom. In-person Fall 2026 Genetics uses the shared instructor-contact group
for office hours and omits classroom Zoom and recording slides. Genetics students take both quiz
attempts in class, individual first and then optional group. The pre-class individual attempt
applies to remote Zoom courses. Genetics assignments are on Blackboard. Keep Zoom details for
guest events as needed.

For Zoom breakout activities, title the selected icebreaker **Breakout Room Chat**.

After instructor contact, include the course's own evergreen Zoom subsection and Class Zoom
slide. Follow with the [shared Zoom group](../../evergreen/zoom_guidance.djot), which
contains the recording reminder, meeting etiquette, and display-name slides.

Show the full clickable class URL, meeting ID, password, and a phone-scannable QR code
for that exact URL. Keep the class and office-hours meetings distinct. Resolve them from the
[local course configuration](../INSTALL.md#local-course-links).
Refresh software steps against Zoom's official instructions when editing the name slides.
Discussion Marks were dropped for Fall 2026 because some students attend face-to-face;
omit the grading slide, the discussion-points row, and the name-sorting explanation.

For talking-point reminders, use the instructor's established slide wording. The Fall 2026
presentation time is 90 seconds. Do not replace that voice with unreviewed syllabus rewrites.

### Course Content

Use `layout: section` for the divider. The current Genetics arrangement is:

1. Textbook.
2. Syllabus Links.
3. PREVIEW Slides.
4. Grading and Assessment subsection.
5. Assignments, Quizzes, and Exams.
6. Graded vs Total Percentage.
7. Exam/Quiz subsection: stable schedule and shared assessment policies.
8. Exam subsection, when relevant.
9. Quiz subsection, when relevant.
10. Weekly Assignments subsection: current work and deadlines.

Place a quiz-schedule vote, such as Quiz 5 Vote, at the normal Quiz position before Weekly
Assignments. Retain its setup and tradeoff slides together with the vote.

Use `layout: subsection` for the topic dividers within this main section. Prefer assessment
overview, Exam, Quiz, then Assignments for consistency. The instructor has used both Exam/Quiz
orders; the old reverse order is not a correctness defect. Textbook placement is also flexible:
it may be informational/syllabus material or course-content/logistics material.

Show quiz guidance when a quiz falls in the current or following lecture week. Check exam
relevance against the schedule. Retain reusable groups hidden when they are not needed, with
visibility controlled in the weekly master. Update dated references before showing them again.
Include [shared quiz guidance](../../evergreen/quiz_guidance.djot) for courses that average
the individual and optional group attempts. Keep points, examples, timing, and syllabus links
with the course format. Fall 2026 Genetics uses 20-point full quizzes and Biostatistics uses
10-point half quizzes.
Check the course's current rules before reusing the guidance in a new semester.
Use recovery instructions based on how many questions students viewed only for remote Zoom
courses. For in-person Genetics, ask students to tell the instructor about an interruption
during class.

On the assessment schedule, keep one abbreviated `item: date` per line. Past assessments are
light gray, assessments at the current meeting red, assessments at the next class meeting
dark red, and later assessments black.
Use the next class meeting across breaks, rather than the next calendar week. Keep the list and
positions stable; change status colors rather than adding completion labels.

### General Announcements

Use `layout: section` for the divider. Usually only one seasonal topic is active at a time;
this is a menu of relevant groups, not a list to display every week.

| Topic | Display rule |
| --- | --- |
| Graduating Students | First two weeks of class only; refresh dates before showing. |
| Spring registration and upcoming courses | Midsemester, roughly October 15 through December 1. |
| Course evaluations | Start a week before the survey opens and keep them visible through the closing Sunday. Use the last class before opening if a break interrupts the schedule. |
| Natural Science Club | Hidden for now; the instructor has not decided how to restart it after COVID. |
| One-off announcements | Relevant campus seminars, events, and other timely notices. |
| Next NILTC show | Refresh from the club schedule and place the invitation at the end of General Announcements. See [USAGE.md](../USAGE.md#advertise-the-next-niltc-show). |

Generate new film profiles in [Movie Slide Maker](DJOT_SLIDE_SYNTAX.md#movie-slide-maker-pages)
and include the native Djot and poster. Put watch-party logistics on an announcement
slide. For a movie vote, follow the generated film pages with a vote showing their titles and
posters together.

Registration includes the reminder/links, a summary of upcoming teaching, and one slide per
course. Keep tentative assignments visibly tentative. Evaluation incentives belong to the
specific course; do not copy Genetics final-exam incentives into Biotechnology.

Course evaluations close the Sunday before finals week and open two weeks earlier. Use the current
term's finals-week start to determine both dates. Put the opening date in the advance lookahead and
the closing date in the weekly evaluation reminder once the survey is open. For Fall 2026, finals
week begins December 14, so evaluations run November 29 through December 13. The opening date is
also recorded in [../CHANGELOG.md](../CHANGELOG.md#2026-11-19).

The individual upcoming-course pages explain both what students will study and how the course
works. Preserve useful instructor descriptions, activities, and assignments while refreshing
logistics; a title/time/location list is insufficient. See
[../../evergreen/UPCOMING_COURSES_SOURCES.md](../../evergreen/UPCOMING_COURSES_SOURCES.md) for the shared pages' sources.
The film course includes linked Spring 2022, Summer 2024, and Summer 2026 movie schedules as
historical examples. The Biochemistry Lab slide omits the BCHM 356/456 CRN line.

Finish with THE END. Biotechnology retains its special Veridian Dynamics ending immediately
before THE END, after general announcements. This closes the announcements deck, not the whole
lecture. Leave Veridian Dynamics off Today's Agenda.

Use the selected film's transcript for a short, characteristic tagline or quotation beside the
existing logo. The instructor's local film library has episode-specific text under
`MOVIES/biotech_movies/Veridian_Dynamics/transcripts/`. Match the numbered film and title;
keep transcript/source details in the review report rather than on the slide.

## Signup and profile deadlines

Discord signup and Student Profile assignments run through September 21 in fall and February 14
in spring. Keep their assignment reminders visible through that date, then hide them. Do not use
the graduation notice's first-two-weeks window for these assignments.

## Weekly preparation

- Check the lecture date and the current instructor-maintained course schedule first.
- Start from the most recent current-year lecture, checking the matching prior-year lecture for
  useful activities and reminders. Refresh dates, policies, and links from current sources.
- Update Today's Agenda with short deck titles or topic labels in the instructor's voice, then update
  Next Week, assessment colors, due dates, and conditional visibility.
- When the lecture date is today or tomorrow in America/Chicago, run the weather refresh script
  as a required preparation step. Preview with
  `source source_me.sh && python3 -m slide_lib.refresh_weather PATH_TO_ANNOUNCEMENT_DECK.djot`,
  review the diff, then run the same command with `--write` to save it. Use the generated
  `big-image` slides as written, with one published NWS graphic and its complete description as
  the editable caption on each slide. Verify that the slides are visible immediately before the
  icebreaker and that each separate NWS citation records today's retrieval date. The helper saves
  quality-90 WebP snapshots at the original PNG dimensions in `shared/assets/weather_story/`.
  The weekly master pins those snapshots and builds use the saved files offline.
- Select the latest regular StVC episode published by the lecture date; skip special episodes
  such as #38. Unless the instructor selects another eligible episode, use publication time,
  not episode-number order. Verify its thumbnail, title, video, and game/tool destination. Preview
  the selected shared references first; use `--write` to save the WebP and create a missing fragment.
  If the selected episode has multiple demos or no new project, use a curated shared fragment
  with its watch link and any verified demo links from the episode description.
- Reuse shared fragments: root `evergreen/` for reusable cross-course groups, `shared/` for dated
  cross-course StVC episodes and weather graphics, and the course's own `evergreen/` for
  course-specific material. Keep dated agendas and weather slide text in the weekly deck.
- Edit reusable wording, formatting, and colors in the owning evergreen fragment. Use the
  weekly include to control visibility. Make a lecture-local slide only when its content needs
  to differ for that lecture, and record the reason in the lecture review.
- Preserve course-specific material: Biotechnology talking marks/news and Veridian Dynamics;
  Biostatistics tutorials, projects, graduate milestones, and meeting format. Biostatistics has
  no exams; do not import Genetics assessment rules into it.
- Keep private Discord/Zoom values in ignored `course_links.local.yaml`, referenced through
  `{{course_url:key}}`. Show the complete clickable URL on the slide and place any explanatory
  label beside it. Run `source source_me.sh && python3 -m pytest tests/test_djot_visible_urls.py`
  to catch links that hide their destinations in weekly announcements and shared episode slides.
- Lint, build editable ODP and PDF, inspect changed slides, and verify order and hidden groups.
  Record the source schedule, changed visibility, build warnings, and verification in the
  lecture review. Run Python with `source source_me.sh && python3`; run every LibreOffice build
  outside the sandbox. Use root `_temp/` for review artifacts.

For refresh/build commands, see [../USAGE.md](../USAGE.md). For conversion and handoff checks, see
[../SLIDE_CONVERSION_CHECKLIST.md](../SLIDE_CONVERSION_CHECKLIST.md). For layout syntax, see
[DJOT_SLIDE_SYNTAX.md](DJOT_SLIDE_SYNTAX.md). Existing historical decks are not automatically
rewritten when this guide changes; honor any explicit preservation instruction.
