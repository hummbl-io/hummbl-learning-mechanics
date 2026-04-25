# Canonical Summary — arXiv 2604.21691 v1

**Source**: https://arxiv.org/html/2604.21691 (fetched 2026-04-25)
**Status v1**: PARTIAL — built from arXiv HTML via WebFetch, which uses a small
summarizer model. Quoted text has paraphrase-risk; Lane B should re-verify any
quoted claim against a local PDF before citing in their output.
**Supersedes**: `notes/00-prelim-brief.md` for any conflict.

This file is what subsequent lanes (B, C, D, E) should read first. It is
faithful to the paper's structure but explicit about gaps.

---

## §1 Introduction

### Opening sentence (verbatim per WebFetch)
> "Deep learning is famously a black-box learning method, the most powerful, most inscrutable, and now most technologically important member of the machine learning pantheon."

### §1.1 What's in a mechanics?

The paper opens by analogizing learning to physical mechanics:

> "Mechanics is the branch of physics studying how forces acting on objects determine their movement through space and time. Neural network learning can be thought of in this way: much as an object moves continuously through physical space, learning involves a model moving through parameter space via discrete updates."

#### Seven desiderata for "learning mechanics" (§1.1)

The theory should be:

| # | Desideratum | Description (verbatim per WebFetch) |
|---|---|---|
| 1 | **Fundamental** | "proceeding logically from a first-principles description of neural network training" |
| 2 | **Mathematical** | "making unambiguous quantitative statements about important properties of neural networks" |
| 3 | **Predictive** | "making claims supported by simple, repeatable empirical measurements" |
| 4 | **Comprehensive** | "describing aspects of neural networks' training process, hidden representations, and final weights in a single picture" |
| 5 | **Intuitive** | "being simple, illuminating, and satisfying in its demystification of deep learning" |
| 6 | **Useful** | "serving as the scientific foundation for applied deep learning" — with concrete goals including hyperparameter tuning reduction and dataset design tools |
| 7 | **Humble** | "being solid in what it describes and explicit about what it cannot," acknowledging breakdown outside regimes of applicability |

`[UNVERIFIED via WebFetch summarizer]` — Lane B/C should re-verify exact wording against PDF.

### §1.2 Why learning mechanics matters
[PARTIAL — opening paragraph not yet extracted]

### §1.3 Plan for this paper
[PARTIAL — not yet extracted]

---

## §2 Evidence of an emerging mechanics of learning

### Opening sentence (verbatim per WebFetch)
> "A great cause for optimism that a mechanics of learning is possible is the fact that the essential ingredients of deep learning are both explicit and measurable."

### §2.1 Analytically solvable settings exist

> "A reliable way to build scientific understanding in complex systems is to study pared-down yet representative settings in which quantitative calculations are possible. For example, physics uses representative solvable settings like the harmonic oscillator and the hydrogen atom as sources of intuition for much broader classes of system."

**Subsections**: Linearization in the data; Linearization in the parameters; Beyond linearization.

**Key citations identified**: Saxe et al. 2014; Jacot et al. 2018; Lee et al. 2019; Arora et al. 2019c; Simon et al. 2023a.

### §2.2 Insightful limits reveal fundamental behavior

> "Modern deep learning systems are enormous: they regularly involve hundreds of interacting architectural components comprised of hundreds of billions of parameters and trained on trillions of tokens. With so many interacting degrees of freedom, constructing detailed microscopic theories that track individual parameters in practical systems seems all but hopeless."

**Subsections**: infinite width limit + lazy/rich dichotomy; infinite depth limit; joint scaling limits; the Discretization Hypothesis.

**Key citations identified**: Neal 1996; Jacot et al. 2018; Chizat et al. 2019; Yang and Hu 2021; Bordelon and Pehlevan 2022.

**The Discretization Hypothesis**: a named hypothesis; finite networks may behave as noisy discretizations of infinite-size models. (See §5 Open Direction 5.)

### §2.3 Simple empirical laws capture meaningful macroscopic statistics

> "Deep learning is highly measurable: it is easy to track a vast array of quantities before, during, and after training. While any quantity can be measured, the most lawful are typically aggregate, macroscopic statistics over many weights and samples."

**Subsections**: Neural scaling laws; Weight dynamics at the edge of stability; Coarse properties of hidden representations and weights; Takeaways for theorists.

**Key citations identified**: Kaplan et al. 2020; Hestness et al. 2017; Cohen et al. 2021a; Papyan et al. 2020; Radhakrishnan et al. 2024.

**Specific quantitative claim**:
- Edge of stability: sharpness stabilizes "near 2/η" (η = learning rate). This is a real numerical statement worth Lane B verification — it appears in Cohen et al. 2021a.

### §2.4 Hyperparameters can be disentangled and understood

> "Training a deep learning system involves many numerical knobs, termed 'hyperparameters.' These include optimization hyperparameters such as the learning rate, batch size, momentum, and initialization variance, as well as architecture hyperparameters such as width, and depth."

**Subsections**: Understanding optimization hyperparameters; Disentangling architecture hyperparameters from optimization hyperparameters.

