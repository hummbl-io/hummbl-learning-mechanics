# Evidence Log — Lane B pillar audit

Every quoted/paraphrased claim with the line range in
`paper/2604.21691v1.txt` and the underlying primary citation. Format:

`<claim>` — paper LR `<range>` (PDF p`<page>`); primary citation = `<key>`.

Where the paper makes a structural assertion without a primary cite (e.g. the
"hundreds of billions of parameters" framing), this is flagged.

## Pillar A (§2.1)

- "Deep learning is particularly amenable to [the solvable-settings] approach" — LR 312-316; primary = synthesis-paper editorial framing, no single primary cite.
- Deep linear network architecture eq. `f = W_L … W_1 x` — LR 322-325 (eq. 1); primary = Saxe et al. 2014 (architecture); Baldi and Hornik 1989 (saddle-point landscape).
- "Saddle-point-dominated loss landscapes" — LR 328; primary = Baldi and Hornik 1989.
- "Sharp phase transitions and separation of timescales" — LR 329; primary = Gissin et al. 2019; Atanasov et al. 2021.
- "Edge-of-stability oscillations with gradient descent" in deep linear nets — LR 330; primary = Even et al. 2023.
- "Strong initialization-dependent inductive biases" — LR 330-331; primary = Woodworth et al. 2020; Kunin et al. 2024.
- Saxe et al. 2014 sequential-singular-value learning result — LR 362-368, 376-378 (Fig 1a); primary = Saxe et al. 2014.
- "Greedy low-rank bias hypothesized to benefit generalization" — LR 378-379; primary = Lampinen and Ganguli 2018; Kalimeris et al. 2019; Simon et al. 2023b.
- NTK linearization eq. `f_lin = f(x; θ_0) + ∇f(x;θ_0)(θ-θ_0)` — LR 386-390 (eq. 2); primary = Jacot, Gabriel, Hongler 2018; Lee et al. 2019.
- NTK regime drives any architecture in suitable limits — LR 393-395; primary = Jacot et al. 2018; Lee et al. 2019; Chizat et al. 2019; Liu et al. 2020.
- Language model fine-tuning occurs in near-linearized regime — LR 395-396; primary = Malladi et al. 2023; Ren and Sutherland 2025.
- NTK final predictor = kernel ridge regression — LR 401-402; primary = Jacot et al. 2018.
- Fig 1b reproduces Simon et al. 2023a Fig 2 — LR 369; primary = Simon et al. 2023a (eigenframework).
- NTK fails to capture feature learning, leading to "overly pessimistic predictions for sample complexity" — LR 416-418; primary = Ghorbani et al. 2020; Vyas et al. 2022. **This is a paper-acknowledged counter to the claim that linearization adequately models DL.**
- Nonlinear toy: Gaussian inputs, single/multi-index models, NN beats kernel — LR 428-431; primary = Abbe et al. 2022; Damian et al. 2022b; Bietti et al. 2022; Ba et al. 2022; Dandi et al. 2023.
- Two-layer quadratic-activation networks: exact asymptotics, dynamics, scaling laws — LR 433-435; primary = Erba et al. 2025; Ben Arous et al. 2025; Defilippis et al. 2025; Ren et al. 2025.
- Paper's internal admission: "no unified framework has emerged" for fully nonlinear toys — LR 443-445.

## Pillar B (§2.2)

