# Lane A — Deep Read

**Owner**: unassigned (planned) (recommend `claude-code` apex or sonnet for primary read)
**Status**: pending
**Output dir**: `swarm/lane-A-deep-read/output/`
**Started**: —
**Completed**: —

## Goal

Produce a canonical section-by-section summary of arXiv 2604.21691 that
supersedes `notes/00-prelim-brief.md` on any conflict. Extract the explicit
list of open questions from the paper's conclusion section. Map every
sub-claim to a citation in the paper.

This is the upstream lane — Lanes B, C, D consume Lane A output. Errors here
propagate. Highest-fidelity bar.

## Inputs

- arXiv HTML: https://arxiv.org/html/2604.21691 (preferred — text-clean)
- arXiv PDF: download to `paper/2604.21691v1.pdf` locally (gitignored)
- `paper/abstract.md` (frozen)
- `bibliography/AUTHORS_CANONICAL.md` (frozen)

## Deliverables

- `output/canonical-summary.md` — section-by-section, with page anchors
- `output/open-questions-from-paper.md` — verbatim from conclusion
- `output/claim-citation-map.tsv` — `claim<TAB>section<TAB>citation_key`
- `output/section-map.md` — table of contents with page ranges
- `output/evidence-log.md`

## Source verification protocol

See `swarm/LANE_BRIEF_TEMPLATE.md`. Lane A is the highest-fidelity lane —
its output becomes input for B, C, D.

## Specific traps for this lane

- The paper is 41 pages and synthesizes ~14 authors' prior work. Resist the
  temptation to merge "this paper says X" with "Simon's prior work says X".
  Lane A reports only what is in 2604.21691 itself.
- Section structure is not visible from the abstract page; must read PDF or
  HTML.
- Conclusion likely contains "important open directions" — extract verbatim,
  do not paraphrase. This is upstream of `open-questions.md`.
- The five pillars (a-e) are listed in the abstract; Lane A should confirm
  the body sections align with that taxonomy and flag any drift.

## Fabrication checklist

(see template)

## Completion criteria

- [ ] Section map covers all 41 pages
- [ ] Every claim in `canonical-summary.md` cites a section/page
- [ ] Open questions list is verbatim, with page references
- [ ] Bus message posted with `evidence=<commit-sha>`
