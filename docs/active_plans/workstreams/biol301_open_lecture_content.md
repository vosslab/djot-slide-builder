# BIOL 301 Open Lecture Content

## Purpose and scope

Prepare the artwork and supporting credits for BIOL 301 Open Lecture Content. The course
may use the materials in slides, handouts, and possible nonmonetized videos. Apply the approved
evidence process to original course artwork, Creative Commons material (including NonCommercial
licenses), CC0 material, and verified public-domain material. Flag license terms and exceptions
for review; this plan does not claim legal approval.

Use OpenStax Biology 2e chapter references in place of Campbell references. Reuse the DNA SVG tools
and Goodsell imagery where they fit the course and their evidence supports the intended uses. The
[Spring 2027 inventory](../../../biol301/SPRING_2027_INVENTORY.md) provides course context; it does
not establish rights for individual assets or authorize public distribution of archived material.

## Work ownership

| Workstream | Owner | Status | Handoff |
| --- | --- | --- | --- |
| Plan and coordination | gpt-6-luna | In progress | Maintain this plan and coordinate serialized handoffs. |
| Evidence schema | D1 schema | Approved | Establish the fields and evidence contract for every placement. |
| Placement evidence | gpt-6-luna group owners | Gathering | Review disjoint placement groups and merge evidence into `biol301/artwork_evidence.tsv`. |
| Credits tool | gpt-6.2-sol | In progress | Build the isolated Djot parser and credits-generation script in `devel/figure_credits.py` against the approved schema. |
| Artwork repairs for 26C | Icosahedra geometry specialist | In progress | Prepare replacement artwork for review. |
| Artwork repairs for 05C and 15C | Chemistry terra | In progress | Prepare SVG transform repairs for review. |
| Chapter and assignment continuity | Crosswalk reviewer | Pending | Check OpenStax chapter mapping and retained course sequence. |
| Book edition, license, and exceptions | Edition reviewer | Pending | Verify published edition terms and figure-specific exceptions. |
| Export quality and scientific realism | Visuals reviewer | Pending | Review exports and artwork accuracy. |
| Announcements and hidden media | Ann reviewer | Pending | Review announcements and resolve hidden-media identity. |

## Evidence gathering

The approved D1 schema and setup define 1,900 placements and 1,600 digests across 20 disjoint
groups. Each group owner gathers evidence in isolated scratch space, then contributes the reviewed
results to `biol301/artwork_evidence.tsv`. Use group keys of `d` plus the two-digit day key and the
group suffix where a day has multiple groups (for example, `d0405`). The book groups `book23`,
`book45`, `book69`, and `booklater` are also assigned to gpt-6-luna for evidence gathering.

Evidence gathering must cover source, creator, rights or license, attribution, and intended use for
each placement. Record NonCommercial terms and any unresolved exception or evidence gap. User
approval covers original course artwork, Creative Commons material including NonCommercial terms,
CC0 material, and verified public-domain material for this evidence plan; it does not constitute a
legal determination for an asset or final approval to publish.

## Review sequence

Intro and hidden-media, visual quality, chapter and assignment crosswalk, and edition advisories
have separate review workstreams; their reviews remain pending. Complete them alongside evidence
gathering, without treating their setup as a completed review.

1. Finish the disjoint placement and book evidence groups, then merge reviewed evidence into the
   course artwork evidence file.
2. Complete the credits tool and artwork repairs in their separately owned workstreams.
3. Resolve evidence gaps, license exceptions, and scientific or visual issues. Review the shared
   slides and handouts, plus possible nonmonetized video use, against the available evidence.
4. Serialize changes to live source folders, shared documents, exports, the requested suite, and
   reviews to avoid collisions.
5. Obtain a fresh specification review, then a quality review, then an independent integration
   review. Record their outcomes here. Earlier course acceptance does not satisfy these gates.

## Current status

- The D1 evidence schema is approved. Setup defines 1,900 placements and 1,600 digests in 20
  disjoint groups; evidence gathering and merge work are in progress.
- The gpt-6.2-sol credits tool and the 26C, 05C, and 15C artwork repairs are in progress.
- Intro and hidden-media, visual, crosswalk, and edition-advisory reviews remain pending.
- Per-placement findings, unresolved exceptions, artwork decisions, export results, the requested
  suite, and all fresh reviews remain to be completed or recorded.
- No legal approval or final publication approval is recorded by this plan.
