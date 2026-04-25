# Pillar B — Tractable limits (§2.2)

**Source**: `paper/2604.21691v1.txt` LR 447-631 (PDF p8-11). Verified directly
from PDF text in this audit.

## What the paper claims

Modern networks have "hundreds of billions of parameters and trillions of
tokens" (LR 449-450, no primary citation given for this magnitude — it is
asserted as a stylized fact). The paper argues that taking infinite-size
limits — analogous to the thermodynamic limit yielding `PV = nRT` — exposes
mathematical structure that survives back to finite size. Three families of
limits are surveyed: **infinite-width** with the **lazy/rich dichotomy**,
**infinite-depth** with two distinct scaling regimes, and **joint scaling
limits** (data and parameters scaled together). The section closes by naming
the **Discretization Hypothesis** (LR 615-630): the heuristic belief that
practical finite networks are noisy discretizations of infinite-limit objects,
"yet to be made precise or proven" (LR 624).

## Primary evidence the paper adduces

- Neal 1996; Poole et al. 2016 (LR 488-489): infinite-width statistics at
  initialization require `[width]^{-1/2}` decay of parameter scale (the LeCun
  init rule, LR 491).
- Jacot, Gabriel, Hongler 2018; Lee et al. 2019 (LR 496): NTK regime — weights
  change negligibly under naive infinite-width training, dynamics expressible
  via the NTK alone.
- Chizat, Oyallon, Bach 2019 (LR 501): coined "lazy" for the linearized
  regime; identified the role of output multiplier in choosing lazy vs rich.
- Mei, Montanari, Nguyen 2018/2019; Rotskoff and Vanden-Eijnden 2018; Chizat
  and Bach 2018 (LR 511-512): mean-field shallow networks — alternative
  infinite-width limit with `[width]^{-1}` final-layer scaling that admits
  feature learning.
- Geiger et al. 2020; Yang and Hu 2021 (LR 512-513): extension to arbitrary
  depth; this is the "Maximal Update Parameterization" (μP) used in §2.4.
- Bordelon et al. 2024b; Chizat 2025; Chaintron et al. 2026 (LR 541): infinite-
  depth limit with `[depth]^{-1}` per-layer scaling → Neural-ODE-like
  smooth limit (Chen et al. 2018 cited as conceptual precursor).
- Bordelon et al. 2023; Yang et al. 2023b (LR 543): infinite-depth limit with
  `[depth]^{-1/2}` scaling → SDE-driven residual stream (a different limit
  from the smooth one).
- Hoffmann et al. 2022 (LR 600-601): joint data-parameter scaling limits,
  required for compute-optimal scaling laws (Chinchilla-style).

## Quantitative claims (if any)

The exponents are explicit:
- Initialization scale `[width]^{-1/2}` → lazy/NTK regime (LR 488-491, citing
  Neal 1996 / LeCun et al. 1998).
- Final-layer downscaling `[width]^{-1}` → rich/feature-learning regime (LR
  504-505, citing Mei et al. and Chizat-Bach).
- Per-layer suppression `[depth]^{-1}` → smooth-flow infinite-depth limit (LR
  541).
- Per-layer suppression `[depth]^{-1/2}` → SDE-driven infinite-depth limit (LR
  543).

These exponents are NOT round inflated numbers; they are exact mathematical
choices defining the parameterization, and they trace back to the cited primary
works (Yang and Hu 2021 for μP; Bordelon et al. 2023 for the depth SDE limit).

## Counter-results / known limitations

The paper itself flags multiple unresolved tensions:

- Dey et al. 2025 (LR 544): the two infinite-depth limits "converge to
  qualitatively different solutions in realistic architectures such as
  transformers"; the paper concedes "It is not yet clear which is the more
  important limit to study" (LR 545). This is an internal admission of an
  unresolved choice.
- The Discretization Hypothesis is stated as unproven (LR 624). The paper says
  it has "implicitly underpinned much important work" but flags it for Open
  Direction 5. The contrapositive — that finite-size effects could deliver
  benefits unattainable in any limit, which would falsify the hypothesis —
  is named (LR 628-630) but no falsifying paper is cited.
- The brief warns NOT to conflate NTK and mean-field — the paper itself is
  careful here (LR 488-501 for NTK; LR 503-515 for mean-field). I did NOT
  find primary papers explicitly disputing the lazy/rich dichotomy; "none
  located" is the honest answer for §2.2.

## Strength assessment: **moderate to strong** (regime-dependent)

The mathematical content of the limits — NTK derivation (Jacot et al. 2018),
mean-field shallow nets (Mei et al., Rotskoff-Vanden-Eijnden, Chizat-Bach),
μP (Yang-Hu 2021) — is rigorously established with theorems in the primary
literature. The lazy/rich dichotomy and its dependence on scaling exponents
are well-supported. **Weaker** is the further claim that these limits
"reveal fundamental behavior" of practical finite models — this depends on
the Discretization Hypothesis, which the paper itself concedes is unproven
(LR 624). The infinite-depth picture has TWO live competing limits with no
resolution (Dey et al. 2025). Net: the math is strong; the bridge from
infinite to practical is a research program in progress.

## Notes for downstream lanes

- Lane C: the Discretization Hypothesis (LR 615-630) is the load-bearing
  philosophical claim of §2.2. Any paper-level summary that skips it is
  underselling the section's epistemic structure.
- Lane D: μP is the primary applied artifact from this section — it shows up
  again in §2.4 (LR 882-911) with Yang et al. 2022 as the concrete transfer
  result. Treat μP/μTransfer specifically; do not generalize "limits work" to
  unrelated hyperparameters.
- The "hundreds of billions of parameters and trillions of tokens" framing
  (LR 449-450) is a stylized fact, not a primary-cited claim; if downstream
  lanes need a specific number, cite Hoffmann et al. 2022 or a named training
  run, not §2.2.
