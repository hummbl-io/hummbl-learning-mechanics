# Pillar Strength Matrix — net assessment across 5 pillars

**Method**: For each pillar, the audit asks two distinct questions:
(1) Are the empirical/mathematical phenomena themselves well-supported by
primary literature? (2) Is the further claim that these phenomena reveal a
unified theory of deep learning supported, or is it a research program in
progress? Both numbers are reported because they often diverge.

| # | Pillar (§)                          | Phenomena | Unified-theory claim | Net rating | Strongest primary cite | Most damaging counter / open caveat |
|---|-------------------------------------|-----------|----------------------|------------|-------------------------|-------------------------------------|
| A | Solvable settings (§2.1)            | strong    | moderate             | **moderate** | Saxe et al. 2014; Jacot/Gabriel/Hongler 2018 | Ghorbani et al. 2020; Vyas et al. 2022 (NTK mispredicts feature-learning sample complexity); paper concedes "no unified framework" for nonlinear toys (LR 443-445) |
| B | Tractable limits (§2.2)             | strong    | moderate             | **moderate-strong** | Yang and Hu 2021 (μP); Jacot et al. 2018 (NTK) | Discretization Hypothesis is unproven (LR 624); Dey et al. 2025 — two infinite-depth limits give different transformer behavior (LR 544-545) |
| C | Empirical laws (§2.3)               | strong    | moderate             | **strong (existence) / moderate (explanation)** | Kaplan et al. 2020 (scaling); Cohen et al. 2021a (edge of stability); Papyan et al. 2020 (neural collapse) | No a priori prediction of scaling exponents (Open Direction 7); neural feature ansatz is "heuristic and inexact" (LR 738) |
| D | Hyperparameter theories (§2.4)      | strong    | strong (for μP), moderate (broader) | **strong** | Yang and Hu 2021 (framework); Yang et al. 2022 (μTransfer 13M→6.7B) | Asymptotic-vs-finite gap (LR 913-915); curvature-regularization story incomplete for stochastic+adaptive optimizers (LR 838-841) |
| E | Universal phenomena (§2.5)          | moderate  | weak-to-moderate     | **moderate** | Zhang et al. 2024 (diffusion); Huh et al. 2024 (Platonic) | Gröger et al. 2026 — convergence is metric-dependent (LR 989-990); Bowers et al. 2023 — ANN-bio NN correspondence "controversial" (LR 987) |

## Cross-pillar observations

1. **Pattern of internal honesty**: in every pillar the paper itself flags
   open problems and counter-results (Open Directions 1, 5, 7, 10 are pillar-
   specific). This is unusually self-aware for a synthesis paper and limits
   the inflation risk for a downstream auditor.

2. **The strongest applied artifact is μTransfer** (Pillar D). It has a
   clean mathematical framework (Yang and Hu 2021), a dramatic empirical
   demonstration (Yang et al. 2022 — 13M→6.7B parameter transfer), and is
   already in production use in industry. If the synthesis paper has a
   single load-bearing example for "theory has practical impact," this is it.

3. **The weakest pillar by epistemic standard is E** (universal phenomena),
   because the paper is most exposed there to the gap between observation
   and unified principle. Gröger et al. 2026 is the single most damaging
   named counter-result in the entire paper — it directly attacks the
   metric-dependence of representational similarity claims.

4. **Pillar A's deep-linear-vs-nonlinear gap** is the trap the brief warned
   about. The paper navigates it carefully (using "closely mirrors" rather
   than "extends to"), but downstream lanes synthesizing the paper must NOT
   relax this caveat.

5. **Quantitative claim audit**: I did NOT find a single quantitative claim
   in §2.1-§2.5 that exceeds 10x its primary source value. The closest
   "large number" is the μTransfer 13M→6.7B ≈ 500x model size ratio
   (Pillar D), which is correct per Yang et al. 2022. No retraction trigger.

6. **Author self-citation footprint**: canonical authors of the 2026 paper
   appear as cited authors in their pillar areas (Simon in §2.1; Bordelon
   and Pehlevan in §2.2 and §2.4; Kunin in §2.3 conservation laws; Kamb,
   Karkada, Guth in §2.5). All cross-checked against AUTHORS_CANONICAL.md;
   no discrepancies. Self-citation is heavy but not hidden.

## Recommended use of this matrix downstream

- **Lane C (citation map)**: each row's "Strongest primary cite" is the
  spine cite for that pillar. The "Most damaging counter" should appear in
  the citation map as an explicit caveat link.
- **Lane D (deck/pitch)**: Pillar D is the strongest "theory pays off"
  example. Pillar E is the weakest — present universality as an emerging
  observation, not a settled principle.
- **Open-questions tracking**: each pillar maps to one or more of the 10
  Open Directions (A→1, B→5, C→7+8, D→6, E→10).
