# Lane B — Pillar Audit

**Owner**: unassigned (planned) (recommend split: one sub-lane per pillar)
**Status**: pending — BLOCKED on Lane A
**Output dir**: `swarm/lane-B-pillar-audit/output/`
**Started**: —
**Completed**: —

## Goal

For each of the five pillars (a-e), independently evaluate:

- What evidence the paper adduces
- What primary literature backs that evidence
- What known counter-results or limitations exist
- Net strength assessment (strong | moderate | weak | contested)

## Pillars

(a) Solvable idealized settings
(b) Tractable limits
(c) Simple mathematical laws
(d) Theories of hyperparameters
(e) Universal behaviors

## Inputs

- `swarm/lane-A-deep-read/output/canonical-summary.md` (REQUIRED — lane is
  blocked on this)
- `paper/abstract.md` (frozen)
- `bibliography/AUTHORS_CANONICAL.md` (frozen — source of truth for every
  author attribution; mismatches trigger rollback per AGENTS.md)
- arXiv full text
- Primary literature per pillar (each pillar lead identifies their corpus)

## Deliverables

- `output/pillar-a.md` through `output/pillar-e.md`
- `output/strength-matrix.md` — net assessment table across all pillars
- `output/evidence-log.md` — every quoted claim with page

## ⚠️ HIGHEST FABRICATION RISK LANE

This lane is the most likely site of metric inflation per the
`gemini-guardrails.md` Session 1-8 audit history (4/10 fabricated, 3/10
inflated quantitative claims). Specific rules:

- Every numerical claim requires primary source citation, **not** "the paper
  says"
- Counter-results MUST be cited from named primary papers (author + year),
  **not** invented
- "Strong consensus", "well-established", "the field agrees" are NOT
  acceptable without 3+ named primary citations or are auto-rejected
- Any claim phrased as "X% of researchers agree" → automatic rejection
- Citing Lane A's output is allowed, but the underlying primary citation
  must also be referenced

If Gemini is the executor for any pillar: increase Reuben/Claude review
intensity. Prefer a non-Gemini agent for pillar (c) (scaling laws, where
specific large numbers like "8 orders of magnitude" are tempting to inflate).

## Specific traps per pillar

- **(a) Solvable settings**: deep linear nets are not deep nonlinear nets;
  flag every "extends to" claim
- **(b) Tractable limits**: NTK and mean-field are different limits; do not
  conflate
- **(c) Mathematical laws**: scaling law numbers vary by ±0.5 in exponent
  across labs; cite the specific paper, not "Kaplan-style scaling"
- **(d) Hyperparameter theories**: μP/μTransfer specifically — Yang et al.
  has the canonical statement
- **(e) Universal behaviors**: "universal" is a strong word; cite
  specifically which architectures, datasets, scales

## Completion criteria

(template criteria, plus)

- [ ] Each pillar file cites ≥3 primary papers (not just this synthesis)
- [ ] Each counter-result has a named author + year
- [ ] Strength matrix scores are justified inline with citations
- [ ] No round numbers without primary source check
