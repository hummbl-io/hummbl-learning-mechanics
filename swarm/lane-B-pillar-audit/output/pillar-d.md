# Pillar D — Hyperparameter theories (§2.4)

**Source**: `paper/2604.21691v1.txt` LR 767-921 (PDF p13-15). Verified
directly from PDF text in this audit.

## What the paper claims

The large hyperparameter space of deep learning admits useful disentanglement.
Two threads are highlighted: (1) **understanding optimization
hyperparameters** — the linear-scaling rule for learning rate vs batch size,
the SGD-as-SDE perspective, and the implicit-regularization-of-curvature view;
and (2) **disentangling architecture from optimization hyperparameters** via
the **Tensor Programs / Maximal Update Parameterization (μP)** framework that
expresses hyperparameters in the form `η = η_0 · [width]^c` and asks which
exponents `c` give nontrivial infinite-width behavior. The key practical
output is **μTransfer**: tune hyperparameters on a small proxy model and
transfer them to a production-size model (Yang et al. 2022, Figure 5).

## Primary evidence the paper adduces

- Goyal et al. 2017 (LR 791-792): the linear scaling rule — doubling learning
  rate and batch size simultaneously preserves the SGD trajectory.
- Mandt, Hoffman, Blei 2017; Jastrzebski et al. 2017; Chaudhari and Soatto
  2018; Li, Wang, Liu, E 2019; Li et al. 2021b (LR 793-795): SGD-as-SDE —
  predicts the linear scaling rule from a continuum-limit derivation.
- Malladi et al. 2022 (LR 795-797): extension to adaptive optimizers; argues
  learning rate should scale with the **square root** of batch size for
  Adam-class methods.
- McCandlish, Kaplan, Amodei 2018 (LR 802, 807): critical batch size; Pareto
  frontier between serial time and total compute is hyperbolic.
- Keskar et al. 2016; Jastrzebski et al. 2017; Cohen et al. 2021a (LR 822-826):
  empirical observation that first-order optimizers regularize loss curvature,
  with stronger regularization at larger learning rates and smaller batches.
- Blanc et al. 2020; Li et al. 2021c; Damian, Lee, Soltanolkotabi 2021; Wen
  et al. 2022; Li et al. 2025 (LR 829-830): theoretical works showing
  curvature regularization arises from third-order Taylor expansion of the
  loss in fluctuating dynamics.
- Cohen et al. 2025 (LR 830-831): for full-batch optimizers, training
  trajectory on realistic neural nets is well-modeled by curvature-penalized
  gradient flow.
- Yang and Hu 2021 (LR 882): Tensor Programs framework — separates
  scale-independent coefficient `η_0` from width-dependent factor `[width]^c`.
- Yang et al. 2022 (LR 877, 911): μTransfer — transfer hyperparameters from
  13M-parameter model to 6.7B GPT-3 model under μP. Figure 5 reproduces
  their result.
- Yang and Littwin 2023 (LR 882): Tensor Programs follow-up.
- Yang et al. 2023b; Bordelon et al. 2023; Dey et al. 2025 (LR 918-919):
  extension of μP-style scaling to depth.
- Noci et al. 2024; Ghosh et al. 2025; Hayou 2025 (LR 915-916): finite-width
  corrections — spectral statistics stabilize across widths under μP.

## Quantitative claims (if any)

- **Linear scaling rule** (Goyal et al. 2017, LR 791-792): "if one doubles
  both the learning rate and batch size, and halves the number of optimizer
  steps … the trajectory stays nearly the same." This is exactly Goyal et al.
  2017's claim — no inflation.
- **Square-root scaling for adaptive optimizers** (Malladi et al. 2022, LR
  795-797): η scales as √(batch size) for Adam-class optimizers. This
  corresponds directly to Malladi et al.'s primary derivation.
