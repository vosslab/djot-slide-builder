# Plan: Classroom video discovery

## Goal and context

Help agents find 10 to 15 candidates for uncovered parts of a teaching day. Much of
the instructor's collection is about seven years old. Seek unfamiliar voices and newer
material while keeping all current selections.

## Design philosophy

Software supplies evidence. An LLM agent understands the lesson and weighs the choices.
The instructor decides what to play.

## Scope

- Explain the teaching value of the 13 favorites. Include discussion, problem solving,
  cultural context, discovery and humor.
- Separate instructor channel preferences from the four external directories. Favor
  substantive work over hype. Prefer under 15 minutes with room for exceptional longer work.
- Provide an offline inventory and optional metadata searches. Leave gap identification,
  query design, content review and recommendations with the agent.
- Give agents a reusable prompt and a shortlist format. Point to the existing Djot
  generator for separately requested work after selection.

## File scope

| File | Intended change |
| --- | --- |
| [CLASSROOM_VIDEO_GUIDANCE.md](../../CLASSROOM_VIDEO_GUIDANCE.md) | Agent instructions and examples |
| [find_classroom_videos.py](../../../slide_lib/find_classroom_videos.py) | Inventory and search helper |
| [test_find_classroom_videos.py](../../../tests/test_find_classroom_videos.py) | Offline discovery checks |
| [HUMAN_GUIDANCE.md](../../HUMAN_GUIDANCE.md), [USAGE.md](../../USAGE.md), [CHANGELOG.md](../../CHANGELOG.md) | Preferences, entry points and change record |

## Milestones

| M | Title | Summary | Goal |
| --- | --- | --- | --- |
| 1 | Capture preferences | Explain favorites, channels and discovery resources. | Give agents examples of good fit. |
| 2 | Support research | Collect local evidence and deduplicate explicit searches. | Protect existing coverage. |
| 3 | Guide judgment | Define content review, shortlist and approved slide workflow. | Preserve instructor control. |
| 4 | Check offline | Inspect Genetics 02, 03, 07 and 10 inventories, mock search and verify links. | Validate tools without producing recommendations. |

*Plan created with `vosslab-skills:medium-plan-drafter`.*
