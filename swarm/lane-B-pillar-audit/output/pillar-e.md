# Pillar E — Universal phenomena (§2.5)

**Source**: `paper/2604.21691v1.txt` LR 922-1003 (PDF p16-17). This section
is verified in Lane A v2's canonical-summary; this audit independently re-
reads from PDF and cross-checks primary citations.

## What the paper claims

Despite the diversity of architectures, datasets, and objectives, deep learning
exhibits universal phenomena from three viewpoints: **(1) universal inductive
biases** — different architectures reach comparable performance with matched
compute/data; **(2) universal structure in data** — power-law spectra, Zipf's
law, hierarchical/compositional structure across modalities; **(3)
universality in representations** — learned features converge across
initializations, widths, architectures, and (in the strongest version) across
modalities (the "Platonic representation" hypothesis). The paper draws an
analogy to **renormalization group** in physics and **convergent evolution** in
biology (footnote 8, LR 939-942).

## Primary evidence the paper adduces

- Liu et al. 2022; Smith et al. 2023 (LR 949): convolutional networks vs
  transformers in vision reach similar performance under matched compute,
  data, training recipes.
- Zhang et al. 2024 (LR 950-951): in diffusion, transformers and UNets
  generate near-identical images from the same noise samples (Figure 6a).
- Kadkhodaie et al. 2024; Kamb and Ganguli 2025; Niedoba et al. 2025 (LR
  954-955): inductive biases toward locality and geometric adaptivity yield
  quantitative predictions for diffusion. (Mason Kamb is canonical author #10
  on the 2026 paper — Kamb-Ganguli 2025 is a self-citation, consistent with
  AUTHORS_CANONICAL.md.)
- Olshausen and Field 1996; Mallat 1999 (LR 961): power-law spectra and
  multiscale structure in images; sparsity → wavelet bases.
- Li 2002; Piantadosi 2014 (LR 962-963): Zipf's law in text; word frequencies
  obey a power-law distribution across natural and artificial languages.
- Cagnetta et al. 2024, 2025; Sclocchi et al. 2025 (LR 963-964): hierarchical
  / compositional models for both images and text.
- Wolpert 1996 (LR 957-958): no-free-lunch theorem — sets up the necessity of
  data-specific structure.
- Raghu et al. 2017; Kornblith et al. 2019; Bansal et al. 2021; Huh et al.
  2024; Moschella et al. 2022 (LR 970-971): representational similarity
  across initializations, widths, architectures.
- Lenc and Vedaldi 2015 (LR 972-973): similar reps across training datasets
  (ImageNet vs Places-365).
- Huh et al. 2024 (LR 974-975, Figure 6b): "Platonic representation" — as
  language models scale, internal reps align with vision-model reps;
  alignment grows with model size.
- Rahimi and Recht 2007; Guth et al. 2024 (LR 977): random feature
  representations converge by law of large numbers. (Florentin Guth is
  canonical author #8 on the 2026 paper — Guth et al. 2024 is a
  self-citation.)
- Ziyin and Chuang 2025 (LR 978): in deep linear nets, representational
  convergence is provable from SGD's implicit regularization.
- Hyvärinen et al. 2024; Klindt et al. 2020; Zimmermann et al. 2021;
  Reizinger et al. 2024, 2025 (LR 980-983): identifiability theory —
  representational convergence at the global optimum of un/self/supervised
  objectives under suitable data-generating processes.
- Yamins et al. 2014; McIntosh et al. 2016 (LR 985-986): similar reps in
  ANNs and biological neural networks (with Olshausen-Field 1996 cited
  again).

## Quantitative claims (if any)

§2.5 is qualitative — the section asserts EXISTENCE of universal phenomena,
not numerical universality constants. No specific exponents, similarity
scores, or transferability percentages are claimed in the text. The Huh et
al. 2024 figure (6b) shows alignment growing with model size on a log-axis
scatter — downstream lanes citing specific values must cite Huh et al. 2024
directly. No round-number claim >10x triggers retraction here.

## Counter-results / known limitations

The paper itself flags substantial caveats:

- Bowers et al. 2023 (LR 987): the extent of ANN-biological NN
  representational correspondence "remains controversial" — explicitly
  flagged by the paper as a counter-result.
- Gröger et al. 2026 (LR 989-990): "apparent convergence to universal
  representations depends crucially on the chosen comparison metric" — a
  direct counter-result naming a specific paper. This is the strongest
  named counter in any pillar.
- Sucholutsky et al. 2023; Klabunde et al. 2025; Harvey et al. 2024;
  Williams 2024 (LR 991-993): an entire subliterature on which similarity
  metric to use — implicitly a counter to naive "representations are
  universal" framing.
- The paper itself states (LR 988-989): "the range of settings in which this
  convergence is observed, and its extent, are not fully known (see Open
  Direction 10)."
- The brief warns: "'universal' is a strong word; cite specifically which
  architectures, datasets, scales." The paper IS careful about this — it
  scopes claims to specific settings (e.g., diffusion: Zhang 2024;
  language↔vision: Huh 2024; ImageNet↔Places-365: Lenc-Vedaldi 2015) rather
  than asserting blanket universality.

## Strength assessment: **moderate (existence of universal-ish phenomena),
weak-to-moderate (universality as a unified principle)**

The empirical observations — that different architectures reach similar
performance under matched compute (Liu 2022, Smith 2023), that diffusion
models generate similar images (Zhang 2024), that representational similarity
exists across some settings (Kornblith 2019, Bansal 2021, Huh 2024) — are
genuine and primary-cited. **However**, the unifying claim of "universality"
is undercut by Gröger et al. 2026's metric-dependence result, which the
paper itself cites as a live caveat. The Platonic representation hypothesis
(Bansal 2021, Huh 2024) is named as a hypothesis, not a result. The
biological-correspondence claim is "controversial" per Bowers et al. 2023.
This is the pillar where the gap between observation and principle is most
visible — and the paper is admirably honest about that.

## Notes for downstream lanes

- Lane C: Open Direction 10 ("In what sense do large models trained
  differently learn similar representations?") is the open problem that
  defines this pillar's epistemic status. Treat universality as a research
  program, not a settled fact.
- Lane D: the brief warns "'universal' is a strong word"; the paper agrees
  and uses "universal phenomena" as a heading for OBSERVATIONS, not for a
  unified principle. Downstream summaries must preserve this distinction.
- Author cross-checks against AUTHORS_CANONICAL.md:
  - Kamb and Ganguli 2025 (LR 954-955) — Mason Kamb is canonical author #10.
  - Karkada et al. 2026 (LR 980) — Dhruva Karkada is canonical author #11.
  - Guth et al. 2024 (LR 977) — Florentin Guth is canonical author #8.
  - All consistent with the frozen author list. No discrepancies flagged.
- The renormalization-group analogy (footnote 8, LR 939-942) is conceptual,
  NOT a technical claim. It is paired with convergent evolution as a dual
  analogy — preserve both when summarizing.
