# Preliminary Research Brief — UNVERIFIED

> ⚠️ **STATUS: UNVERIFIED**
>
> Produced from web search + arXiv abstract + companion site only.
> The PDF has not been read end-to-end.
>
> Lane A `canonical-summary.md` supersedes this on any conflict.
> Do not cite from this file in lane outputs.

**Produced**: 2026-04-25
**Source session**: `claude-code` apex, RECON tempo, single pass
**Web sources consulted**:
- arXiv abstract page
- learningmechanics.pub (companion site)
- imbue.com podcast announcement
- jamiesimon.io research page
- Stats Papers tweet

---

## The paper

- **Title**: *There Will Be a Scientific Theory of Deep Learning*
- **arXiv**: 2604.21691, v1 submitted 2026-04-23, **41 pages**, 3.5 MB
- **First author**: Jamie **Simon** (NOT "Imon" as initially asked) — UC
  Berkeley physics PhD '24
- **Second author**: Daniel Kunin (Stanford); his 2020 *Neural Mechanics*
  paper is the precursor in spirit
- **Affiliations**: Berkeley, Harvard, NYU, Stanford, Flatiron, Penn, Astera
- **All 14 authors**: see `bibliography/AUTHORS_CANONICAL.md` (canonical)

## Companion infrastructure

The paper ships with a movement, not just a publication:

- [learningmechanics.pub](https://learningmechanics.pub) — Open Questions
  section, Discord, RSS, Twitter [@lrn_mech](https://x.com/lrn_mech)
- Three opening perspective essays already published:
  - "The scientific method in two steps" — Jamie Simon
  - "Towards an atlas of deep learning" — Dhruva Karkada
  - "Science plays the long game" — Florentin Guth
- Two opening research articles: deep linear networks as weight-space toy
  models (Rhee/Karkada/Simon); Michaud's quanta hypothesis on neural scaling
- Imbue podcast Ep 38 (2026-04-24, hosts Kanjun Qiu + Josh Albrecht)
- YouTube discussion published

## The thesis (verbatim core)

> "We argue that the emerging theory is best thought of as a *mechanics of
> the learning process*, and suggest the name **learning mechanics**."

The theory characterizes "important properties and statistics of the
training process, hidden representations, final weights, and performance of
neural networks." Dynamics-first, focused on **coarse aggregate statistics**,
demanding **falsifiable quantitative predictions**.

## The five pillars

| | Pillar | Example research thread |
|---|---|---|
| (a) | Solvable idealized settings | Deep linear networks, two-layer mean-field |
| (b) | Tractable limits | NTK / infinite-width, mean-field, μP scaling |
| (c) | Simple macroscopic laws | Neural scaling laws, learning curves from data covariance |
| (d) | Theories of hyperparameters | μTransfer, spectral conditions for feature learning |
| (e) | Universal behaviors | Edge of stability, progressive sharpening, stepwise learning |

## Key intellectual moves

1. **Demarcation from mechanistic interpretability**: interp asks *what does
   a trained network compute* (post-hoc); learning mechanics asks *why does
   training produce these structures*. Predicted symbiosis: learning
   mechanics provides math foundations for interp's working assumptions
   (linear representability, locality, sparsity).
2. **Demarcation from statistical learning theory and information theory**:
   complementary, not replacement.
3. **Self-aware**: paper reviews and rebuts "fundamental theory will not be
   possible / is not important" arguments.

## Why this is a synthesis, not a new result

Jamie Simon's prior work (kernel regression eigenframework, stepwise SSL
learning, FACT theorem, eigenlearning) and Kunin's (Neural Mechanics 2020 —
symmetry/conservation laws, alternating gradient flows) **already contain
most of the technical machinery**. This paper is the *coalescence event* —
naming the field, drawing the boundary, recruiting collaborators via Discord
+ Open Questions.

## Suggested swarm lanes (formalized in `swarm/`)

- **Lane A** — Deep read of the 41-page PDF (canonical summary)
- **Lane B** — Pillar audit (highest fabrication risk; one sub-lane per pillar)
- **Lane C** — Adjacency map (mech interp, SLT, scaling, physics-of-DL)
- **Lane D** — Skeptic case (steel-manned)
- **Lane E** — HUMMBL implications (private; output to `notes/private/`)
- **Lane F** — Watch list (4-week community trajectory)

## Sources

- [arXiv 2604.21691](https://arxiv.org/abs/2604.21691)
- [arXiv HTML](https://arxiv.org/html/2604.21691)
- [learningmechanics.pub](https://learningmechanics.pub)
- [Imbue podcast Ep 38](https://imbue.com/podcast/2026-04-24-podcast-episode-38-jamie-simon-and-daniel-kunin/)
- [YouTube](https://www.youtube.com/watch?v=gT07OoBOPNo)
- [Jamie Simon research page](https://jamiesimon.io/research/)
- [Kunin et al. 2020 Neural Mechanics (precursor)](https://arxiv.org/abs/2012.04728)
