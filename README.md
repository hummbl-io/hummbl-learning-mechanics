# hummbl-learning-mechanics

Research environment for the multi-agent swarm reading and analyzing
*"There Will Be a Scientific Theory of Deep Learning"* (Simon, Kunin et al., 2026).

## Status
- **Phase**: Scaffold (2026-04-25)
- **Lead**: Reuben Bowlby
- **Repo**: HUMMBL solo R&D (Anvil-local; Gitea push deferred until structure firms up)

## What this repo is
- A working environment for swarm lanes A-F (see `swarm/`)
- Frozen canonical references: `bibliography/AUTHORS_CANONICAL.md`, `paper/abstract.md`
- Running notes per pillar: `notes/`
- Toy reproductions: `code/`
- Mirror of upstream open questions: `open-questions.md`

## What this repo is NOT
- Not a founder-mode component (ADR-001 stdlib-only does not govern this repo; see `AGENTS.md`)
- Not yet public — HUMMBL strategy notes live in `notes/private/` (gitignored)
- Not a re-implementation effort — primary goal is *reading*, not *building*

## Provenance and trust

The initial scaffold and `notes/00-prelim-brief.md` were produced in a single
RECON-tempo Claude session on 2026-04-25 from web search + arXiv abstract +
companion site only. **The PDF has not been read end-to-end.** All claims in
the prelim brief are flagged `[UNVERIFIED]` until Lane A completes a canonical
deep read.

When Lane A produces `swarm/lane-A-deep-read/output/canonical-summary.md`,
that file supersedes the prelim brief on any conflict.

The only files frozen at scaffold time and treated as canonical truth:
- `paper/abstract.md` (verbatim from arXiv 2604.21691 v1)
- `bibliography/AUTHORS_CANONICAL.md` (frozen author list and order)

## Quick links
- Paper: [arXiv 2604.21691](https://arxiv.org/abs/2604.21691) — v1, 2026-04-23, 41 pp
- HTML version (preferred for agents): https://arxiv.org/html/2604.21691
- Companion site: https://learningmechanics.pub
- Imbue announcement + podcast: https://imbue.com/podcast/2026-04-24-podcast-episode-38-jamie-simon-and-daniel-kunin/
- YouTube: https://www.youtube.com/watch?v=gT07OoBOPNo

## Layout

```
README.md                    this file
AGENTS.md                    per-repo agent rules (extends global guardrails)
.gitignore                   secrets, private notes, scratch, Python artifacts
paper/
  abstract.md                arXiv abstract verbatim + author list (FROZEN)
  extract.md                 instructions for fetching/processing the PDF
notes/
  00-prelim-brief.md         UNVERIFIED prelim — supersede with Lane A output
  private/                   HUMMBL strategy notes (gitignored)
swarm/
  LANE_BRIEF_TEMPLATE.md     template all lane briefs follow
  lane-A-deep-read/          canonical section-by-section read
  lane-B-pillar-audit/       evidence audit for each of the 5 pillars
  lane-C-adjacency-map/      relationship to mech interp, SLT, scaling, etc.
  lane-D-skeptic-case/       strongest objections, steel-manned
  lane-E-hummbl-implications/ output goes to notes/private/ (gitignored)
  lane-F-watch-list/         community trajectory tracker
bibliography/
  AUTHORS_CANONICAL.md       FROZEN author list — source of truth
  CITATIONS.bib              BibTeX (sanitized; append-only)
code/
  README.md                  reproduction policy + dep tier note
open-questions.md            mirror of learningmechanics.pub Open Questions
```

## How to start a lane

1. Read `AGENTS.md` — know your scope and the anti-fabrication protocol
2. Read `swarm/<your-lane>/brief.md` for goals and deliverables
3. Read `paper/abstract.md` and `bibliography/AUTHORS_CANONICAL.md`
4. Produce output in `swarm/<your-lane>/output/`
5. Post completion to bus with `evidence=<commit-sha>`

## License

Dual-licensed under MIT OR Apache-2.0 — see [LICENSE](LICENSE), [LICENSE-MIT](LICENSE-MIT), and [LICENSE-APACHE](LICENSE-APACHE).

The paper text in `paper/2604.21691v1.txt` is third-party material; the repository license does not apply to it. See the [arXiv record](https://arxiv.org/abs/2604.21691) for its license terms.
