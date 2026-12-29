# Human guidance

<!-- VENDORED HEADER: START -->
Record the durable guidance Neil Voss states, or approves for preservation here, in his own words:
first person or close paraphrase, one to three lines per bullet. Material he supplies as a source
may inform [DESIGN_DECISIONS.md](DESIGN_DECISIONS.md) once it is settled, and an entry of uncertain
origin belongs there too. Rules: [REPO_STYLE.md](REPO_STYLE.md).
[PROPAGATED HEADER - ENTRIES BELOW ARE YOURS]
<!-- VENDORED HEADER: END -->

- I can delete `output/` and `_temp/` without losing anything of lasting value.
  Reserve `output/` for pipeline products. Never store Djot files there.

- Skip Gus Cameron for my classes. I have trouble following his speech and reading
  his handwriting during calculations.
- I like QMULOfficial for lab demos. Show the hands-on part. Pans over stills, meters
  and narrated slides add little. Prefer landscape footage for projection.
- Let the lesson guide the mix of videos. I value firsthand interviews and lab
  demonstrations, and I want agents to stay open to other formats.
- Check the science before shortlisting. Reject a video if its main takeaway needs
  correcting. A personal observation can inspire research. It cannot validate a
  screening test.
- I like the bumbling biochemist and recommend the channel, even though the
  production could use some improvement.
- I want videos that add something my lecture cannot easily give students.
  I already teach with slides, so I generally skip recorded slide lectures like
  *Introduction to Confocal Microscopy*. I'm not looking for a break from lecturing.
- For video review, show the YouTube slide, review, lecture fit and frame preview
  in that order. Repeat the title and color. I use the frames to reject poor framing.
- Help me compare subject, presentation style, production quality, what I see,
  the overall message and why the video fits. "Lecture fit" means what the video
  adds beyond my lecture. I can decide where to play it.
- These reviews are for me. Use full sentences and give me context. A gene name
  or a technical phrase by itself tells me too little about the video.
- Always run the video review text through the `$vosslab-skills:humanizer` checklist.
- Use YouTube timeline images so I can review framing without downloading videos.
  Seeing the lab work can be enough. A teaching question is optional.
- Weigh how important the topic is in this course before judging visual appeal.
  Thin-layer chromatography is a minor topic in my biochemistry course. Its colorful
  demonstrations are a better fit for organic chemistry.
- Keep my existing videos. Have an LLM agent gather a broad pool for gaps in the
  day's lesson. Screen in stages before building review slides for about 10 choices.
  See [CLASSROOM_VIDEO_GUIDANCE.md](CLASSROOM_VIDEO_GUIDANCE.md).
- I'll probably reject all ten. I want agents to try their best to find one video
  I can use.
- My usual choices run over 5 minutes and preferably under 15. Switching from lecture
  to video takes about 90 seconds. For shorter visual sequences, I usually prefer
  an animated WebP on the slide so I can keep explaining as it plays.
- A longer video can be worth it. Include a direct teaching
  choice and leave room for a silly tangent. Substance comes first.
- I stopped following YouTubers about seven years ago. Help me discover newer work and
  creators outside my radar.
- Use the configured system Python through `source source_me.sh && python3`.
  I do not allow virtual environments in this repository (December 23, 2026).
