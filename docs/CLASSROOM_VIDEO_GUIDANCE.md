# Finding classroom videos

**What would students miss if the instructor taught the planned lecture without this
video?** Compare each candidate with the lesson at its proposed placement. Skip it
if the only change is who explains the material. For example, the slides show how
phase contrast works. Watching the same live cell switch from brightfield to phase
contrast lets students see which internal details become visible.

The goal is to find **one video worth adding**. Expect the instructor to reject all
ten most days. Give each search your best effort. When the strongest lead falls
short, use its weakness to guide another search. For example, if an interview barely
shows a movement test, look for footage of the test itself.

Keep every existing selection. Start with a question students still
need help answering, or an idea they have yet to see in action.

An LLM agent reads the lesson, identifies gaps, invents search angles, reviews evidence,
and explains the choices. The tools collect references, metadata and captions. Only the instructor
chooses what goes into class.

## Prompt for an agent

> Use [CLASSROOM_VIDEO_GUIDANCE.md](CLASSROOM_VIDEO_GUIDANCE.md) for COURSE, LECTURE.
> I'll probably reject all ten. Give me your best chance of finding one worth using.
> Read the day's teaching sequence and check existing videos first. Tell me which ideas
> lack video coverage. Search the most important gaps first. Try different ways
> to address each gap and look beyond my familiar channels. Gather a broad pool,
> then [screen in stages](#screen-in-stages) before building slides. Aim for about
> 10 choices, up to 15 if worthwhile and fewer when strong fits are scarce.
> Include one direct teaching choice and leave room for a good
> tangent. Prefer complete videos with over 5 and under 15 minutes of useful playback.
> Show both playback and total class time. Add 1:30 for each switch to video.
> Suggest visual sequences under 90 seconds separately as animated WebP ideas.
> Favor a presenter, interview or voice-over that adds insight. Skip animations
> and whiteboard videos without spoken explanation. Consider silent lab footage
> only when the visible action alone earns the switch.
> Screen out narrated slide lectures. For each choice, tell me what students
> would miss if I taught the planned lecture without it.
> Reject videos whose main scientific takeaway outruns the evidence.
> Give me the links, runtimes, what each
> adds, and what you actually checked. Review playback or transcripts whenever possible.
> Make a PDF with a visual index and four pages per choice. Keep my current videos.
> Run the `$vosslab-skills:humanizer` checklist on all review text before export.
> Stop for my review.

Replace COURSE and LECTURE with, for example, Genetics and LECT07. Add a topic or a time
budget when useful.

## Find the gaps first

Read the agenda, teaching decks, included fragments, objectives, problems, and speaker notes.
Follow the day's teaching order. Check local movie titles and other references, including
clips the instructor plays without a slide. Run this offline inventory from the repo root.
Use the relevant course folder and omit the movies option if the library is unavailable.

```bash
source source_me.sh && python3 -m slide_lib.find_classroom_videos genetics/LECT07 \
  --movies ~/Documents/teaching/MOVIES/genetics_movies
```

The helper scans the lecture's Djot files for links and video cues. It lists local movie
filenames, including ones without YouTube IDs. Check shared includes outside the folder
and other relevant library folders yourself. An unused fragment or an announcement can
appear in the inventory. An empty result alone cannot establish a gap.

The local collection shows why the topic check matters. Several files are edits of
*Secret of Photo 51*. Count those as versions of one story. The Joan Steitz interviews
in `Molecular_Biology-movies` offer different perspectives on one scientist. Check which
idea each covers. The Theranos reporting and Veridian Dynamics satire in `biotech_movies`
suggest two ways to explore corporate claims. Search related folders across courses before
assuming a subject has no coverage. Keep a filename match provisional until you check it.

**Weigh importance before visual appeal.** Use the instructor's priorities, learning
objectives, practice problems and summary to decide which gaps deserve class time.
If only two minutes were available, which idea would benefit most? Search for several
ways to show that idea before covering a technique mentioned in passing.

In Biochemistry 04, prioritize protein separation and purification. Watching GFP
move through a column connects a change in salt concentration to protein binding.
Thin-layer chromatography (TLC) is a minor topic here. Save colorful TLC demonstrations
for a course where students need to interpret them, such as organic chemistry.

Prioritize sections the instructor expects to teach. Biochemistry 04E (centrifugation)
often gets cut for time. Keep Stanford's paper centrifuge as an optional extra if 04E
runs. Focus discovery on the rest of Lecture 04.

For BIOL 301 Lecture 06, prioritize light microscopy itself. Look for a change in
illumination, focus or filters that students can connect to an observable change in
the image. A film about bacterial shapes can assume students already understand the
microscope. Keep astronomy analogies, VR tours and biographical tangents out of this
slot. Serial TEM sections of the fruit fly nervous system belong with electron microscopy.

Write a short account of what each existing movie contributes. Compare the remaining
objectives with that account. If coverage is uncertain, say what you could check. If
the day is covered, report that and stop. The target is 10 to 15 choices for the
whole day, fewer when there are few gaps or strong candidates.

For example, in Genetics 07, Numberphile already handles zero factorial. The deck also
links to binomial theorem and chi-square material. Check whether students get to *see*
why many different birth orders give the same offspring count. If that idea remains
uncovered, search for a physical demonstration or a puzzle about ordering.

## Screen in stages

Start with many more leads than the instructor will see. For example, a broad topic
might yield 100 distinct uploads, 35 worth reading, 20 worth inspecting visually and
10 to show the instructor. Let the evidence determine the counts. Swap the transcript
and frame passes when a quick look can settle whether a demonstration is usable.

1. **Gather widely.** Run several rounds of searches from different angles. Follow
   promising leads to new terms, people and sources. Pool results across searches
   by video ID. Keep working notes and temporary previews in `_temp/`.
2. **Check the fit quickly.** Match each lead to a lecture gap. Use titles, descriptions
   and runtimes to drop obvious mismatches, duplicate uploads and material already
   taught with a video. Keep plausible leads from unfamiliar channels.
3. **Read for substance.** Find the passage that earns class time. Check the surrounding
   explanation for errors, hype and detours. If captions fail, try the publisher's
   transcript or playback. Record what remains unverified. Apply the
   [spoken commentary preference](#spoken-commentary) before shortlisting.
4. **Check the science.** [Test the main claim](#test-the-main-claim) against the
   evidence. Drop videos that need the instructor to correct their central message.
5. **Inspect the visuals.** Compare timeline thumbnails across the proposed interval.
   Can students see the change from the back row? Drop static slide lectures and
   poorly framed demos. A steady interview can still earn its time through the story.
6. **Compare finalists.** Review competing versions side by side. Check speech, motion,
   pacing and class time. If a major gap still has weak options, search again using
   what the earlier passes revealed. Stop when the remaining choices each add value.
7. **Build the review deck.** Generate Djot fragments and thumbnails only for the
   shortlist. Separate unverified leads from reviewed choices. [Edit the review text](#edit-the-review-text)
   before export. Check the PDF links
   and frame previews before handing it to the instructor.

## What has worked

Use these classroom favorites to understand the instructor's taste. They already have
a place in the collection.

| Purpose | Examples | What to look for elsewhere |
| --- | --- | --- |
| Discussion | CBS News on Down syndrome in Iceland | Reporting that opens a real question about abortion, parental choice and social pressure. Invite reasoning without asking for personal disclosure. |
| Work a problem | Bozeman Science, DNA Fingerprinting and Ordered Tetrads: The Sordaria Cross | A gel or ordered ascus students can interpret before the presenter reveals the answer. |
| Cultural context | 60 Minutes on the Golden State Killer and WIRED on the Impossible Burger | A case or familiar product that gives the science consequences outside the classroom. |
| History | BBC Horizon, Race for the Double Helix and PBS NOVA, Secret of Photo 51 | A discovery story that lets students ask who produced the evidence and who got credit. |
| Science in daily life | Scientific American Frontiers, Cybersenses | Show an unfamiliar technology in action and connect it to a familiar experience. |
| Scientific explanation | Bozeman Science, What Is CRISPR? and Kurzgesagt, Genetic Engineering Will Change Everything Forever | Look for a clear mechanism. Separate demonstrated capabilities from predictions. |
| A silly tangent | Numberphile, Zero Factorial, Weird Al's Bob and Nathan for You, Yogurt Shop | A curious mathematical result, verbal palindromes before DNA palindromes, or an absurd premise with a short route back to class. |

A funny detour can earn its time with a memorable connection. Give the instructor a line
to bring the class back. A discussion or problem benefits from a question students can
answer, explain, or reconsider. Watching alone is fine for context.

## Search beyond familiar channels

Much of the instructor's collection reflects viewing habits from roughly seven years ago.
Search by phenomenon, puzzle, experiment, historical figure, news event or everyday object
before adding a channel name. Try a different angle after inspecting the first results.
A good first search should suggest a more interesting second one.

Look deliberately at the past seven years, especially the last three. Seek smaller creators,
research groups, museums, public broadcasters, professional societies and independent
journalists. Explore older material the instructor may have missed. Aim for two recent or
unfamiliar choices when they earn their place. Treat unfamiliarity as an inference from the
available collection.

Use YouTube or web search. For a quick metadata pass, give the
[helper](../slide_lib/find_classroom_videos.py) your own public search phrases. Replace the
example phrases with ones that address a gap. Keep private course details out of queries.

```bash
source source_me.sh && python3 -m slide_lib.find_classroom_videos genetics/LECT07 \
  --movies ~/Documents/teaching/MOVIES/genetics_movies \
  --query "coin paths same number of heads demonstration" \
  --query "counting arrangements probability puzzle"
```

The finder contacts YouTube only for explicit queries. Each asks yt-dlp for up to ten results. It
prints unranked leads with full links, titles, channels, seconds and upload dates when
available. Each ID appears once. A `known_id` of `true` means the inventory found that ID
in a lecture file or movie filename. Trace the match before deciding. A forgotten local
copy or unused fragment may fill a gap. Leave out videos already used in the lesson.
Check for reuploads, local edits and different videos teaching the same point even when
`known_id` is `false`. Verify missing fields on the
watch page. If search fails, use direct web research. Never infer quality from result order.

## Sources by teaching purpose

Start with the question students need to answer. **This is a starting point, not a
whitelist.** Try at least one search without channel names. An unfamiliar creator with
a clearer explanation or better evidence can be the best choice.

The external reviewer highlighted **AK Lectures** for upper-level biochemistry,
**Be Smart (PBS)** for curiosity and misconceptions, and **PBS NewsHour** for discussion.
These are leads to investigate. The instructor's own preferences follow the directory.

### Concepts and mechanisms

| Teaching need | Sources to explore | What to check |
| --- | --- | --- |
| Explain one idea | Bozeman Science, Professor Dave Explains, TED-Ed | Can students use the explanation on the next problem? Check where an analogy breaks down. |
| Catch up on prerequisites | [Amoeba Sisters](https://www.amoebasisters.com/), Khan Academy, Tyler DeWitt for chemistry | Skip familiar basics unless the class needs that bridge. |
| Trace an advanced mechanism | AK Lectures, [iBiology](https://www.ibiology.org/), MIT OpenCourseWare | Look for a complete explanation of one step in kinetics, metabolism or molecular biology. Check prerequisites and duration. |
| See molecular motion | [WEHI.TV (WEHI Movies)](https://www.wehi.edu.au/wehi-tv/), [HHMI BioInteractive](https://www.biointeractive.org/), Nature Video | Check scale, labels and speed. Tell students which details are modeled and which were observed. |
| Connect physiology to a case | [Ninja Nerd](https://www.ninjanerd.org/), [Osmosis](https://www.osmosis.org/) | Check clinical vocabulary, length and access for students. |
| Connect ideas across a unit | Crash Course Biology, Chemistry or History of Science | Check how many new terms students must track per minute. |

### Problems, methods and evidence

| Teaching need | Sources to explore | What to check |
| --- | --- | --- |
| Work a quantitative problem | Bozeman Science, The Organic Chemistry Tutor, PatrickJMT | Pause before the answer. Check units, notation and whether students can apply the reasoning elsewhere. |
| Interpret data or question a statistical claim | [StatQuest with Josh Starmer](https://statquest.org/), Crash Course Statistics, Numberphile | Look for the biological meaning of a result. Flag extra math or a change in assumptions. |
| Read an experimental result | [Cold Spring Harbor DNA Learning Center](https://dnalc.cshl.edu/), HHMI BioInteractive, university labs | Check that students can see the controls and predict or interpret the result. |
| Show a laboratory technique | QMULOfficial, Bio-Rad Laboratories, New England Biolabs (NEB), [Addgene](https://www.addgene.org/protocols/) | Separate the general principle from product-specific instructions and promotions. |
| Connect biochemistry to bench work | the bumbling biochemist | Look for decisions made during protein purification. Check that students can follow the bench work and read any split-screen figures from the back row. |
| Follow a discovery | Scientific American, Nature Video, Science Magazine, SciShow | Check the underlying study. Does the evidence support the headline? |
| Hear a scientist explain a decision | iBiology, Lasker Foundation, Harvard University, University of Oxford, Big Think | Look for a concrete experiment. Distinguish personal interpretation from consensus. |

### Context, discussion and curiosity

| Teaching need | Sources to explore | What to check |
| --- | --- | --- |
| Hear a firsthand account | iBiology, PBS NewsHour, university oral histories, patient organizations | What did the speaker observe, decide or experience that students would otherwise miss? |
| Reconstruct a discovery | BBC Horizon, PBS NOVA, Scientific American Frontiers | Check the edition, historical framing, credit and claims that have aged. |
| Open an ethics discussion | PBS NewsHour, 60 Minutes, CBS News, VICE News | Check later developments and whose perspectives are missing. Give students a question they can debate without personal disclosure. |
| See biology in the field | National Geographic, Deep Look, museums and field stations | Check scale, geographic context and how far one observation generalizes. |
| Connect science to an everyday product | WIRED, [ACS Reactions](https://www.acs.org/pressroom/reactions.html) | Separate the chemistry from marketing and check simplifications. |
| Challenge an intuition | Be Smart (PBS), Veritasium, SciShow | Identify the prediction students could make before the reveal. Reject a dramatic setup with a weak explanation. |
| Borrow a useful idea | MinutePhysics, CGP Grey, TED, Big Think | Check the speaker's expertise and whether the analogy carries back to biology. |
| Take a funny detour | Open search across comedy, popular culture, wordplay and puzzles | Can you get back to the day's idea in one sentence? Keep the surprise. |

### Instructor preferences

- **Strong starting points.** Bozeman Science for biology, Numberphile when the math matters,
  60 Minutes for context, and PBS/NOVA and BBC/Horizon for science and history.
  For practical biochemistry, include **the bumbling biochemist**. Production quality
  varies, so preview each video for framing, legibility and sound.
  CBS News and WIRED have also worked well.
- **Use selectively.** Kurzgesagt - In a Nutshell can get carried away. Check speculation
  and dramatic claims. Michael Stevens / Vsauce can be wonderfully odd if the detour pays off.
  Check the math load of 3Blue1Brown for biology students. Physics Girl usually takes the
  class too far afield.
- **Skip The Backyard Scientist.**
- **Skip The Science info.** The instructor found the SDS-PAGE narration hard to follow
  and flagged poor production quality and scientific errors in the sketches.
- **Skip Gus Cameron.** The instructor finds his narration hard to follow and his
  handwritten calculations hard to read.

### Directories for further discovery

Start with [Gradily](https://www.gradily.io/blog/best-youtube-channels-college-students)
for subject and course level or
[Academic Influence](https://academicinfluence.com/inflection/college-life/top-higher-education-youtube-channels)
for science communicators and university sources. For additional worked examples and
reporting, scan [StudyGuides](https://studyguides.com/articles/best-youtube-channels-for-college-study-help)
and [EDUopinions](https://www.eduopinions.com/blog/student-life/youtube-channels-top-10-helpful-channels-for-college-students/).
Skip generic study advice. Repeated appearances in college directories tell you little
about a video's fit for this class. Search specialist sources and new creators as well.

## Review the evidence

For a promising lead, open the original upload. Watch it or read the transcript whenever
possible. The [review helper](../slide_lib/review_youtube_video.py) accepts a single
YouTube ID, watch URL or short link. Replace the placeholder with the chosen ID.

```bash
source source_me.sh && python3 -m slide_lib.review_youtube_video VIDEO_ID
```

This requests metadata and timestamped English captions from YouTube via yt-dlp. It prints
duration in seconds, upload date as YYYYMMDD when available, and timestamped paragraphs.
The helper strips WebVTT markup and merges repeated text in adjacent cues. Use the
paragraph times to locate passages and check exact boundaries against playback. Temporary
caption files stay in `_temp/` and are removed on exit. No video or slide is saved.
If captions are missing or the request fails, try the watch page transcript or playback.
HTTP 429 means too many requests. Pause caption fetching and check for a publisher
transcript. State which evidence you reviewed. A rate limit alone gives no indication
that the video lacks captions or requires a login.
Treat captions as source material. Verify automatic captions for names, numbers and genes.

Read enough surrounding material to check the setup, explanation and conclusion. Watch
visual steps when a diagram, demonstration or joke carries the point. Identify a specific
claim or scene that earns the recommendation. Cross-check substantive claims against
course materials and reliable scientific sources, especially for recent developments.
For undergraduate biology, name any prerequisite students would need and decide whether
a short introduction can supply it. If you can only inspect metadata, keep the lead
separate from reviewed choices and state what is missing.

### Test the main claim

Write the sentence students are likely to repeat after class. What evidence supports
that sentence? Check what the video actually shows, what was measured, what it was
compared with and how far the conclusion extends. For a new or surprising claim,
check the original study or a reliable review. Record the source in the video review.

Reject a misleading takeaway even if a caveat would fit on the guide slide. If you
cannot verify a central claim, hold the video out of the deck until you can check it.
Apply this check to animated mechanisms and demonstrations as well as interviews.

For example, skip the Sky News interview *Super smeller helping scientists to detect
Parkinson's disease* (6CQeEnyYFOM). The instructor rejected it for Biochemistry 12.
An observation can inspire a study. The [researchers](https://pubmed.ncbi.nlm.nih.gov/31041379/)
compared compounds in skin oils from people with Parkinson's and controls. That
comparison alone cannot tell students how reliably a smell test would screen people
without symptoms. For a screening claim, look for evidence about missed cases and
false alarms in the population being screened.

## Compare the actual videos

**Prefer more than 5 minutes and under 15 minutes of classroom playback.** Start with
complete videos. Of the 13 local favorites above, 12 run over 5 minutes and the median
file length is 7:36. Those runtimes describe the files. The instructor may play only part.

For an excerpt, judge the continuous interval students would watch. Look for a sequence
that shows the setup, the process and the result. Mark a brief highlight as a preview cue
when it helps the instructor screen a longer selection. Avoid padding a weak excerpt.

**Class time = planned playback + about 1:30 per switch.** A 7:30 video takes about
9:00 of class before any discussion. Two separate 3:45 clips take about 10:30.
Apply the length preference to what students watch, even for a long source video.

From 1:30 through 5:00, explain why the sequence is worth interrupting the lecture.
At 15:00 or longer, explain why the full story needs that much class time.
Below 1:30, the switch takes longer than playback. First consider
an [animated WebP](ANIMATION_GALLERY.md) the instructor can narrate on the slide.
For example, a loop showing two bands separating in a column lets students watch
the faster band emerge again while the instructor explains why. List these ideas
separately from the video count and name the slide and the motion worth showing.
Keep a short video when something essential, such as a firsthand account in the
speaker's own voice, earns the switch. Explain exceptions at either end of the range.

Check the runtime of the linked version.
For a useful excerpt, verify the start and stop against that upload, include enough setup,
and check that the cut preserves the speaker's meaning. Mark transcript-only timings as
provisional. Never invent a timestamp.

Ask **what can this video do that slides cannot do easily?** Look for actual experimental
footage, molecular motion in three dimensions, an eyewitness account of a discovery,
archival footage, a person's experience of a genetic condition or a concept at work in
daily life. For worked problems, look for reasoning students can follow as the
presenter builds the solution.

**When a firsthand perspective would help**, pair a discovery or
scientist's name with "interview" or "oral history". Look for a researcher recalling
the result that changed their mind or a patient describing a decision after genetic
testing. A steady shot of the speaker can work well. Listen or read the transcript
and identify the moment that adds to the lesson. Keep personal experience in context
and check broader scientific claims separately.

**Generally skip narrated slide lectures.** Check frames across the proposed viewing
interval before adding a candidate. A brief title card or a graph interpreting the
experiment is fine. If students spend much of the time looking at static lecture
slides, pass even when the topic matches exactly. The instructor rejected McGill's
*Introduction to Confocal Microscopy* for this reason. For a mixed video, consider
the demonstration alone only if it stands on its own and earns the switch.

Flag dated claims, sensitive content, unclear captions, hard-to-read figures,
jargon and long advertisements.

Play a representative passage at normal speed without captions. Can students follow
the narration and read the labels, numbers and units at classroom size? Compare the
sketches with the lecture figures. Reject misleading diagrams even if the narration
is accurate. When playback is unavailable, keep candidates that depend on these
visuals on a separate list of unverified leads.

Check the proposed interval itself. Look for a change students can follow on screen.
In QMULOfficial's *Protein expression and purification*, 8:45-9:27 shows a gel coming
out of the tank, staining and destaining. The later narrated gel slide duplicates what
the instructor already does. Prefer QMULOfficial for hands-on lab demonstrations.
Skip BioNetwork's recovery excerpt dominated by pans across stills and meter readings.

For a column demo, compare several versions. Favor a landscape close-up with moving
bands large enough to follow from the back row. A strong vertical clip can stay as
a fallback. Flag wasted screen space and judge how much of the frame the action fills.

### Spoken commentary

For a standalone video, look for a person whose explanation, reasoning, experience
or humor gives students a reason to listen. A presenter can appear on camera or
narrate while students watch the action. A steady interview can work especially
well when the speaker has firsthand knowledge.

Skip animations and whiteboard recordings that rely entirely on silence, music,
sound effects or written labels. If a short sequence would help the instructor
explain a point, suggest it separately as a slide or animated WebP idea. A voice
reading labels aloud also gives little reason to switch to video.

Lab footage can earn an exception. For example, watching bands separate in a
real column may show a change students cannot see in the classroom. Explain
what they can follow without narration and why the sequence needs the proposed
runtime. Prefer a short loop when it captures the whole point.

Missing captions or unavailable playback leave speech unverified. Keep such
leads provisional and look for a version with verified commentary.

### Does this need to be a video?

Compare the key passage at normal speed with a freeze-frame, a muted replay and
the existing lecture. Name the simplest format that preserves the teaching point.
Include a short linked preview for the instructor when a decision needs playback.

- **Motion.** Watch the beginning, middle and end of the proposed interval and the
  key sequence. Describe the dominant pattern and any useful exception. Distinguish
  continuous movement, stepwise builds with pauses, cuts between stills, camera
  pans over static artwork and live demonstrations. Reserve "stop-motion" for a
  verified production technique. A change between storyboard tiles could be a cut.
  Record what moves, how often, and what becomes clearer as a result.
- **Freeze-frame test.** A labeled still can show which residues share a hydrogen
  bond in an alpha helix. A turning model earns time when students can follow
  a specific bond behind the helix and see which atoms overlap in the original
  view. Rotation alone proves little. If a short repeated movement does the job,
  suggest an animated WebP the instructor can explain. A stepped animation can
  work especially well when each pause exposes a decision or comparison.
- **Audio quality.** Listen at normal speed with captions off. Sample ordinary
  speech and a passage with technical vocabulary. Judge intelligibility, recording
  noise, volume changes, distortion and competing sounds. Name what students
  might miss. Assess the recording and delivery on their merits.
- **Audio value.** Replay the same passage muted. Identify a specific explanation,
  firsthand observation or sound cue that disappears. Reading visible labels adds
  little. A researcher explaining a surprising result can justify an otherwise
  static interview. Distinguish the value of the words from the clarity of the recording.

Record the intervals actually watched and heard. Use normal playback or an available
authorized file. Keep the storyboard workflow free of media downloads. A transcript
can support a judgment about the words alone. It cannot establish sound quality,
delivery or synchronization. When access fails, mark the missing evidence unrated,
link to a useful spot and say what to listen or look for. Avoid guessing from the
channel, caption availability or number of distinct thumbnails.

For animation, watch the key sequence and name what the motion reveals. The instructor
rejected Cytiva's *Principles of gel filtration and size exclusion chromatography* because
it mostly narrates a static diagram with moving dots. Skip that clip. When you cannot
verify the motion, flag the visual lead for preview instead of endorsing its animation.

Look past thumbnails, views and subscriber counts. Drop candidates whose main attraction is
manufactured suspense, spectacle, sponsorship, unsupported certainty or a sensational claim.
A strong clip should still sound worthwhile when described in plain language.

Choose at least one direct teaching option when there is a gap. Treat formats as
examples, with no required mix. If most results look alike, try another search
angle before settling on the list. For instance, a search about DNA fingerprinting
might turn up ten similar gel demonstrations. Try a forensic case where students
can interpret the evidence. Keep several demos if they still serve the lesson best.
Let a better candidate from an unfamiliar channel beat a familiar name. Explain the choice
in words. A score or channel ranking cannot decide whether the joke or story fits this class.

## Hand off the shortlist

Start with the uncovered topics and what is already covered. Repeat this short template
for each choice. Use "unknown" for missing facts and identify what needs checking.

```markdown
### [Video title](full YouTube watch URL)

Channel | YYYY-MM-DD | MM:SS full runtime

- **Topic and gap** - Lecture concept and the missing example or experience.
- **Content** - Describe the subject, presentation style and typical visuals across the video.
- **Teaching value** - Name what the lecture already shows and what the video adds.
- **Viewing plan** - Full video or MM:SS to MM:SS, playback length and estimated class
  time including the switch. Explain any exception to the preferred duration.
- **Concerns** - Accuracy, hype, difficulty, accessibility, sensitive material or distractions.
- **Evidence** - Playback or transcript, portion reviewed, relevant sources and remaining doubts.
```

Name the best classroom fit, most interesting discovery and any creator worth following.
Stop for instructor curation. Leave the decks and movie library unchanged.

## Instructor review decks

Open the review deck with the course's standard `title-slide` and close it with
`theend` headed `THE END`. Keep both free of choice navigation bars.

Place the visual index immediately after the title in the PDF. Give each candidate a frame from the proposed
excerpt, a short description of what moves or changes, the interval and a link to
its review slides. Flag portrait framing, tiny details and stretches of static imagery
so the instructor can pass on weak matches without opening YouTube. Group alternatives
by teaching purpose. Keep previously reviewed fallbacks separate from the new choices.

Use a separate Djot master. After the index, title the setup slide **Video Search Overview**.
Summarize topics, formats, coverage gaps and evidence limits. Report only counts you
tracked. Save individual assessments for each video's review page.

Keep this order throughout the PDF.
Give all four pages the same choice number and repeat the exact video title on both
review pages. The index already identifies the lecture section.
Carry the [choice color](REPO_COLOR_PALETTE.md#classroom-video-reviews) from the index
through all four page headers. Change color when the next video begins.

1. **1 of 4 - Video**. Include the unchanged generated `big-image` fragment.
   The original link opens the full video.
2. **2 of 4 - Review**. Write for the instructor deciding whether to press play.
   Assume the instructor has never seen the video. Give a short synopsis in five
   labeled bullets. Use full sentences, plain language and ASCII colons (`*Subject:*`).

   - **Subject** names the topic and what the video explains or demonstrates.
     Introduce unfamiliar people, objects and terms before referring to them.
   - **Presentation** describes the creator's approach, such as a researcher
     interview, a hands-on demonstration or a worked problem.
   - **Production value** gives a candid quality judgment and the evidence behind it.
     Consider camera work, lighting, staging, graphics, editing and sound where verified.
     For example, "This looks like a home recording. The wide shot leaves the small
     model in the presenter's hands without a close-up of the important connections."
     "The tube is easy to track" only describes visibility. If you sampled frames,
     judge the visual production only. Leave audio, pacing and transitions open.
   - **On screen** describes the visual format across the proposed viewing interval.
     Say what dominates and what else appears. For example, "The video alternates
     between a talking head and 3D animations of a protein folding. Lab footage is brief."
     Distinguish live footage, models, animation, screen recordings and static slides.
     When working from samples, describe the pattern visible across the frames.
   - **Overall message** states the scientific idea students should take away.

   A timestamp belongs with a viewing decision or on the Frames page. "At 4:35
   the tube forms a loose spiral" leaves the reader guessing what the tube represents
   and how the video looks. Write "A fixed camera shows the presenter bending a
   yellow tube into a model of a folded protein. She and the model share the frame."

   Below the bullets, link the full video or give a timed link and manual stop.
   Show playback and total class time including the 1:30 switch. Keep channel,
   date and review evidence in the footer. A teaching question is optional.
3. **3 of 4 - Lecture fit**. Show the [star ratings](#instructor-ratings).
   Describe the motion and its advantage over a still. Give separate judgments
   for audio quality and audio value. Use `*What it adds:*` to name the experience
   students would miss if the instructor skipped the video. Compare it with a
   specific slide, animation or classroom activity already in the lesson.
   Explain whether the difference merits the class time, including the switch.
   Say when a live demonstration would do the job just as well. A shared topic
   alone gives no reason to play a video. Leave out placement instructions.
4. **4 of 4 - Frames**. Show up to nine uncropped YouTube storyboard frames
   from the excerpt. Select **FRAMES** in the index to jump straight to this page.
   Each timestamp opens YouTube near that moment.

Screen for framing before playback. Across the sheet, can a student in the back row
follow the moving band, see the pipette tip or distinguish the cell boundaries?
Reject poor framing when distance, margins or obstructions hide the teaching point.
Check a closer excerpt before dropping a promising demonstration. Keep the original
aspect ratio. A tight crop would hide the problem the instructor needs to judge.
Storyboard images cannot verify speech, continuous motion or exact cut times.

### Instructor ratings

Give each candidate independent one-to-five-star ratings on the lecture fit
page. Keep the first three together. Give audio its own line. Explain the scale on the overview. Use two
or four stars for judgments between the anchors.

| Category | 1 star | 3 stars | 5 stars |
| --- | --- | --- | --- |
| Topic | A passing connection | A supporting example | Directly addresses a central learning goal |
| Production | Poor camera work or graphics obscure the point | Competent, with visible limitations | Polished filming or graphics make the subject especially clear |
| Added value | A quick classroom demonstration or existing slide does as much | A useful new illustration with some repetition | An experience hard to reproduce in class and well worth the time |
| Audio quality | Important words are hard to understand | Speech is understandable with occasional distractions | Clear, even sound throughout the checked passages |
| Audio value | Mostly repeats visible text | Adds useful explanation | Losing the voice or sound would remove a central insight |

Use filled and empty stars, such as `&#9733;&#9733;&#9733;&#9734;&#9734;`.
Base each judgment on the individual video and the actual lecture. Support the
ratings with the production assessment and lecture comparison. Include the 1:30
switch in the time judgment. Keep ratings separate. Scientific accuracy
remains a prerequisite. Label frame-based ratings provisional, limit production
judgments to visuals and use "Unrated" where evidence is insufficient. For a
verified [lab exception](#spoken-commentary), state "No spoken commentary" and
explain what the action alone contributes. Score any useful lab sounds you heard.
For silence, mark both audio fields "N/A". Never count missing evidence as silence.

### Edit the review text

Before every export, use `$vosslab-skills:humanizer` and its
`references/ai-writing-checklist.md` on the overview, index descriptions, reviews
and lecture fit pages. Repeat the check on any later edits.

Read the review without the title, thumbnail or frame sheet. Can a first-time reader
say what the video covers and picture what the class will watch for most of its runtime?
Check that the visual description still makes sense with all time cues removed.
Does the production verdict explain how well the creator made the video? Does the
lecture fit page give a reason to spend class time on it or a reason to pass?
Read the copy aloud and cut repetition across the two pages.

Compare the edits with the draft and the evidence. Preserve exact video titles,
attribution, numbers, time cues, links and uncertainty. A sampled frame cannot tell
you how the narration sounds. Keep the original generated video slide intact.

### Build the review PDF

Keep review masters, generated Djot fragments, thumbnail assets and JSON selections
together under `prototype/video_reviews/`. Only the pipeline products go in `output/`.
Export the Djot master with the title,
setup, video, review and lecture fit groups, and end slide. The PDF helper adds the
visual index, navigation and frame previews. Older decks with one review page per
video still work. Use the same group size throughout each deck.

Save a JSON list in presentation order, one entry per video. Copy the video ID and
the guide's start and stop times in minutes and seconds. Use a short index label
describing the visible action.

```json
[
  {"video": "yr9kmxMQu7I", "section": "04C", "label": "Staining and destaining", "interval": "0:00-7:49"}
]
```

Save the matching JSON before building. For a master in `prototype/video_reviews/`
with a same-name JSON file, the plain export goes to `_temp/video_reviews/`.
Run both steps and hand off only the finished PDF in `output/pdf/`.

```bash
source source_me.sh && python3 deck_tools.py build prototype/video_reviews/review.djot
source source_me.sh && python3 -m slide_lib.make_video_review \
  _temp/video_reviews/review.pdf prototype/video_reviews/review.json output/pdf/review.pdf
```

The helper requests metadata and timeline images only. If previews are unavailable,
it flags the gap on the frames page. Keep that candidate provisional and check playback.
Never substitute a full video download. Verify the index, guide links, framing and
stop times before handoff.

## After the instructor chooses

When asked to add an approved selection, use the existing
[YouTube slide generator](../slide_lib/make_youtube_slide.py) and
[USAGE.md](USAGE.md#practical-helpers). Choose a fresh fragment name beside the master.
Regeneration replaces the output file.

```bash
source source_me.sh && python3 -m slide_lib.make_youtube_slide \
  --video VIDEO_ID --output COURSE/LECTXX/djot/youtube_TOPIC.djot
```

The generator accepts a video ID, watch URL or youtu.be link. It saves a thumbnail and
an editable big-image slide with a full clickable link. The movie stays on YouTube.
Include the fragment at the approved point in the master.

```text
=== include: youtube_TOPIC.djot
```
