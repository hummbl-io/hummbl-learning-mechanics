# Pillar C — Empirical laws (§2.3)

**Source**: `paper/2604.21691v1.txt` LR 632-766 (PDF p11-13). Verified
directly from PDF text in this audit.

## What the paper claims

Aggregate macroscopic statistics — test loss, sharpness of the Hessian,
representation geometry, first-layer weight Gram matrices, conserved
quantities — sometimes follow simple, falsifiable laws. The paper highlights
four examples: **neural scaling laws** (test loss as a power law in compute,
data, parameters), **edge-of-stability** sharpness dynamics, **neural
collapse**, and the **neural feature ansatz**, plus **gradient-flow
conservation laws**. The general "lesson for theorists" (LR 758-765) is to
look for top-down empirical regularities — but with the caveat that "most
macroscopic statistics don't obey a simple and general mathematical law."

## Primary evidence the paper adduces

- Kaplan et al. 2020; Hestness et al. 2017 (LR 663): neural scaling laws —
  test loss decays as a power law in compute, data, and parameters. Figure 3
  is reproduced from Kaplan et al. 2020.
- Cohen et al. 2021a (LR 688): edge of stability — sharpness rises during
  "progressive sharpening," then plateaus near `2/η` for full-batch GD with
  learning rate `η`. Figure 4 reproduces Cohen et al. 2021a's experiments
  across three architectures on CIFAR-10 (FC, VGG, ResNet).
- Damian, Nichani, Lee 2022a (LR 694-696): explanation of why sharpness
  stabilizes at `2/η` from third-order coarse curvature properties.
- Cohen et al. 2025 (LR 717): decomposition of edge-of-stability dynamics
  into smooth time-averaged gradient flow plus oscillations in unstable
  directions.
- Papyan, Han, Donoho 2020 (LR 725): neural collapse — final-hidden-layer
  representations cluster around class means, which form a regular simplex.
- Zhu et al. 2021 (LR 729): theoretical explanation of neural collapse as
  energy minimization for cross-entropy loss with weight decay.
- Radhakrishnan et al. 2024 (LR 733): the neural feature ansatz —
  `W_1^T W_1 ∝ E[∇_x f(x;θ) ∇_x f(x;θ)^T]` (eq. 3, LR 736).
- Saxe et al. 2014; Du et al. 2018; Arora et al. 2019a (LR 746): gradient-flow
  conservation law `W_ℓ^T W_ℓ - W_{ℓ+1} W_{ℓ+1}^T` is conserved in linear
  networks.
- Kunin, Sagastuy-Breña et al. 2021 (LR 748): Noether-principle generalization
  — conserved quantities arise from continuous symmetries of the
  parameterization. (Daniel Kunin is canonical author #2 on the 2026 paper;
  cited 2021 work is "Neural Mechanics" — see AUTHORS_CANONICAL.md note that
  "Neural Mechanics" ≠ "learning mechanics".)

## Quantitative claims (if any)

- **"Sharpness near 2/η"** (LR 687-688) — primary citation Cohen et al.
  2021a. The paper does NOT claim a specific decimal value of η or a specific
  exponent of decay; the claim is structural ("plateau near 2/η"). The
  reproduced figure shows sharpness landing within roughly 10% of the
  predicted bound across η ∈ {2/20, 2/50, 2/80, 2/110} for the FC net (LR
  697-707). I did not extract the exact figure-axis values; downstream lanes
  needing them should cite Cohen et al. 2021a directly, NOT this synthesis.