- "Hundreds of billions of parameters … trillions of tokens" — LR 449-450; **stylized fact, no primary cite given**. If a downstream lane needs a number, cite Hoffmann et al. 2022 or a specific named training run.
- Ideal gas law analogy `PV = nRT` for the thermodynamic-limit metaphor — LR 456-457; primary = standard physics, no DL primary needed.
- LeCun init rule `[width]^{-1/2}` — LR 488-491; primary = Neal 1996; LeCun et al. 1998; Poole et al. 2016.
- Naive infinite-width training → weights change negligibly, dynamics linear in parameters — LR 492-496; primary = Jacot et al. 2018; Lee et al. 2019.
- "Lazy" coined for linearized regime — LR 501; primary = Chizat et al. 2019.
- Mean-field shallow networks (downscale final layer by `[width]^{-1}`) — LR 511-512; primary = Mei et al. 2018, 2019; Rotskoff and Vanden-Eijnden 2018; Chizat and Bach 2018.
- Extension to arbitrary depth = μP — LR 512-513; primary = Geiger et al. 2020; Yang and Hu 2021.
- Hidden features change over time, adapting to data — LR 518-520; primary = Bordelon and Pehlevan 2022.
- Subpopulations of neurons specialize — LR 520-523; primary = Aubin et al. 2018; Goldt et al. 2019; Ren et al. 2025; Mei et al. 2018; Abbe et al. 2022; Moniri et al. 2023; Cui et al. 2024; Defilippis et al. 2025; Erba et al. 2025; Montanari and Wang 2026.
- Greedy low-rank bias for small init — LR 524-526; primary = Saxe 2015; Atanasov et al. 2021, 2025.
- Lazy/rich behavior at finite width — LR 528-531; primary = Chizat et al. 2019; Maennel et al. 2018; Woodworth et al. 2020. Fig 2 reproduces Chizat et al. 2019.
- Infinite depth limit smooth (`[depth]^{-1}` scaling) — LR 540-541; primary = Bordelon et al. 2024b; Chizat 2025; Chaintron et al. 2026; Chen et al. 2018 (Neural ODE conceptual precursor).
- Infinite depth limit SDE-driven (`[depth]^{-1/2}`) — LR 542-543; primary = Bordelon et al. 2023; Yang et al. 2023b.
- Two depth limits give different transformer behavior — LR 544-545; primary = Dey et al. 2025. **Paper concedes: "It is not yet clear which is the more important limit to study."**
- Joint scaling limits required for compute-optimal scaling laws — LR 600-601; primary = Hoffmann et al. 2022.
- Discretization Hypothesis named, not proven — LR 615-630. Paper-internal claim. Open Direction 5.

## Pillar C (§2.3)