- For W2, students must run their chosen paper through my research-paper analyzer,
  [Paper snapshot](https://vosslab.github.io/research-paper-analyzer/). I'll run it too
  (December 23, 2026).
- Use my preference for short sentences (December 23, 2026).
- Give the visuals room and use short cues. I never read from slides. I add the context aloud.
  Use the reference layout for longer diagram explanations students can study (December 24, 2026).
- Keep demonstrations in the Djot slides. A demonstration alone does not count as active
  learning. Give students a decision to make and a chance to explain or revise their reasoning
  (December 26, 2026).
- I'd love to do more to promote graphical literacy (graphicacy) in my courses. Start with BIOL 301.
  On each teaching Thursday, have students interpret a real graph from a paper that connects to
  that day's lecture (December 23, 2026).
- I want more figure reading. Keep the focus on what students can see in the graph, with formal
  statistics secondary. For ideas, use my local `~/MARKDOWN_BOOKS/science_communication/` and
  `~/MARKDOWN_BOOKS/information_design/` collections (December 23, 2026).
- I want coherent general-biology coverage and learning objectives, but am not beholden to
  particular content. OpenStax Biology 2e and Campbell 12e are benchmarks, not authorities
  (December 23, 2026).
- Change examples or content as needed for learning; use OpenStax chapter numbers, active
  learning, and BPQ problems (December 23, 2026).
- BIOL 301 is a third course in general biology. Keep it at the Campbell Biology and OpenStax
  Biology level. I welcome advanced examples such as cancer. Write them at that level and use
  jargon sparingly (December 26, 2026).
- I personally love natural science and the discovery of nature's laws. Students like human
  health more, which is less interesting to me, so I try to balance both (December 23, 2026).
- The local `~/MARKDOWN_BOOKS/` collections for general biology, molecular biology, molecular
  genetics, and cell biology may have useful content at the appropriate course level.

- I really like the Servier icons with beakers and similar lab imagery. Crop and normalize SVG
  content before placing it in slides (December 22, 2026).
- For gels, I would try to bring in the question content and images from BPQ. A lecture is always
  better when it incorporates BPQ problems (December 22, 2026).
- For energy imagery, I like the snap and recoil, and would add an energy burst. I like tracking
  energy flow, including transfer and heat, with lightning bolts for arcs (December 22, 2026).

- Djot is the editable source. In ODP, keep authored slide text editable above transparent
  objects, and keep slide objects movable. Use the natural output from figure tools; labels
  integral to a figure can remain in its image. PDF is for viewing (December 23, 2026).
- I want all my courses to eventually be Open Lecture Content, with BIOL 301 as the higher
  priority. I keep one authoritative set of BIOL 301 slides (December 23, 2026).
- After 15 years teaching BIOL 301, I am tired of my original slides and want a fresh take. Keep
  my unique voice, learning objectives, and active learning (December 23, 2026).
- For BIOL 301, I want suitable NC images kept unless a change improves teaching or reuse rights
  are unclear (December 24, 2026).
- I want our own artwork to teach the concept clearly, use our visual style, and have a distinct
  design. Many earlier drawings looked almost identical to their sources (December 24, 2026).
- I expect almost all materials to be Creative Commons, CC0, public domain, or made by us. I want
  to avoid YouTube takedown notices. My channel is not monetized, and I expect explicit license
  terms to be followed (December 23, 2026).
- I prefer artwork that is more accurate and realistic when the evidence supports the change. Show
  regular and deuterated ice together in one glass.
- Aim to keep generated PDFs under 1 MiB; files with animations may be larger (December 22, 2026).
- Retain original SVGs; use a size cutoff to convert large SVGs to WebP for exports (December 22,
  2026).
- Use the Ferrum Rust CLI with verified isomeric SMILES and the requested projection for every
  explicit 2D chemical structure, including structures inside published textbook figures.
  [Scientific illustration standard](slide-specs/SCIENTIFIC_ILLUSTRATION_STANDARD.md)
- I prefer expanding Ferrum when a molecular drawing feature is missing. Keep atom and bond
  highlights, label spacing, and bond styling in Ferrum (December 26, 2026).
- For Haworth drawings, I prefer a verified sugar code alongside the isomeric SMILES when a code
  exists. Record the ring size and anomer for each cyclic form (December 26, 2026).
- I prefer smaller animated WebPs and aim to keep them clear of the 50 MiB warning, without treating
  that warning as a hard size limit (December 22, 2026).
- Use librsvg's `rsvg-convert` for SVG rendering. Never use Inkscape (December 22, 2026).
- I teach biochemistry with an emphasis on energetics. For animated reactions, start with the
  substrate and let it become the product in place. Leave out the reaction arrow and keep the
  bonds dark (December 22, 2026).
- Keep active-learning activities in my lectures. Use `$vosslab-skills:active-learning-expert`
  for this work (December 22, 2026).

- Use fixed palette hues across figures. Keep a consistent hue and choose from extra light,
  light, medium, dark, and extra dark as the figure requires (November 18, 2026).

- I prefer SVGs without a canvas background so the natural slide background shows through.
  Use tighter crops, including C44, rather than unnecessary outer padding (November 17, 2026).

- For chromosome gene labels, C53 does it best, with C01/C47 second best. Use consistent
  locus placement and distinguish gene regions from chromosome banding and colored sections
  (November 17, 2026).
- Revisit C25, C26, C60 and C63's gene labels and establish official gene-label guidance
  and a shared pipeline (November 17, 2026).

- Add the rendering date/time, including seconds and time zone, to slide 1 and the final THE END.
  Use small IBM Plex Sans Condensed type that blends into the background and stays clear of
  the ending outline so I can tell whether the deck has been updated (November 17, 2026).
- End every complete deck with a visible `THE END` slide. Slide fragments use the assembled
  deck's closer.

- By "fully formed" I mean condensed chromosomes. Uncondensed, stringy DNA in early
  prophase should use simple paths without the full BPQ polish. Keep SVG files smaller
  (November 17, 2026).

- Reserve `exemplars/` for pre-approved best examples that agents should model. Put corpus
  collections awaiting instructor critique in `prototype/`, outside the growing `_temp/` folder;
  inclusion does not imply approval.

- Keep authoritative color, voice, and pedagogy specifications together in `docs/slide-specs/`;
  other documentation should cross-link to them. Consolidate my established preferences without
  reinterpreting them; BPQ guidance and research supply supplementary ideas.

Working specifications: [slide-specs/COLOR_GUIDE.md](slide-specs/COLOR_GUIDE.md),
[slide-specs/VOICE_GUIDE.md](slide-specs/VOICE_GUIDE.md), and
[slide-specs/PEDAGOGY_GUIDE.md](slide-specs/PEDAGOGY_GUIDE.md).

- Avoid "Down syndrome vs normal"; I prefer "Down syndrome vs wildtype." Check posed
  questions as well as explanations, so the wording does not classify people as "other."
- In Genetics 10D, connect the testing sequence to the disorder: Down syndrome, then the
  easy blood and ultrasound screening tests, then invasive diagnostic sampling for a karyotype
  after a positive screen. Keep false positives and false negatives explicit.
- Finish the Genetics 10D content, including CVS/PUBS, before the Iceland video. Leave space
  afterward for parental choice vs eugenics, then the NYTimes testing-too-much discussion.
- Introduce companies advertising eye-color selection and ask what else students would consider:
  other diseases, ADHD, or athletic ability.

- Ground my voice guide in evidence from my established slides, with exact examples and sources.
  Distinguish what the slides demonstrate from my stated preferences and editorial suggestions.

- Git and GitHub are always outside manager scope. I handle all version-control operations,
  including staging and unstaging. Managers build slides directly from the working tree.

- Never embed raster images in vector art. Keep original or owned raster images in separate WebP files.

- I only track content I own. Reserve WebP for images I own and keep PNG files out of Git.
  Keep third-party JPEG and PNG files local in their original format. I prefer quality-90 WebP
  for its smaller size and similar quality.

- For my classroom lecture slides, keep the supplied third-party visuals in local builds.
  I consider the teaching purpose and keeping copies untracked and unpublished part of my
  fair-use rationale. See [Fair use in classroom slides](CLASSROOM_SLIDE_FAIR_USE.md).

- Use 90% HSL lightness for the ultra light course color, retaining its hue and saturation.

- Keep an extensive, reusable recipe in `docs/` for future talking-point slide builds,
  covering best practices, tools, organization, and the input files.

- Implement queued messages and finish their requests. Do not depend on feedback questions;
  I may never see them. Use the recorded guidance and available evidence to complete the work.

- Use `source source_me.sh && python3 ...` for Python commands, including SVG work.
  Follow [REPO_STYLE.md](REPO_STYLE.md) as the master repository guidance (November 17, 2026).

- Retain tests enforcing Djot syntax and authoring guidelines even when their exact assertions
  would otherwise look fragile. Tests must not force implementation to stay in monolithic files.

- Keep bytecode caches visible to detect agent mistakes; do not add a `__pycache__` ignore rule.
  Honor the bootstrapped Python environment when running checks.
- Use `pyflakes` and focused pytest checks in the bootstrapped environment; keep validation
  bytecode-free (November 17, 2026).
- Phrase task briefs positively, naming the actions and tools needed for the work. Positive
  instructions plus omission of irrelevant tools work best for small models (November 17, 2026).

- Keep source provenance portable instead of embedding machine-specific absolute paths.

- Divide overly long files cohesively by responsibility instead of trimming them to pass
  the source-file line limit.

- Keep Biotechnology Djot folders inside their corresponding `LECT##/` folders.
- Delete obsolete Djot assets along with their obsolete source copies instead of saving
  another `old/djot_assets/` folder.

- Remove obsolete retired slide sources once their replacements are accepted; preserve the
  meaningful history in documentation rather than keeping duplicate source files.

- I must be able to select and copy PDF slide text, including framed bookends, definitions,
  sections, THE END, and reference slides. Decorative borders must not block selection; outline-only borders should have no fill.

- Use black table-header text on light course-colored backgrounds.

- For tables, "When in doubt, use the default." Declare a shared table style and start with its
  defaults. See [the table authoring guide](slide-specs/TABLE_AUTHORING_GUIDE.md).

- Use comfortable default table-cell padding, center all table headings, and vertically
  align table-cell content in the middle.

- Frame three-gene order as three choices: choose the middle gene. Show that reversed
  orders represent the same map.

- Color the three-point testcross procedure like the LECT07 chi-square steps, and repeat the
  matching colored roadmap before starting a new problem. Preserve colored text during conversion and explicitly check that preservation in the conversion checklist.
- LECT08D and LECT08F must use the same canonical six-step three-point testcross slide and
  identical colors throughout. Reference the shared slide rather than maintaining separate copies.
- Use black procedure-roadmap titles so attention stays on the colored steps. Repeat the shared
  six-step slide at gene-pair transitions, before new practice problems, and when returning to genotype summaries or distance calculations; do not limit it to the initial introduction.

- Handle detected runts automatically by pushing more words onto the final line when useful.
  Preserve wording, styling, and font size; prefer balancing line breaks over manual rewriting.

- Use a thin, angular frame with matching diagonal breaks at opposite corners for bookend
  and definitions slides. Preserve the reference image's symmetry, use one course hue with light/dark variations, and keep the frame out of the content area. Accents are welcome; omit the earlier arbitrary thick corner segment.

- Use Title Case for all slide titles. This is the general slide-title rule, not a special
  treatment for Learning Objectives or Key Takeaways. Preserve standard spelling of acronyms, proper names, gene symbols, and scientific notation.

- Keep bookend and definitions frames and accents in the selected course hue. Saturation
  and lightness may vary for visual emphasis and contrast; avoid unrelated accent hues.

- Use one dedicated `bookend` layout for both Learning Objectives and Key Takeaways.
  Give these lecture bookends similar visual attention. Use a dedicated `definitions` layout that enforces term formatting and gives definitions a recognizable frame.

- Use straight ASCII quotation marks and apostrophes in Djot text. Write a plain apostrophe
  instead of `&#8217;`; normalize literal curly quotes and their numeric or named entities.

- Use `@speaker-notes` as presentation note cards for lecturing, with speaking prompts,
  explanations, and reminders useful while teaching.
- Keep citation research, data provenance, and slide development notes in a separate file
  beside the decks. See [slide development notes](slide-specs/AUTHORING_GUIDE.md#slide-development-notes).
- Give Python recipe docstrings room to explain the motivation for figure choices and the
  assumptions behind them.

- Ignore runts when the font is at its maximum size and the paragraph is the final displayed
  paragraph of its text block. Keep title-wrap and URL-width checks active.
- Run the Djot audit on Genetics LECT08 and reduce warnings with simple changes.

- Build a Python Djot auditing script, prioritizing title line wrapping and runt checks.
  Keep lecture-quality checks in the audit rather than making lecture wording a pytest gate.

- Avoid single-word final lines in generated learning objectives; aim for final lines at least
  one-third of the text width. Generated objective wording may be shortened or lengthened for this purpose. Preserve instructor-authored wording unless changes are separately authorized.

- In LECT08, place raster figures directly and use native Djot for any added labels. Labels
  can sit outside the image. Keep slide titles, captions, and surrounding text native.

- Managers must follow the [slide conversion checklist](SLIDE_CONVERSION_CHECKLIST.md).
  Keep its items concrete actions with verifiable results; keep broader content policies here.

- Keep Lecture 07B's intro and miscellaneous material, including peer evaluation, in the main
  file. Split Three Ideas, One Great Idea, Shark Tank, and Executive Summary into chapter files; allow one hidden flag to hide the entire One Great Idea section.  Number these chapter files `lect07b1-`, `lect07b2-`, `lect07b3-`, and `lect07b4-`.

- Source slide animations should flag conversions that lose a question/answer reveal. Make the
  importer fix durable rather than repairing only Lecture 06D slide 36.

<!-- VENDORED HEADER: START --> Record the durable guidance Neil Voss states, or approves for preservation here, in his own words: first person or close paraphrase, one to three lines per bullet. Material he supplies as a source may
inform [DESIGN_DECISIONS.md](DESIGN_DECISIONS.md) once it is settled, and an entry of uncertain origin belongs there too. Rules: [REPO_STYLE.md](REPO_STYLE.md).  [PROPAGATED HEADER - ENTRIES BELOW ARE YOURS] <!-- VENDORED HEADER: END -->

## Content titles

- I prefer slide titles to fit on one line, leaving more room for the content.  - Remove textbook figure identifiers such as `Figure 15.12`, `Figure 15.UN01`, and `Fig. 17-4`
  from converted slides, including headings, captions, citations, and editable diagram labels.  They are textbook-slide artifacts. Preserve the useful explanatory caption and diagram content.

- Subsection backgrounds should be a variation of the course-dependent section color.
- Keep divider backgrounds recognizably course-colored, with the original course hue and saturation.
- Use section and subsection dividers often in the BIOL 301 writing decks. About six slides is
  a reference for the median gap. Shorter gaps are welcome where the topic or activity changes.
- Define dark, medium, light, and ultra light course colors. Keep the steps from black through
  dark, medium, and light to white at least 2:1, aiming near `21**(1/4)` (2.14:1).
- Use my November 10 `section_headers.odp` / `section_headers.pdf` as the appearance reference.
  Their colors are guesses; use the measured course colors.
- Keep slide text editable in Djot. Decorative shapes are an implementation choice; my LibreOffice
  shapes demonstrate the appearance I want using the tool available to me.
- Sections use dark color, white text, and a rounded frame. Subsections use an extra-light center band,
  medium top/bottom, and black text. Subsubsections use a dark center panel, light edges, and
  white text.
- Use an ultra light center hexagon and dark corners for the open-ended `question-ask` layout,
  with dark red question text. Use ultra light cover cards,
  a medium-to-white header gradient, and dark end slides with ultra light THE END text.
- Use question-ask slides sparingly: a divider-like card with a question to ponder. Genetics
  Lecture 04H slide 5 and Lecture 06D slide 43 are examples. Icebreakers use the separate `prompt`
  layout with a colored prompt and required dark supporting examples.

## Labeled diagram reconstruction

- Evaluate raster-to-SVG replacements directly at their intended display size whenever possible.
  Keep the drawing checks simple; use Djot-to-PDF only when a specific consumer concern needs it.

- I ignore SVGs with copyright information for a reason. Preserve that protection when
  adding tracking exceptions.
- We need a better way to distinguish drawn SVGs from SVGs containing images, because
  the images are typically copyrighted.

- Refresh 09H's images when I update the ordered-tetrad generator visuals. Add an opening
  definitions slide for FDS, SDS, and spore.

- In 09G, cover the unused gene while comparing a pair. Keep the main parental-ditype
  row highlighted across pairs: its genotypes and count do not change.
- Show a whole page of my handout on the Your Turn slide. I like visuals.  - In 09G, keep the bottom-right distance table the same size through slides 11-15,
  20-24, and 29-33. Give the handout page on slide 39 a visible page outline.

- Make classification answers large; separate question/answer slides are fine instead of
  animation for this content. Use my better colored tetrads in the crossover figures.
- Keep PD gold, TT magenta, and NPD green through the tetrad formulas and examples.
  Check 09F and 09G for the same presentation issues as 09E.
- We do cover unlinked tetrads, even when the example comes later in the deck.

- Stretched images are a pet peeve; I cannot tolerate them. Preserve image proportions.
  Use the generator's ascus artwork in 09D.

- Use the ordered-centromere problem generator's existing ordered-tetrad artwork in the slides.

- When the export path cannot put SVG tetrads in table cells, use a whole-table SVG builder.

- For a vector figure, keep its artwork and associated labels in the SVG. Keep slide titles,
  captions, ordinary prose, and surrounding layout in native Djot.

- Implement the LECT08B source-6 Punnett-square cover relative to its image content, so the
  box follows the image and disappears on click.

## Equation pipeline

- Build better conceptual bridges into the tetrad equations. Keep my voice and break the
  concepts into small pieces.
- The centromere connection for unordered tetrads is not needed. Cover ordered tetrads and
  their centromere connection, with a worked problem from the ordered-centromere generator.

- Editability inside ODP/PPTX is not a repository requirement; keep equations editable in Djot.  - Use rich LaTeX math syntax with MathJax-to-SVG rendering. Genetics LECT07C, with its many
  binomial expressions, should be the target example.
- Remove mixed inline SVG support. Keep standalone equations and equation-only bullets;
  use native Djot formatting for ordinary text.
- Treat permanent tests as liabilities as well as assets. Use the checklist in
  `PYTEST_STYLE.md`; keep one-time implementation checks separate, and remove tests when in doubt.

## Slide 1: title slide

- Use one cover format across courses. Put the lecture number and letter or the course code
  above the topic, optional chapter, instructor, and date when applicable. Keep taglines
  and vertical bars off covers.
- Use the lecture date with the year on numbered lecture decks. Reusable course decks use
  the course code and may omit the date.
- Include a chapter when it is known. Write "Chapter ##: Slide Deck Topic" on one line, or
  put the topic and chapter on separate lines. Follow the topic and chapter with "Dr. Neil Voss".
- Announcements slides NEVER have chapters. The topic is exactly "Announcements"; follow it
  with "Dr. Neil Voss" and the lecture date.
- Verify known chapter numbers against the relevant BPW course index, rather than deriving them
  from lecture numbers. For genetics, use the [BPW Genetics index](https://biologyproblems.org/genetics/).
- Keep slide 1 text editable above transparent objects in ODP, and title metadata as real text.
  Use a pale, desaturated course-color fill behind the text. If filling it prevents editing in
  ODP, use an unfilled rectangle with a thicker, course-colored outline instead.
- Include parenthesized chi-squared in the chi-square title, authored as `(&chi;^2^)` for editable
  native superscript text.
- Enforce the universal Djot slide 1 format with pytest across courses and lectures.

## Exam and quiz schedule

- On the quiz/exam dates slide, show past assessments in light gray and later assessments in
  black. Use the same Red Dark `#D40000` for current and next-class assessments in Genetics,
  and for the icebreaker question and other red highlights in the announcements.
- Exam and quiz schedule text is fixed: one "item: date" per line, using abbreviated month and
  day, such as "Quiz 1: Sept 22". Change only status colors; do not add "completed", descriptions, combined assessments, or mixed bolding. Put a long schedule URL in `@citation`; reserve `@speaker-notes` for presentation note cards used while lecturing.
- Keep the exam and quizzes list and positions stable. Use color to distinguish past dates,
  current and next-class assessments, and later assessments.

- Show the quiz-guidance slides when a quiz falls in the current lecture week or the following
  week; hide the group otherwise. Use the current lecture date and course schedule to decide.
- Keep quiz and exam guidance in course-wide evergreen Djot groups so one `hidden: true`
  or `hidden: false` setting in each weekly master controls the entire group. Use `genetics/evergreen/` for Genetics and explicit `repo:` includes, rather than copies under LECT08.
- After the weekly agenda and chosen icebreaker, share the constant opening material, including
  the YouTube channel, contact information, textbooks, course links, grading explanations, and assessment policies. Keep weekly agenda content, icebreaker and podcast episode selection, assessment status colors, and dated deadlines in the weekly master.

## Course links and evergreen announcements

- Keep subsection dividers bilaterally symmetric, with an extra-light center band and equal medium-color
  regions at the top and bottom, following the November 10 reference.

- Remove the obsolete Gmail-account warning from my contact slide; that issue was in 2019.
  Preserve the purple anonymous-form option and hanging bullet indents. Email addresses
  should be italic and styled as clickable links, like URLs.

- BIOL 480 Biotechnology has a course Zoom link, unlike Genetics and Biostatistics. Include
  the class Zoom link and headphones/earbuds reminder in Biotechnology announcements, and
  preserve its course-specific Zoom guidance in the announcement-deck guide.
- Use my established slides as the wording model for talking-point guidance; the syllabus
  manager made prose changes I have not cleaned up. It is 90 seconds in Fall 2026 because the
  class is smaller. Discussion Marks were dropped because some students attend face-to-face.
- Keep visuals in the Zoom name reminders and optional textbook slide. Use the shared genetics
  contact slide. Include the three historical film-course schedules as movie-content examples.

- Put a Veridian Dynamics subsection transition before its episode slide. Make section and
  subsection dividers visibly distinct; their previous treatments were hard to tell apart.

- Give course slides nested bullet hierarchy rather than a flat list. Use a textbook-cover
  image for BCHM 355/455, using the LibreTexts image I supplied (November 5, 2026).

- Use my November 5 Course Finder listings for Spring/Summer 2027 logistics: biochemistry
  lecture Thursday 2-4:30 p.m. (SCH 612), lab Tuesday 10 a.m.-1:55 p.m. (SCH 550),
  and film Tuesday/Thursday 6-9 p.m. on Zoom, July 6-August 9. Preserve the course descriptions.

- The working guide for `lect##a` preparation is [slide-specs/ANNOUNCEMENT_DECK_GUIDE.md](slide-specs/ANNOUNCEMENT_DECK_GUIDE.md). This section records the instructor's stated preferences; the guide assembles them into the current weekly workflow.

- Canonical announcement order: title, agenda, weather, icebreaker, Next Week, Informational Slides,
  YouTube channel, Stump the Vibe Coder, Discord, office hours, contact, anonymous messages, Course Content, textbook, Syllabus Links, PREVIEW Slides, Grading and Assessment, Assignments/Quizzes/Exams, Graded vs Total Percentage, Quiz/Exam
  schedule and policies, Exam when needed, Quiz when needed, Weekly Assignments, General Announcements, spring registration when needed, evaluations in their display period, Natural Science Club (hidden for now), then THE END (November 3, 2026).
- The three main sections are Informational Slides, Course Content, and General Announcements.
  Title, agenda, weather, icebreaker, and Next Week are before the first section. Informational Slides contains YouTube/STVC and contact information. Course Content contains textbook/syllabus, Grading and Assessment, Exam/Quiz overview,
  Exam, Quiz, and Weekly Assignments. Use subsection dividers for these course groups and for registration, evaluations, and club under General Announcements.
- Keep the original opening order; registration belongs after course logistics.  - Weekly announcement decks have not always been aligned; missing items often reflect
  forgetting them, not an intentional alternate structure. Apply the consistent template going forward while keeping seasonal groups conditional.
- Put a Next Week slide after the icebreaker, focused on work due and what
  happens in class the following week. Use the current course schedule; do not invent events.
- Keep the major announcement sections guiding the deck. Put Quiz 5 Vote at the normal Quiz
  position under Course Content, and movie selection under General Announcements, with subsection
  cards. Participation order does not mean putting all activities at the front.
- Keep my voice in agenda slides. Use slide-deck titles and a few words for topic labels,
  such as "Natural selection". Match my original agenda examples.
- For new live teaching text, use concise statements, phrases, and labels; I do the talking.
  Short complete sentences are fine. Target LLM-authored additions in a voice review; preserve
  my established prose and first-person wording as the baseline.
- Use color for meaningful distinctions. Keep announcement explanations in regular dark type;
  use spacing and hierarchy to make them readable, with the original contact-method colors.
- Generate every new movie slide in Movie Slide Maker and include its native Djot and poster. Follow the
  [Movie Slide Maker workflow](slide-specs/DJOT_SLIDE_SYNTAX.md#movie-slide-maker-pages).
- Keep Djot as the authored slide source. Convert legacy ODP and PPTX decks to Djot before reusing
  their slides in a build.
- Textbook placement can be informational/syllabus or course-content/logistics; neither is a
  correctness failure. The current shared Genetics group places it under Course Content.
- There is no fixed historical Exam/Quiz order. Prefer assessment overview, Exam, Quiz,
  then Assignments for consistency, rather than treating the reverse order as an error.
- Discord signup and Student Profile assignments run until September 21 in fall and February 14
  in spring; hide their assignment reminders afterward.
- Biotechnology has a special Veridian Dynamics ending: retain it after general announcements
  and before THE END in the announcements deck. It closes announcements, not the lecture;
  leave Veridian Dynamics off the agenda. Use the local film transcripts to give its slide flair.
- For Fall 2026 Biotechnology Lecture 10, the individual projects are complete. Adapt the
  prior-year group guidelines using the current syllabus schedule.
- Use my original ODP language and formatting for the group-project slides; use the syllabus
  for the timeline. Restore my color, emphasis, hierarchy, and visuals instead of walls of black text.
- Roll out group-project details as needed. With presentations a month away, hide the finer
  presentation details; the current focus is group formation and the group vision form.
- For now, show only that the group presentation exists, its point value, and its date.
- Selecting the group project means completing the Company Vision Report (Form). Both are due
  November 19, 2026; December 3 is too late.
- Enrich the talking-point slides with more useful images from the annual student decks.
  The instructional content is fine; improve the overly plain visual presentation while preserving it.
- Put each talking point's complete questions on one setup slide after its subsection, then content.
  Smaller text is okay there; use the Key Takeaways frame to make the questions stand out.
- Use question-answer layouts for the Discovery or Invention guessing game, and the movie layout
  for Dark Waters. Keep low-quality images in regular panels rather than enlarging them.
- Use the successful Set #4 approach for Set #5: combine the Fall 2021-2026 student material
  with my expanded instructor ODP, using the 37-topic 2026 list to control coverage and order.
- General Announcements rarely has more than one active topic: Graduating Students in the first
  two weeks, registration midsemester, evaluations at semester end, and one-off events such as campus seminars when relevant. Natural Science Club remains hidden for now; the instructor has not decided how to bring it back since COVID.

- Use root-level `evergreen/` for reusable slides used across courses, and `shared/` for
  dated material used across courses such as StVC episodes. Keep course-specific reusable
  slides in that course's `evergreen/` folder.
- Put weather story graphics in `shared/assets/weather_story/` and keep the caption and
  citation in the lecture deck.
- Keep `icebreakers.yaml` and similar reusable teaching content in `evergreen/`.

- Spring registration slides are evergreen. Show them roughly October 15 through December 1,
  including in Genetics 09A and 10A.
- I mostly teach seniors and graduate students. Give only the first registration day; students
  can look up the registration date that applies to them.
- Point students to the Registrar and Course Finder for registration. Do not assume which
  registration system they use. The Course Finder is https://banner.roosevelt.edu/ssbprod/bwskzenr.P_CourseFinder.
- Keep my original spring-registration wording and the Registrar/Course Finder links;
  do not expand it with new advising instructions.
- Include a summary of all my upcoming courses and an individual slide on each in the
  shared spring-registration group (November 3, 2026).
- The individual upcoming-course pages should give students a sense of the course's structure
  and content. Preserve those descriptions instead of reducing each page to scheduling details.
- I generally teach the same courses every year; mostly change the year to 2027 and also
  list my summer course.
- BCHM 355/455 Biochemistry Lecture: Thursday afternoons, 2-4:30 p.m. (November 5
  listing supersedes my earlier 1:30 start), face-to-face Schaumburg. BCHM 356/456: face-to-face Schaumburg, less structured and more independent study-like (November 3, 2026).
- I am probably teaching BIOL 301 this spring as a third course, but it is not locked down yet.
  Mark the teaching assignment as tentative in course announcements.

- A prior lecture's announcement deck copied into a new lecture folder is a starter for the
  new weekly A deck. Do not keep that starter or its unused extracted assets in the new folder.
- Announcement conversions usually start with the most recent current-year deck, even if it
  is from an earlier lecture, plus the target lecture's prior-year deck. Use both as starting points.

- Evergreen content is used across courses or across more than a single week. Tetrad content
  is for a single lecture; keep it with Lecture 09, including the repeated procedure slides.

- Support `@citation` on all slide layouts for URLs or article citations in smaller condensed
  text at the bottom. Normal layouts keep their full space; citations use the bottom margin.
- Put very long URLs in `@citation` when they crowd slide content. Keep the complete URL
  visible and clickable, following the instructor-edited Genetics LECT08 announcements.

- Use a YouTube slide generator with the existing StVC-style `big-image` layout: thumbnail,
  title, and visible clickable full `https://www.youtube.com/watch?v=...` URL.  A separate layout type is unnecessary; there is room for the full URL.

- Course Zoom and Discord URLs are not on the syllabus; include the actual course URLs in the
  student slides. Only Biotechnology has a Zoom meeting this semester (Fall 2026).
- "I do not record unless I am connected to Zoom." Follow the course-evergreen Class Zoom
  slide with the shared recording reminder.
- Show the full clickable join URL, meeting ID, password, and phone QR on Class Zoom.
- Fall 2026 Genetics meets in person. Keep event and office-hours Zoom details where they apply.
- Fall 2026 Genetics students take the individual quiz in class, followed by the optional group
  attempt in class. The pre-class individual attempt is for remote Zoom courses.
- Use assessment-recovery rules based on questions viewed only in remote Zoom courses.
- Use Blackboard for Genetics assignments.
- Any URL for the course should be in the slides. The slides are generally available only to
  students, and we already give them QR codes. Keep the URLs visible and clickable alongside the QR codes; do not substitute "The sign-up link is available on Blackboard."
- Store private Discord and Zoom URLs in ignored root `course_links.local.yaml` and import
  them into slides with `{{course_url:key}}` references, keeping the configuration out of GitHub.
- The YouTube channel slide must include a visible, clickable link to Dr. Voss's channel.  - YouTube URLs, including Dr. Voss's channel, and other public course links remain directly in
  tracked Djot sources; they do not need private configuration.
- The opening "Discord Server" slide is evergreen and stays in the deck. After the signup
  deadline, hide the Discord signup assignment; retain it for reuse rather than deleting it.
- Carry the first weeks' assignments, including Student Profile and Discord signup credit,
  forward as hidden slides after their deadlines. Keep separate includes for visibility control.
- Student evaluations run for two weeks and close on the Sunday before finals week. Announce
  them in lecture slides the week before they open.

## Robustness and simplicity

- This codebase is pre-production and has no users. Improve foundational schemas, contracts,
  abstractions, and ownership boundaries when that produces the stronger long-term design.
  Update callers directly and remove obsolete interfaces instead of retaining compatibility pointers.

- Builds must work without a `.git` checkout. If `git rev-parse` is unavailable or fails,
  use the current working directory as the project root.

- Focus on important issues, not bikeshedding. Address the highest-impact risks first.
  Spend review time on correctness, maintainability, validation, and delivery.
- Robust software continues to function despite imperfect inputs, data, state, or behavior.
  Handle imperfections according to context and impact; recover gracefully to preserve useful operation whenever possible.
- Apply KISS aggressively: prefer the smallest coherent design that satisfies actual requirements
  and known failure modes. Mechanisms, abstractions, policies, state, and tests must solve a demonstrated need. Complexity must earn its place.

## Test maintenance

- Audit all gates and remove those without a demonstrated need. When in doubt, remove the test
  or gate; this overrides older repository policies requiring the removed checks.

- Treat permanent tests as liabilities as well as assets. Protect intentionally stable, important
  behavior that could regress; prefer contracts over implementation details. When in doubt, remove.
- Keep one-time tests outside the permanent suite and out of Git in `tests/_temp/`. Promote them
  only when the behavior deserves lasting protection.
- Ground gates in actual needs; avoid arbitrary thresholds, exhaustive matrices, and byte or pixel
  equivalence unless the product depends on them.
- New gates need a failure plan: failure must lead to a decision or concrete recovery action.
  If it would not change the implementation or identify a real correctness problem, remove the gate.
- A different tool version alone must not stop working software. Require version gates only for
  demonstrated compatibility needs.
- Apply the permanent-test checklist in [PYTEST_STYLE.md](PYTEST_STYLE.md). Separate one-time rebuild
  checks from permanent tests; temporary checks must not become permanent without earning their place.

## Slide authoring and conversion

- I teach fast-paced, flip-book-style lectures, spending about 20 to 30 seconds per slide.
  I tend to use lots of slides at that pace.
- I want a visual, table, interactive question, or something students can do at least every
  four content slides. Skip headings when counting. Two text slides, a heading, and two more
  text slides count as four. [Pedagogy guide](slide-specs/PEDAGOGY_GUIDE.md#choose-a-visual-that-does-work)
- See [HUMAN_SLIDE_GUIDANCE.md](HUMAN_SLIDE_GUIDANCE.md) for slide-writing advice,
  conversion review, and teaching voice.

## StVC office-door flyer (2026-10-28)

- Make a standalone printable PDF for an office door. Lead with Dr. Voss' Stump the
  Vibe Coder podcast. Use existing episode thumbnails featuring the hosts to show the show itself and their collaboration. Restore the portrait from `~/nsh/syllabus/` to reinforce the personal invitation, keeping "Stump the Vibe Coder" dominant.
- Use the human's invitation: "Check out Dr. Voss' podcast!" and "We use AI LLM agents
  to make science and biology games you can play. Watch us build them and see what happens!"  The podcast is about people experimenting with AI together.
- Invite participation: "Join us live on YouTube!" followed by "Wednesdays, typically
  around 8 p.m. Central." and "Scan to watch us live, or catch up on past episodes."
- Enlarge the main QR when space permits. Prefer more photographic host thumbnails;
  the "Science Throws Hands" thumbnail is more cartoonish than the human likes.
- Preserve the approved podcast/game balance and two-by-two game section. Recompose
  the podcast through alignment, grouping, spacing, and natural text wrapping: invitation and dominant title lead into the description, livestream information, and QR. Keep the episode thumbnail relatively small and the portrait
  recognizable but secondary.
- Use mixed-case Atkinson Hyperlegible Next for surrounding text and stylized SVG
  wordmarks for game identities. Preserve original logo proportions.
- Include Ms Taq Man, Plaque Attack, Isp & Pac: Bad Cell Day, and Steroid Quest from
  `/Users/vosslab/nsh/TYPESCRIPT`. Plaque Attack replaces the early Fold Spacer choice.
- Put the YouTube logo inside the prominent main QR. Smaller game QR codes may be
  1 to 1.2 inches square, with colors from [COLOR_PALETTE.md](COLOR_PALETTE.md).  Remove logos from the game QR codes: the tiny images add noise.
- Treat the games as miniature advertisements, with compelling artwork and short hooks
  explaining the experience. The evergreen podcast receives at least half the page; the four recent games together receive at most half. This supersedes the earlier request for roughly 60% games. Recompose the page rather than simply resizing rows.
- Explore genuinely different visual concepts through independent designers and reviews;
  the previous flyer is a content reference, not a layout template.
- Design primarily for physical printing: predominantly white, generous negative space,
  no large solid-color fields or filled card backgrounds. Use typography, borders, small accents, and illustrations to distinguish games.
- Adapt source SVG fills and strokes for light backgrounds, preserving recognizable game
  identities. Prefer intentionally composed action scenes over copied dark landing pages.
- Make game wordmarks intentionally light-mode: strong filled lettering, without the
  pale outlined lettering inherited from dark-mode logos. Improve the games' personality and appeal while reducing their footprint.
- Judge by whether a passerby would stop, look, and try a game; layout organization alone
  does not meet the brief. Inspect Letter-size rendering and verify QR functionality.

## Illustration script organization

- I want precise SVG artwork with consistent viewpoints and clear line hierarchy. Preserve
  experimental and 3D evidence. Simplify teaching mechanisms at the course level.
  [Scientific illustration standard](slide-specs/SCIENTIFIC_ILLUSTRATION_STANDARD.md)
- C28 is exemplary; the only addition I want is our white zigzag for joined chromosome material.
  I am considering a differentiability requirement because C18, C30, and C57 have awkward corners.
- Use consistent recipe names for slide-specific SVG illustration scripts.
- Keep lecture-specific artwork code with its lecture; keep shared drawing tools in `svg_tools/`
  (guidance from before SVG authoring moved to [SVG Creative Tools](https://github.com/vosslab/svg-creative-tools)).
  and repository development utilities in `devel/`.

## General icons

- For general icons, I prefer Font Awesome.

## MathJax minimum version

- Require `"@mathjax/src": ">=4.1.3"`. Agents keep putting back `"@mathjax/src": "^4.0.0"`;
  do not restore that older range (November 3, 2026).

- Do not allow vulnerable xmldom 0.9.10: require `@xmldom/xmldom >=0.9.12` across the
  dependency tree, not only in the current resolved lockfile (November 3, 2026).

- NEVER repeat an icebreaker in the same course semester, including reworded repeats.
  The manager must check the whole semester. If no fresh prompt can be found or verified,
  I would rather have a visible REPLACEME placeholder with `@replaceme` than a repeat.
- REPLACEME slides are always acceptable. Do not treat them as build failures (December 23, 2026).

- Agenda content must be grouped under its chapter. Genetics LECT11 groups Gene Trees,
  Gene Tree Group Activity, and Evolutionary Time under Chapter 11.

- "Next Week" means the next week of class. Keep a relevant break/no-class reminder,
  then focus on the next class meeting; omit later deadlines and exam dates.

- Use the original `genetics/**/lect??a*.odp` agenda slides as references for grouping
  and wording. ARTIFACTS was a folder in another repository.

- Use compact weekday/time labels such as "Wed 2:30-3:30pm" on Office Hours.
  Make the days and times stand out above the room and Zoom details.

- Keep homework off the agenda. Retain a quiz-status reminder when a quiz has moved
  from the previous schedule, as with LECT11's "Today: No Quiz".

- On Syllabus Links, keep the content labels flat and put the URLs on bullets.
  URLs should automatically be condensed and clearly smaller than ordinary text.
- Use an outline on the next-class slide: topics, quiz, and homework due at that meeting.
  Keep the break reminder and omit deadlines from later weeks.

- On Exam and Quiz Schedule, make an assessment red when it is at the next class
  meeting, including across breaks. LECT11 Quiz 4 on December 1 is red.

- Movie-slide conversion must preserve its character: popcorn/tomato rating marks,
  score highlighting, and source formatting, alongside the movie text and poster.

- Upcoming-course slides use course colors: Biochemistry Lecture purple, Biochemistry
  Lab red, Cellular and Molecular Biology blue like Genetics, and Biology and Ethics
  in Film a slightly darker purple than Biochemistry Lecture.

- Preserve original instructional images and visual character during slide conversion,
  especially annotated tree rotations and Khan Academy figures. Plain replacement
  trees must not reduce teaching quality; restore original content when time is limited.