- **Power-law form of scaling laws** (LR 663-666): "predictable power law
  function governed by only three scalar variables: compute, the amount of
  data, and the network's size." NO specific exponent value (e.g., loss-vs-
  parameters slope α_N) is asserted in the paper's prose for §2.3. The
  brief's warning that "scaling law numbers vary by ±0.5 in exponent across
  labs" is therefore not directly violable here, but downstream lanes that
  cite specific exponents (e.g., Kaplan's α_N ≈ 0.076) MUST cite Kaplan et
  al. 2020 by section/equation, not this synthesis paper.
- The neural feature ansatz (eq. 3, LR 736) is stated as `W_1^T W_1 ≈ E[...]`
  — proportionality, not numerical equality. Radhakrishnan et al. 2024 is
  the primary source for the empirical fit quality.

No round-number quantitative claim >10x the primary value is asserted in this
section, by design (the paper avoids reciting Kaplan-style exponents in §2.3
prose).

## Counter-results / known limitations

- The paper itself states (LR 668-675) that no a priori prediction of scaling
  law exponents from dataset/architecture properties is currently possible
  (Open Direction 7). It cites recent partial progress: Cagnetta et al. 2026.
- Sharma and Kaplan 2022, Bahri et al. 2024, Liu et al. 2025, Cui et al.
  2021, Bordelon et al. 2024a, Michaud et al. 2023 (LR 670-672): MULTIPLE
  competing data-side explanations for the power-law form (data-manifold
  dimension, feature superposition, latent task structure). The existence of
  multiple non-converged candidate explanations is itself a known limitation
  (Open Direction 7).
- Barkeshli et al. 2026 (LR 672-673): scaling law exponents "may also depend
  on details of the architecture and optimizer" — a counter to purely data-
  side accounts.
- The neural feature ansatz is stated as "heuristic and inexact" (LR 738) by
  the paper itself, and only "partial theoretical explanations" exist (LR
  740-742, citing Ziyin et al. 2024 and Boix-Adsera et al. 2025 — note
  Boix-Adserà is canonical author #4 on the 2026 paper).
- I did NOT locate, within §2.3, a named primary paper that disputes the
  edge-of-stability phenomenon itself. Cohen et al. 2021a's empirical claim
  appears to be widely replicated (the paper cites Cohen et al. 2025 as
  follow-up rather than a refutation). "None located within §2.3" is honest.
- I did NOT locate, within §2.3, a named primary paper challenging neural
  collapse. The phenomenon's robustness across architectures has been
  reported in the primary literature; the paper does not flag a contrary
  result. [UNVERIFIED for the broader literature beyond §2.3.]

## Strength assessment: **strong (for the existence of laws), moderate (for
their explanations)**

The empirical phenomena themselves — power-law scaling (Kaplan 2020, Hestness
2017), edge of stability (Cohen 2021a, replicated across 3 architectures in
Fig 4), neural collapse (Papyan 2020), gradient-flow conservation (Saxe 2014,
Du 2018, Arora 2019a) — are well-established primary results that have been
replicated. **The mechanistic explanations are weaker**: scaling-law
exponents are not predictable a priori (Open Direction 7); the neural feature
ansatz is "heuristic and inexact" by the paper's own admission; multiple
competing data-side accounts of scaling exist. The pillar's claim that
empirical laws exist is strong; the claim that they will be explained from
first principles is a research program, not an established result.

## Notes for downstream lanes

- Lane C (citation map): when downstream synthesis cites scaling-law
  exponents, the canonical primary citation is **Kaplan et al. 2020**, with
  Hestness et al. 2017 as the earlier independent observation. NEVER cite
  this 2026 paper as the primary for an exponent value.
- Lane D: the brief flags "scaling law numbers vary by ±0.5 in exponent
  across labs" — this is NOT directly stated in §2.3 of the paper, but is a
  known feature of the literature (e.g., differences between Kaplan 2020 and
  Hoffmann 2022). Tag any downstream specific-exponent claim with its
  primary source.
- The neural feature ansatz (eq. 3, LR 736) and gradient-flow conservation
  (LR 744-753) both have Daniel Kunin (canonical author #2) as a contributor
  in cited follow-up work. This is consistent self-citation, not
  mis-attribution, but noted for transparency.
