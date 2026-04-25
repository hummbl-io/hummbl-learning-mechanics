# Open Questions — From arXiv 2604.21691 §5

**Source**: https://arxiv.org/html/2604.21691 §5 "Open directions in learning mechanics"
**Status v1**: PARTIAL — only Open Directions 1, 4, 5, 7, 8 successfully extracted via WebFetch. The numbered gaps (2, 3, 6) and items beyond 8 are not yet captured. Lane A v2 must re-extract from local PDF.

`[UNVERIFIED via WebFetch summarizer]` — wording is the WebFetch's paraphrase, not the paper's verbatim text.

## Extracted so far

### Open Direction 1
> "What are simple, solvable models of genuinely deep, nonlinear learning?"

Description (paraphrase): Develop analytically tractable toy models that capture authentic nonlinear dynamics in both data and parameters, beyond current linearization approaches.

### Open Direction 4
> "How do we formally define the features learned by neural networks?"

Description (paraphrase): Establish precise mathematical definitions of "feature learning" to distinguish genuine representation adaptation from trivial parameter changes.

### Open Direction 5
> "Are finite neural networks properly understood as approximations to infinite limits?"

Description (paraphrase): Formalize and test the **Discretization Hypothesis** — whether finite networks behave as noisy discretizations of infinite-size models. (Named hypothesis introduced in §2.2.)

### Open Direction 7
> "Can we predict scaling law exponents a priori?"

Description (paraphrase): Develop frameworks to forecast observed power-law exponents in neural scaling laws from dataset and architectural properties alone.

### Open Direction 8
> "How does loss curvature interplay with architecture, features, and generalization?"

Description (paraphrase): Understanding mechanisms behind progressive sharpening and edge-of-stability phenomena in realistic nonlinear networks.

## Missing (must be extracted in Lane A v2)

- Open Direction 2 — content unknown
- Open Direction 3 — content unknown
- Open Direction 6 — content unknown
- Open Directions 9+ if any — count unknown

## Cross-reference to `/open-questions.md`

The repo-level `open-questions.md` has three layers:

1. From the paper itself (this file's content)
2. From learningmechanics.pub Open Questions (Lane F's responsibility)
3. Our own open questions (community of swarm + Reuben)

Lane A v2 should populate layer 1 in `open-questions.md` from a complete
extraction of §5.
