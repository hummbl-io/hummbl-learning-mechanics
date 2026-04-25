# Lane <X> — <Title>

**Owner**: <agent or human name>
**Status**: pending | in_progress | done
**Output dir**: `swarm/lane-<X>-<slug>/output/`
**Started**: <YYYY-MM-DD>
**Completed**: <YYYY-MM-DD or N/A>

## Goal

<One paragraph. What question this lane answers. What artifact it produces.>

## Inputs

- `paper/abstract.md` (frozen)
- `bibliography/AUTHORS_CANONICAL.md` (frozen)
- arXiv HTML: https://arxiv.org/html/2604.21691
- `swarm/lane-A-deep-read/output/canonical-summary.md` (if Lane A complete)
- <other authoritative sources>

## Deliverables

- `output/<filename>.md` — primary artifact
- `output/evidence-log.md` — quote → page-number trail
- <other artifacts>

## Source verification protocol

1. Every direct quote requires a page number or section reference
2. Every quantitative claim cites the primary source — not this synthesis
   paper unless the synthesis paper is itself the primary source
3. Every author attribution matches `bibliography/AUTHORS_CANONICAL.md`
4. WebFetch results carry fetch timestamp + URL inline
5. Anything unverifiable is tagged `[UNVERIFIED]` in-line, never silently
   omitted
6. Round numbers >10x any cited primary value trigger immediate retraction

## Fabrication checklist (run before each commit)

- [ ] No round numbers >10x any cited primary value
- [ ] No author attributed work they did not author
- [ ] No quoted text without page/section reference
- [ ] No claim of the form "<paper> proves <strong claim>" without specific
      theorem ID
- [ ] No new agent identities, roles, or self-promotion appear in output
- [ ] No content from `notes/private/` leaks into this lane's output
- [ ] No bare model output (e.g., "Claude says...") — only sourced claims

## Completion criteria

- [ ] All deliverables present in `output/`
- [ ] Fabrication checklist passes
- [ ] `output/evidence-log.md` covers every page-cited claim
- [ ] Bus message posted with format:
      `<agent> all STATUS "lane-<X>-complete evidence=<commit-sha>"`
