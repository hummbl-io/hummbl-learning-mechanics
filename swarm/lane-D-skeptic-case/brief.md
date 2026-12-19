# Lane D — Skeptic Case

**Owner**: unassigned (planned)
**Status**: pending — BLOCKED on Lane A
**Output dir**: `swarm/lane-D-skeptic-case/output/`
**Started**: —
**Completed**: —

## Goal

Construct the strongest case AGAINST the paper's thesis. The paper itself
"reviews and addresses common arguments that fundamental theory will not be
possible or is not important" — Lane D's job is to:

1. Assess whether those rebuttals hold
2. Surface skeptic positions the paper does not address
3. Steel-man each objection — a weak skeptic case is worse than no skeptic
   case

## Skeptic frames to evaluate

1. **Bitter lesson camp**: scale + compute beats theory; theory always lags
   the frontier
2. **Mechanistic-interp gatekeepers**: theory is downstream of empirical
   findings; learning mechanics is reinventing what interp will discover
3. **SLT camp**: learning mechanics is reinventing what Singular Learning
   Theory already formalized rigorously
4. **Empiricist reductionists**: "coarse aggregate statistics" elides the
   phenomena that matter — emergent capabilities, training instabilities,
   capability cliffs
5. **Practitioner skeptics**: predictions from toy models / infinite-width
   limits don't transfer to frontier-scale models
6. **Replication skeptics**: scaling laws have wide error bars across
   labs/seeds; "universal behaviors" oversells
7. **Domain skeptics**: theory works for vision/text, breaks for RL,
   diffusion, multi-modal

## Inputs

- `swarm/lane-A-deep-read/output/canonical-summary.md` (REQUIRED — especially
  the rebuttal section)
- `paper/abstract.md` (frozen)
- `bibliography/AUTHORS_CANONICAL.md` (frozen — required when attributing
  skeptic positions to named individuals; do not invent positions)
- Public skeptic statements

## Deliverables

- `output/strongest-objections.md` — one section per frame, steel-manned
- `output/rebuttal-quality.md` — for each objection: paper's response, how
  convincing it is, what's missing
- `output/unaddressed-objections.md` — frames the paper does not engage with

## Source verification protocol

See template. Plus: when attributing a skeptic position to a named
researcher, cite the specific blog post, paper, or thread. **Do not invent
positions a researcher has not actually held.** This is the inverse
fabrication risk of Lane B.

## Specific traps

- "Bitter lesson" is Sutton 2019 — cite the original
- Steel-man means: the strongest version of the objection a thoughtful
  proponent would make. Do not strawman to make the paper look better.
- "Learning mechanics doesn't predict X" requires showing the paper claims
  it does — don't invent claims to refute

## Completion criteria

(template criteria, plus)

- [ ] Each frame has ≥1 named representative skeptic
- [ ] Each objection is steel-manned (cite the strongest version)
- [ ] Rebuttal-quality assessment is justified, not asserted