- "Deep learning is highly measurable" — LR 634; editorial framing.
- Neural scaling laws — power law in compute, dataset size, parameters — LR 661-666 (Fig 3); primary = Kaplan et al. 2020; Hestness et al. 2017. **Fig 3 reproduces Kaplan et al. 2020.**
- "We still do not know" what determines scaling exponents — LR 668-669. Paper's own admission. Open Direction 7.
- Candidate exponent explanations — LR 670-672; primary = Sharma and Kaplan 2022; Bahri et al. 2024; Liu et al. 2025; Cui et al. 2021; Bordelon et al. 2024a; Michaud et al. 2023; Ren et al. 2025; Defilippis et al. 2025.
- Architecture/optimizer dependence of exponents — LR 672-673; primary = Barkeshli et al. 2026.
- Recent progress toward predicting exponents — LR 674; primary = Cagnetta et al. 2026.
- Edge of stability: sharpness rises ("progressive sharpening") then plateaus near `2/η` — LR 686-688 (Fig 4); primary = Cohen et al. 2021a. **Fig 4 reproduces Cohen et al. 2021a — three architectures (FC, VGG, ResNet) on CIFAR-10.**
- Progressive sharpening provable in deep linear nets — LR 690-691; primary = Even et al. 2023; Yoo et al. 2025.
- Why sharpness stabilizes at `2/η`: third-order curvature explanation — LR 692-695; primary = Damian, Nichani, Lee 2022a.
- EOS dynamics = smooth GF + oscillations — LR 717-719; primary = Cohen et al. 2025.
- Neural collapse: final-layer reps cluster around class means; means form regular simplex — LR 725-728; primary = Papyan, Han, Donoho 2020.
- Theory of neural collapse via cross-entropy + weight decay energy minimization — LR 728-729; primary = Zhu et al. 2021.
- Neural feature ansatz `W_1^T W_1 ≈ E[∇_x f ∇_x f^T]` — LR 733-736 (eq. 3); primary = Radhakrishnan et al. 2024.
- "Heuristic and inexact" — paper's own caveat — LR 738.
- Partial theoretical explanations of neural feature ansatz — LR 740-742; primary = Ziyin et al. 2024; Boix-Adsera et al. 2025. (Boix-Adserà = canonical author #4 on 2026 paper — self-citation noted.)
- Gradient-flow conservation law `W_ℓ^T W_ℓ - W_{ℓ+1} W_{ℓ+1}^T` — LR 744-746; primary = Saxe et al. 2014; Du et al. 2018; Arora et al. 2019a.
- Noether-principle generalization to symmetries — LR 747-749; primary = Kunin et al. 2021 ("Neural Mechanics" — distinct from "learning mechanics" per AUTHORS_CANONICAL.md note); Tanaka and Kunin 2021; Marcotte et al. 2024a,b.

## Pillar D (§2.4)

- Linear scaling rule (double η + double batch size) — LR 791-792; primary = Goyal et al. 2017.
- SGD-as-SDE predicts linear scaling — LR 793-795; primary = Mandt, Hoffman, Blei 2017; Jastrzebski et al. 2017; Chaudhari and Soatto 2018; Li, Wang, Liu, E 2019; Li et al. 2021b.
- Adaptive optimizer scaling: η scales with √(batch size) — LR 795-797; primary = Malladi et al. 2022.
- Critical batch size: hyperbolic Pareto frontier — LR 802-808; primary = Ma et al. 2018; Jain et al. 2018; McCandlish, Kaplan, Amodei 2018; Shallue et al. 2019.
- Generalization and compressibility affected by optimizer choice — LR 811-812; primary = Keskar et al. 2016; Schulman and Lab 2025; Catalan-Tatjer et al. 2025; Barsbey et al. 2025.
- Optimizers regularize Hessian curvature — LR 821-823; primary = Keskar et al. 2016; Jastrzebski et al. 2017; Cohen et al. 2021a.
- Third-order Taylor explanation of curvature regularization — LR 826-829; primary = Blanc et al. 2020; Li et al. 2021c; Damian et al. 2021; Wen et al. 2022; Li et al. 2025.
- Full-batch training trajectory = curvature-penalized gradient flow — LR 829-833; primary = Cohen et al. 2025.
- Stochastic case partial — LR 838-841; primary = Pesme et al. 2021; Chen et al. 2024.
- Tensor Programs framework: `η = η_0 · [width]^c` — LR 882-884; primary = Yang and Hu 2021; Yang and Littwin 2023.
- NTP vs μP dichotomy at infinite width — LR 887-908; primary = Yang and Hu 2021. Two parameterizations: NTP (lazy, features frozen) and μP (rich, features evolve).
- μTransfer 13M → 6.7B parameters — LR 871-877 (Fig 5 caption); primary = Yang et al. 2022. **Fig 5 reproduces Yang et al. 2022.** Ratio = ~500x; arithmetic verified.
- Asymptotic-vs-finite gap — LR 913-915. Paper's own caveat.
- Spectral statistics stabilize across widths — LR 915-916; primary = Noci et al. 2024; Ghosh et al. 2025; Hayou 2025.
- Depth scaling extension — LR 918-919; primary = Yang et al. 2023b; Bordelon et al. 2023; Dey et al. 2025.

## Pillar E (§2.5)

- Convnets vs transformers: similar performance with matched compute/data — LR 947-949; primary = Liu et al. 2022; Smith et al. 2023.
- Diffusion: transformers and UNets generate near-identical images from same noise — LR 950-951 (Fig 6a); primary = Zhang et al. 2024.
- Locality + geometric adaptivity → quantitative diffusion predictions — LR 953-955; primary = Kadkhodaie et al. 2024; Kamb and Ganguli 2025; Niedoba et al. 2025. (Kamb = canonical author #10 — self-citation noted.)
- No-free-lunch theorem — LR 957-958; primary = Wolpert 1996.
- Power-law spectra, sparsity, multiscale in image/audio — LR 960-961; primary = Olshausen and Field 1996; Mallat 1999.
- Zipf's law in text — LR 962-963; primary = Li 2002; Piantadosi 2014.
- Hierarchical/compositional models for images and text — LR 963-964; primary = Cagnetta et al. 2024, 2025; Sclocchi et al. 2025.
- Representational similarity across init/widths/architectures — LR 970-971; primary = Raghu et al. 2017; Kornblith et al. 2019; Bansal et al. 2021; Huh et al. 2024; Moschella et al. 2022.
- Cross-dataset rep similarity (ImageNet ↔ Places-365) — LR 972-973; primary = Lenc and Vedaldi 2015.
- Cross-modality (vision ↔ language) rep alignment grows with size = "Platonic representation" — LR 974-975 (Fig 6b); primary = Bansal et al. 2021; Huh et al. 2024.
- Random feature convergence by LLN — LR 977; primary = Rahimi and Recht 2007; Guth et al. 2024. (Guth = canonical author #8 — self-citation noted.)
- Deep linear net rep convergence from SGD implicit reg — LR 978; primary = Ziyin and Chuang 2025.
- Identifiability theory — LR 980-983; primary = Hyvärinen et al. 2024; Klindt et al. 2020; Zimmermann et al. 2021; Reizinger et al. 2024, 2025.
- Similarity at the level of individual neurons — LR 983-985; primary = Li et al. 2015; Dravid et al. 2023; Khosla et al. 2024.
- Similar reps in ANNs and biological NNs — LR 985-986; primary = Olshausen and Field 1996; Yamins et al. 2014; McIntosh et al. 2016.
- ANN/bio correspondence "controversial" — LR 987; primary = Bowers et al. 2023. **Counter-result.**
- Convergence to universal reps "depends crucially on the chosen comparison metric" — LR 989-990; primary = Gröger et al. 2026. **Strongest named counter-result in the entire paper.**
- Subliterature on similarity metrics — LR 991-993; primary = Sucholutsky et al. 2023; Klabunde et al. 2025; Harvey et al. 2024; Williams 2024.
- "Range of settings … and its extent are not fully known" — LR 988-989. Paper's own caveat. Open Direction 10.

## Author canonical-list cross-checks (no discrepancies flagged)

All author names cited in the audit match `bibliography/AUTHORS_CANONICAL.md`:

- Simon (canonical #1) — cited as Simon et al. 2023a (§2.1), Simon et al. 2023b (§2.1).
- Kunin (canonical #2) — cited as Kunin et al. 2021 (§2.3, "Neural Mechanics"); Kunin et al. 2024 (§2.1); Kunin et al. 2025 (§2.1). Note explicit "Neural Mechanics" vs "learning mechanics" distinction preserved.
- Atanasov (canonical #3) — cited as Atanasov et al. 2021 (§2.1, §2.2); Atanasov et al. 2025 (§2.2).
- Boix-Adserà (canonical #4) — cited as Boix-Adsera et al. 2025 (§2.3).
- Bordelon (canonical #5) — cited as Bordelon and Pehlevan 2022, 2023, 2025 (§2.2, §2.4); Bordelon et al. 2023, 2024a, 2024b (§2.2, §2.3, §2.4); Bordelon et al. 2025 (§2.1).
- Cohen (canonical #6) — cited as Cohen et al. 2021a (§2.3, §2.4); Cohen et al. 2025 (§2.3, §2.4).
- Ghosh (canonical #7) — cited as Ghosh et al. 2025 (§2.4).
- Guth (canonical #8) — cited as Guth et al. 2024 (§2.5).
- Jacot (canonical #9) — cited as Jacot et al. 2018 (§2.1, §2.2); Jacot et al. 2020, 2021 (§2.1).
- Kamb (canonical #10) — cited as Kamb and Ganguli 2025 (§2.5).
- Karkada (canonical #11) — cited as Karkada et al. 2025, 2026 (§2.1, §2.5).
- Michaud (canonical #12) — cited as Michaud et al. 2023 (§2.3).
- Ottlik (canonical #13) — not cited in §2.1-§2.5. (Possible: appears elsewhere in paper.)
- Turnbull (canonical #14) — not cited by name in §2.1-§2.5. (Possible: in eigenframework citation chain via Simon et al. 2023a.)

No discrepancies flagged for AUTHORS_CANONICAL.md. Self-citation footprint
is heavy but consistent — the paper is written by the active practitioners
in each pillar.

## Quantitative-claim audit summary

Specific numerical values stated in §2.1-§2.5:
- Width-scaling exponents `-1/2` (NTK) and `-1` (mean-field) — exact mathematical choices, not measurements.
- Depth-scaling exponents `-1` (smooth) and `-1/2` (SDE) — exact mathematical choices, not measurements.
- Sharpness plateau "near `2/η`" — qualitative bound; primary = Cohen et al. 2021a.
- μTransfer span: 13M → 6.7B parameters — primary = Yang et al. 2022; ratio ≈ 515x; verified by arithmetic.
- "Hundreds of billions of parameters … trillions of tokens" — stylized fact (LR 449-450). NOT a primary-cited measurement. Flagged for any downstream lane that uses it.

**No retraction trigger**: no claim in this audit exceeds 10x its primary
source value. The "stylized fact" framing of model scale (LR 449-450) should
be replaced with a specific primary citation if used downstream.
