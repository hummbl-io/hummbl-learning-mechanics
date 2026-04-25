# Pillar A — Solvable idealized settings (§2.1)

**Source**: `paper/2604.21691v1.txt` LR 308-446 (PDF p6-8). Verified against
canonical-summary.md note that §2.1 was previously WebFetch-only; this audit
reads the PDF text directly.

## What the paper claims

The paper argues that deep learning is "particularly amenable" to the
solvable-toy-model strategy that physics has used (harmonic oscillator,
hydrogen atom). Authors identify three rungs of solvable settings:
**linearization in the data** (deep linear networks, where output is linear in
inputs but nonlinear in parameters), **linearization in the parameters**
(Taylor truncation around init → kernel ridge regression with the NTK), and a
"beyond linearization" frontier of partially-solvable nonlinear toys
(Gaussian-input single/multi-index models, two-layer quadratic-activation nets,
solvable attention models). Across all three the authors highlight a recurring
theme of **greedy low-rank / sequential-mode learning bias** (LR 375-385).

## Primary evidence the paper adduces

- Saxe et al. 2014 (LR 376-378, fig 1a): under task-aligned init and whitened
  Gaussian inputs, deep linear network gradient-flow dynamics decouple into
  independent solvable Bernoulli ODEs; singular modes are learned sequentially,
  larger singular values first.
- Jacot, Gabriel, Hongler 2018 (LR 394, 402): in suitable infinite-width
  limits, training dynamics linearize in the parameters and the final
  predictor is kernel ridge regression with the Neural Tangent Kernel.
- Lee et al. 2019 (LR 394): same NTK linearization regime, complementary
  derivation.
- Chizat, Oyallon, Bach 2019 (LR 394): identified "lazy" vs non-lazy training,
  characterizing when the linearization holds throughout training.
- Simon et al. 2023a (LR 410, fig 1b): generalization-error predictions for
  NTK-regime networks on real data via input-spectrum accounting (the
  "eigenframework"; figure reproduces their Fig. 2).
- Arora et al. 2019c (LR 407): NTK eigenstructure → architecture-to-inductive-
  bias mapping.
- Abbe et al. 2022, Damian et al. 2022b, Bietti et al. 2022, Ba et al. 2022,
  Dandi et al. 2023 (LR 430-431): nonlinear neural nets provably outperform
  kernel methods on Gaussian-input single/multi-index targets by exploiting
  feature structure — primary cites for the "beyond linearization" frontier.
- Erba et al. 2025; Ben Arous et al. 2025; Defilippis et al. 2025; Ren et al.
  2025 (LR 433-434): exact asymptotics, training dynamics, and scaling laws
  for two-layer quadratic-activation networks.

## Quantitative claims (if any)

§2.1 in this paper is qualitative. The only equation displayed is the deep
linear architecture `f = W_L W_{L-1} … W_1 x` (eq. 1, LR 325) and the NTK
linearization `f_lin = f(x; θ_0) + ∇f(x; θ_0)(θ - θ_0)` (eq. 2, LR 390). No
numerical exponents, scaling rates, or empirical constants are asserted in
this section; quantitative content lives in §2.3 and §2.4.

## Counter-results / known limitations

The paper itself flags the limitations of linearized models (LR 416-420):

- Ghorbani et al. 2020 and Vyas et al. 2022 (cited at LR 418): linearized /
  NTK models do not capture feature learning and give "overly pessimistic
  predictions for sample complexity" — a counter to the claim that NTK is the
  right idealization for realistic deep learning.
- The paper itself states (LR 443-445): "no unified framework has emerged"
  for fully nonlinear toys; each existing model "captures a slice" of
  nonlinear learning. This is an internal admission of a coverage gap.
- Deep-linear-net behavior is provably distinct from deep-nonlinear-net
  behavior on key axes (e.g., representation learning and the lazy/rich
  dichotomy itself, §2.2 LR 480-535) — flagged explicitly in the Lane B brief
  as a trap. The paper does not claim deep-linear results "extend to"
  nonlinear nets; it claims they "closely mirror" some behaviors (LR 379-380,
  citing Lampinen and Ganguli 2018 and Kalimeris et al. 2019 as bridging
  evidence). I did NOT find a named primary counter-paper in §2.1 disputing
  the mirroring claim; "none located within §2.1" is the honest answer.

## Strength assessment: **moderate**

The paper's claim — that solvable toy settings exist and yield insight — is
genuinely well-supported: deep linear networks (Saxe 2014) and NTK
(Jacot/Gabriel/Hongler 2018) are uncontroversial primary results with a large
follow-up literature, and the figures reproduce experiments matching theory.
However, the paper concedes that the nonlinear-toy frontier has no unified
framework (LR 443-445), and the linearization limit is known to mispredict
sample complexity in feature-learning regimes (Ghorbani 2020, Vyas 2022). The
strongest version of "solvable settings give insight into realistic deep
learning" remains conjectural; the weaker version "solvable settings exist and
illuminate specific phenomena" is well-supported.

## Notes for downstream lanes

- Lane C: the §2.1 → Open Direction 1 link ("simple, solvable models of
  genuinely deep, nonlinear learning") is the open problem the authors
  themselves flag as the frontier. Treat it as a real open question, not a
  solved area.
- Lane D: the deep-linear / nonlinear distinction is THE place readers
  conflate. Any forward-claim that "deep linear theory predicts X about
  realistic networks" needs a specific bridge (e.g., Lampinen-Ganguli 2018) or
  explicit caveat.
- Author attribution check: §2.1 cites Kunin et al. 2024 (LR 331), Kunin et
  al. 2025 (LR 440). Daniel Kunin IS a co-author on this 2026 synthesis paper
  (canonical author #2), and has prior work on conserved-quantities /
  symmetries — consistent with AUTHORS_CANONICAL.md. Simon et al. 2023a (LR
  410) is the first author's own eigenframework work — NOT mis-attribution,
  but readers should know the figure is partly self-citation.