**Key citations identified**: Goyal et al. 2017; Mandt et al. 2017; Jastrzebski et al. 2017; Yang and Hu 2021; Hoffmann et al. 2022.

### §2.5 Universal phenomena appear across settings and tasks

> "as applied deep learning has scaled up and converged on best practices, universal phenomena have increasingly appeared across settings and tasks."

**Subsections**: Universal inductive biases; Universal structure in data; Universality in representations.

**Key citations**: [PARTIAL — not yet extracted]

---

## §3 Relation to other perspectives

The paper positions learning mechanics relative to:

- The statistical perspective (e.g., classical SLT, PAC-Bayes)
- The information-theoretic perspective (e.g., Tishby's information bottleneck)
- Physics of deep learning (Roberts/Yaida, Bahri et al.)
- Perspectives from neuroscience
- Developmental interpretability / singular learning theory (Watanabe lineage)
- Science of deep learning (broader category)

[PARTIAL — paragraph-level content not yet extracted; Lane C should re-fetch]

### §3.1 Learning mechanics ⇄ mechanistic interpretability

The paper's headline claim about the relationship to mech interp:

> "a mechanics of learning…should aspire to be its physics" (while mechanistic interpretability "should aspire…to be its biology").

`[UNVERIFIED via WebFetch summarizer]` — exact phrasing needs PDF check.

#### Learning mechanics → mech interp
Learning mechanics provides "a solid scientific foundation" for mech interp — understanding *why* specific circuits and mechanisms emerge from training.

#### Learning mechanics ← mech interp
Mech interp's circuit-level findings can "ground and constrain" theoretical predictions, providing empirical evidence about which mechanisms actually matter in realistic networks rather than only in idealized settings.

The relationship is described as "symbiotic and mutually supportive."

---

## §4 Reasons for skepticism and responses

The paper considers and responds to **five numbered objections**:

| # | Objection (paraphrased) | Paper's response (paraphrased) |
|---|---|---|
| 1 | "Researchers have tried for decades; if a theory existed we'd have found it." | The questions have changed — from classical mathematical (expressivity, generalization) to scientific (describing complex empirical systems). Tech often precedes theory: steam engines before thermodynamics, airplanes before aerodynamics. |
| 2 | "Theory only handles primitive objects (deep linear nets, kernels) — too far from LLMs." | Tractable settings provide essential scaffolding. Scaling laws now guide practice; hyperparameter scaling rules work across scales; finite-width corrections are being studied. Theory need not explain everything at once. |
| 3 | "Microscopic theories are too zoomed in to see high-level behavior." | Learning mechanics deliberately operates at the right level — coarse aggregate statistics, like classical mechanics describing macroscopic motion. |
| 4 | "We need a theory of data, not deep learning." | Both are needed. Architecture, data, task, learning rule interact fundamentally. |
| 5 | "AI will understand itself before we do." | Human-understandable theory enables reliable engineering, supports safety, advances neuroscience, and provides independent validation for governance and trust. |

`[UNVERIFIED via WebFetch summarizer]` — Lane D should obtain verbatim
objection text and verbatim responses for steel-manning.

---

## §5 Open directions in learning mechanics

[PARTIAL — see `open-questions-from-paper.md` for what was extracted; only directions 1, 4, 5, 7, 8 surfaced via WebFetch. Numbered gaps suggest more exist.]

---

## §6 How to get involved in the development of learning mechanics

### §6.1 Tenets for getting started
[PARTIAL — not extracted; WebFetch view truncated]

---

## Known limitations of this v1 summary

1. **WebFetch summarization risk**: All quoted text passed through a small summarizer model. Lane B/C/D should download the PDF (`paper/2604.21691v1.pdf`, gitignored) and verify any quoted claim before propagating.
2. **No page numbers**: arXiv HTML lacks page numbers; mapping to PDF page ranges requires `pdftotext -layout`.
3. **§2.5 citations missing**.
4. **§5 partial**: directions 1, 4, 5, 7, 8 extracted; 2, 3, 6, and any beyond 8 not extracted.
5. **§6 partial**: tenets list not extracted.
6. **§1.2, §1.3 paragraph content not extracted**.
7. **Affiliation update applied**: arXiv title page shows Daniel Kunin at UC Berkeley (not Stanford as in the prelim brief). `bibliography/AUTHORS_CANONICAL.md` has been updated to match arXiv. Other corrections: Boix-Adserà at Penn (not NYU/Apple); Cohen and Ghosh at Flatiron Institute; Kamb at Stanford (not unspecified); Michaud at Astera Institute. Simon's affiliation is "UC Berkeley and Imbue."

## Lane A v2 — recommended next steps

1. Download PDF locally: `curl -L https://arxiv.org/pdf/2604.21691 -o paper/2604.21691v1.pdf` (gitignored)
2. `pdftotext -layout paper/2604.21691v1.pdf paper/2604.21691v1.txt`
3. Re-extract §5 Open Directions in full (all numbered items)
4. Re-extract §6.1 Tenets verbatim
5. Verify the §3.1 "physics ⇄ biology" quote exactly
6. Add page numbers to all section anchors
7. Replace `[UNVERIFIED via WebFetch summarizer]` with verified quotes or `[VERIFIED page X]`
