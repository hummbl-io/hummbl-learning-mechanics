# Lane F — Watch List

**Owner**: unassigned (planned) (recommend cron-scheduled or weekly manual)
**Status**: pending
**Output dir**: `swarm/lane-F-watch-list/output/`
**Started**: —
**Completed**: ongoing — no terminal completion

## Goal

Track the trajectory of the learning mechanics community over the next 4
weeks. The paper is a coalescence event — Discord, Twitter, and companion
site activity will reveal whether the field is forming or stalling.

## Watch sources

- learningmechanics.pub (RSS feed: /feed.xml; Open Questions list:
  /openquestions)
- Discord — manual check; do not scrape, do not commit logs
- Twitter/X @lrn_mech — public posts only
- arXiv replies/responses (search "learning mechanics" + "Simon Kunin")
- OpenReview if/when this paper goes to a venue
- Cited authors' personal sites/blogs for follow-up posts
- Imbue blog for any follow-up episodes

## Schedule

- **Week 1** (2026-04-25 → 2026-05-02): daily check
- **Week 2-4**: weekly check
- **Beyond 4 weeks**: monthly, or trigger-driven (e.g., new essay on
  companion site)

## Inputs

- `bibliography/AUTHORS_CANONICAL.md` (frozen — required when noting
  community reactions; distinguish co-author amplification from outside
  endorsement based on this list)
- Bookmarks list (URL + last-checked date)
- RSS feed delta from prior check

## Deliverables

- `output/timeline.md` — append-only log: `<date> | <source> | <event>`
- `output/notable-additions.md` — new essays, papers, threads worth Lane A
  pull-in or B/C/D update
- `output/reaction-summary.md` — rolling weekly digest of community signal

## Source verification protocol

See template. Lane F is mostly logging, but the "notable" judgment requires:

- Linking to the source URL with date
- Quoting (not paraphrasing) the relevant claim
- Noting authorship and any conflict-of-interest (paper co-author posting vs
  outside reaction)

## Specific traps

- Discord content is not for committing — capture only public, attributable
  content
- Don't conflate "community is active" with "field is succeeding" — track
  signal, not just volume
- Co-author amplification is not the same as outside endorsement — flag
  separately

## Completion criteria

N/A — ongoing. Each weekly check is its own commit. After 4 weeks, write a
`output/4-week-trajectory.md` summary and decide whether to continue.