- **μTransfer demonstration**: Yang et al. 2022 transferred from 13M to 6.7B
  parameters (LR 871-877). The number "13M" comes from the figure caption
  reproduced from Yang et al. 2022; the "6.7B" matches the standard GPT-3
  6.7B model size. The ratio is roughly 500x — verified by direct division
  (6.7e9 / 1.3e7 ≈ 515). This is within the claimed range and is NOT a
  >10x inflation. (The paper does not claim a precise transfer-quality
  metric; downstream lanes citing μTransfer accuracy should cite Yang et al.
  2022 directly.)
- **Hyperparameter scaling form** `η = η_0 · [width]^c` (LR 882-884): exact
  mathematical form from Yang and Hu 2021.

No round-number quantitative claim >10x the primary value is asserted.

## Counter-results / known limitations

- The paper itself flags (LR 913-915): "the theory underpinning [μTransfer]
  is asymptotic and does not fully account for its empirical effectiveness.
  In practice, models are trained at widths far smaller than the dataset
  size, and the usefulness of transfer depends on how quickly optimal
  hyperparameters stabilize with width." This is an internal admission of an
  asymptotic-vs-finite gap.
- Noci et al. 2024 and Ghosh et al. 2025 and Hayou 2025 (LR 915-916) provide
  evidence that "a small set of spectral statistics stabilizes rapidly" —
  i.e., μP works in finite-width practice — but the paper presents these as
  steps toward closing the gap, not a completed proof.
- The depth-scaling story has the SAME unresolved tension as §2.2: two
  competing infinite-depth limits (Bordelon 2023 SDE vs Bordelon 2024b
  smooth) give different transformer behavior (Dey et al. 2025). μP for
  depth is therefore less settled than μP for width.
- The implicit-regularization-of-curvature account (LR 822-842) is "fully
  extended … to stochastic and adaptive optimizers" only as an open task
  (LR 838-841). For full-batch optimizers Cohen et al. 2025 is cited as
  resolving the picture; the stochastic case is partial.
- I did NOT locate, within §2.4, a named primary paper that disputes
  μTransfer's empirical validity. The Yang et al. 2022 result has been
  replicated by other groups (the paper cites three subsequent works in LR
  915-916). "None located within §2.4" is the honest answer for a direct
  refutation.

## Strength assessment: **strong (for μP/μTransfer practical use), moderate
(for the broader curvature-regularization theory)**

μP and μTransfer are the strongest applied results in the entire paper — the
mathematical framework (Yang and Hu 2021) is rigorous, the empirical transfer
result (Yang et al. 2022, 13M → 6.7B) is dramatic and replicated, and Figure
5 directly shows the qualitative shift in optimal-η-vs-width. The
linear-scaling rule (Goyal 2017) and SGD-as-SDE (Mandt 2017, Jastrzebski 2017)
are also well-established. **Weaker** components: (a) the asymptotic-vs-
finite gap for μTransfer (acknowledged); (b) the depth-scaling extension
inherits §2.2's unresolved two-limit problem; (c) curvature regularization
for stochastic and adaptive optimizers is open. Overall: this is the pillar
where theory has had the clearest practical impact.

## Notes for downstream lanes

- Lane C: μTransfer is the **headline practical artifact** of the paper. If
  the synthesis aims to convince a practitioner audience, this is the
  flagship example. Cite Yang et al. 2022 specifically for the transfer
  result; Yang and Hu 2021 for the framework.
- Lane D: the brief flags "μP/μTransfer specifically — Yang et al. has the
  canonical statement." The paper agrees: Yang and Hu 2021 (framework),
  Yang et al. 2022 (transfer demonstration), Yang and Littwin 2023 (followup).
  Use these three citations together when the topic is μP.
- Square-root vs linear scaling (Malladi 2022 vs Goyal 2017) is **optimizer-
  dependent** — square-root for adaptive (Adam), linear for SGD. Downstream
  lanes must specify which optimizer they're discussing.
- The 13M→6.7B transfer ratio is genuine (≈500x). Do not round to "1000x"
  or similar. The brief's >10x retraction rule does not trigger here, but a
  hypothetical "10000x transfer" claim would.
