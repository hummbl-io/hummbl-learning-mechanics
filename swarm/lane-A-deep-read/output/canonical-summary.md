# Canonical Summary — arXiv 2604.21691 v1

**Source**: `paper/2604.21691v1.pdf` (5.4 MB, downloaded 2026-04-25 via Python urllib);
text extracted with `pdftotext -layout` to `paper/2604.21691v1.txt` (2418 lines).
**Status v2**: VERIFIED for §1.1, §1.2, §1.3, §2.5, §3, §3.1, §4, §5, §6, §6.1.
PARTIAL for §2.1-§2.4 (read in v1 via WebFetch — verbatim re-verification deferred to Lane B).
**Supersedes**: `notes/00-prelim-brief.md` and Lane A v1 on any conflict.

Page numbers below are derived from `\f`-separated page breaks in the
extracted text. They should be ±1 reliable. PDF line refs (LR) point into
`paper/2604.21691v1.txt` (gitignored).

---

## Abstract (verbatim, p1, LR ~63-94)

> "In this paper, we make the case that a scientific theory of deep learning is emerging. By this we mean a theory which characterizes important properties and statistics of the training process, hidden representations, final weights, and performance of neural networks. We pull together major strands of ongoing research in deep learning theory and identify five growing bodies of work that point toward such a theory:
>
> 1. solvable idealized settings that provide intuition for learning dynamics in realistic systems;
> 2. tractable limits that reveal insights into fundamental learning phenomena;
> 3. simple mathematical laws that capture important macroscopic observables;
> 4. theories of hyperparameters that disentangle them from the rest of the training process, leaving simpler systems behind; and
> 5. universal behaviors shared across systems and settings which clarify which phenomena call for explanation.
>
> Taken together, these bodies of work share certain broad traits: they are concerned with the dynamics of the training process; they primarily seek to describe coarse aggregate statistics; and they emphasize falsifiable quantitative predictions. We argue that the emerging theory is best thought of as a mechanics of the learning process, and suggest the name **learning mechanics**. **We assert that learning mechanics should be a mathematical theory, grounded in first-principles calculations that closely predict empirics, reliant on well-tested approximations and assumptions, aiming for broad impact across the machine learning stack once it reaches maturity.**
>
> We discuss the relationship between this mechanics perspective and other approaches for building a theory of deep learning, including the statistical and information-theoretic perspectives. **In particular, we anticipate a symbiotic and mutually supportive relationship between learning mechanics and the developing discipline of mechanistic interpretability. Where mechanistic interpretability aims to be the biology of deep learning, learning mechanics should aspire to be its physics, mirroring the complementary relationship between biology and physics in the natural sciences.**
>
> We also review and address common arguments that fundamental theory will not be possible or is not important. We conclude with a portrait of important open directions in learning mechanics and advice for beginners. We host further introductory materials, perspectives, and open questions at learningmechanics.pub."

**Notable**: the boldfaced sentences above were NOT in the arXiv abstract page;
they are visible only in the PDF's title-page abstract.

Correspondence: `james.simon@berkeley.edu`. (Jamie = James.)

---

## §1 Introduction (p2)

**Opening (verbatim)**: "Deep learning is famously a black-box learning method, the most powerful, most inscrutable, and now most technologically important member of the machine learning pantheon."

### §1.1 What's in a mechanics? (p2-3, LR 123-188)

**The mechanics analogy** (verbatim):

> "Mechanics is the branch of physics studying how forces acting on objects determine their movement through space and time. Neural network learning can be thought of in this way: much as an object moves continuously through physical space, learning involves a model moving through parameter space via discrete updates. In the physical sciences, forces come from interactions between components of a system. Similarly, the process of deep learning is shaped by interactions between the parameters, dataset, task, and learning rule. In physics, these forces are mediated by fields; in deep learning, they are mediated by gradients."

**Naming**: "By analogy to classical, continuum, statistical, and quantum mechanics, we suggest the intended theory be called **learning mechanics**."

#### Seven desiderata for learning mechanics (verbatim, p2-3)

The theory should be:

1. **Fundamental** — "proceeding logically from a first-principles description of neural network training. Interim assumptions about network weights, dynamics, and performance will be useful tools, but they should ultimately be explained from first principles."

2. **Mathematical** — "making unambiguous quantitative statements about important properties of neural networks. No mechanics is a qualitative science; neither will be learning mechanics."

3. **Predictive** — "making claims supported by simple, repeatable empirical measurements. We have excellent experimental control of our system, and every major development should be unambiguously verified in experiment."

4. **Comprehensive** — "describing aspects of neural networks' training process, hidden representations, and final weights in a single picture. It is worth emphasizing that this theory will not — and should not — aim to describe everything. A map at the full resolution of the world would be the size of the world and thus of little use. What we seek instead is a theory that operates at the right level of resolution — one that sacrifices detail in favor of insight."

5. **Intuitive** — "being simple, illuminating, and satisfying in its demystification of deep learning. Like physics, learning mechanics should strive for simple insight over technical complexity."

6. **Useful** — "serving as the scientific foundation for applied deep learning as physics does for other forms of engineering. Concrete goals should include greatly reducing the need for hyperparameter tuning, giving predictive tools for dataset design, and providing rigorous foundations for AI safety work."

7. **Humble** — "being solid in what it describes and explicit about what it cannot. Every branch of physical science has a regime of applicability outside of which it breaks down, and these boundaries are taught together with the science so that it may be used reliably."

### §1.2 Why learning mechanics matters (p3-4, LR 190-217)

Three categories of reason:

- **Scientific**: technology often precedes theory — "steam engines' role in motivating thermodynamics, which went on to explain much more than engine efficiency. A similar story played out in flight: the development of airplanes through trial and error and inspiration from the natural world helped motivate aerodynamic theory." Learning mechanics may also "shed light on our own biological intelligence, with potentially important implications for neuroscience and cognitive science."

- **Practical**: "guide model design, optimization, scaling, and deployment, replacing trial and error with more reliable principles." Already happening: "empirical scaling laws (Section 2.3), mathematical prescriptions for hyperparameter scaling (Section 2.4), and theoretically-motivated optimizers and methods for data attribution (Section 4)."

- **Safety-related**: ⚡ Lane E pull-quote ⚡
  > "Some form of regulation will likely be necessary, but it is difficult to regulate a technology that we cannot clearly describe. A theory that identifies the relevant variables, mechanisms, and organizing principles of large models could help provide the clarity needed for reliability, oversight, and control."

### §1.3 Plan for this paper (p4)

Audiences explicitly addressed:
- "veteran scientist of deep learning" — synthesis + galvanization
- "deep learning practitioner" — theory becoming practically useful
- "AI safety or mechanistic interpretability researcher" — symbiotic vision (§3)
- "young students and newcomers" — barrier-lowering

---

## §2 Evidence of an emerging mechanics of learning (p4-17)

**Opening**: "A great cause for optimism that a mechanics of learning is possible is the fact that the essential ingredients of deep learning are both explicit and measurable." (Components: Architecture, Data, Learning rule, ...)

### §2.1 Analytically solvable settings exist (p4-7, LR 308-446)
[v1-extracted; subsections: Linearization in the data; Linearization in the parameters; Beyond linearization. Citations: Saxe et al. 2014; Jacot et al. 2018; Lee et al. 2019; Arora et al. 2019c; Simon et al. 2023a. Lane B should re-verify.]

### §2.2 Insightful limits reveal fundamental behavior (p7-10, LR 447-631)
[v1-extracted; subsections: lazy/rich dichotomy; infinite depth + hyperparameter limits; joint scaling limits; **Discretization Hypothesis** named here. Citations: Neal 1996; Jacot 2018; Chizat et al. 2019; Yang and Hu 2021; Bordelon and Pehlevan 2022.]

### §2.3 Simple empirical laws capture meaningful macroscopic statistics (p10-12, LR 632-766)
[v1-extracted; **specific quantitative claim**: edge-of-stability sharpness near 2/η. Citations: Kaplan et al. 2020; Hestness et al. 2017; Cohen et al. 2021a; Papyan et al. 2020; Radhakrishnan et al. 2024.]

### §2.4 Hyperparameters can be disentangled and understood (p12-15, LR 767-921)
[v1-extracted; Citations: Goyal et al. 2017; Mandt et al. 2017; Jastrzebski et al. 2017; Yang and Hu 2021; Hoffmann et al. 2022.]

### §2.5 Universal phenomena appear across settings and tasks (p16-17, LR 922-1003) — VERIFIED v2

**Opening (verbatim)**: "Deep learning is not a single recipe followed exactly every time: different systems use very different architectures, datasets, training algorithms, and objectives, with ingredients combined in creative ways. ... Do these diverse settings share deep commonalities we might hope to capture scientifically?"

**Three viewpoints**:

1. **Universal inductive biases**: Convnets vs transformers reach similar performance with matched compute/data (Liu et al. 2022, Smith et al. 2023); diffusion: transformers and UNets generate near-identical images from the same noise (Zhang et al. 2024). Inductive biases toward locality and geometric adaptivity yield quantitative predictions about diffusion (Kadkhodaie et al. 2024, Kamb and Ganguli 2025, Niedoba et al. 2025).

2. **Universal structure in data**: Power-law spectra, sparsity, multiscale structure (Olshausen & Field 1996; Mallat 1999); Zipf's law in text (Li 2002, Piantadosi 2014); hierarchical/compositional structure (Cagnetta et al. 2024, 2025; Sclocchi et al. 2025).

3. **Universality in representations**: Similar reps across initializations, widths, architectures (Raghu et al. 2017, Kornblith et al. 2019, Bansal et al. 2021, Huh et al. 2024, Moschella et al. 2022). "Platonic representation" hypothesis (Bansal/Huh). Caveat: depends on similarity metric (Gröger et al. 2026) — see Open Direction 10.

**Footnote 8**: Universality has two analogies — the **renormalization group** in physics (zoom-out wash-out) and **convergent evolution** in biology (similar problems → similar solutions).

---

## §3 Relation to other perspectives (p17-18, LR 1004-1087) — VERIFIED v2

**Opening**: "There are several ongoing approaches to developing explanatory scientific theory of deep learning, each adopting a different perspective and using different sets of tools. We believe that these perspectives are essentially all complementary: all either directly seek a mechanics of learning or would symbiotically benefit from one."

| Perspective | Paper's positioning |
|---|---|
| **Statistical** (classical learning theory) | Bartlett et al. 2021 framing: expressivity / complexity control / efficiency. Modern view: implicit inductive bias toward simple functions (Wilson 2025), overparameterization makes optimization easy. Paper says answers are "basically correct" but need to be made precise via training-process study. |
| **Information-theoretic** | Shwartz-Ziv & Tishby 2017; Xu & Raginsky 2017. "Insightful," but needs to be made concrete via mechanics. |
| **Physics of deep learning** | Hopfield 1982; Amit/Gutfreund/Sompolinsky 1985; Gardner 1988; Zdeborová 2020; Bahri et al. 2020; Michaud 2024; Ringel et al. 2025. "**This approach is in line with (and has largely shaped) the perspective presented in this paper, and the project of this community is arguably the development of a mechanics of learning.**" 2024 Nobel Prize in Physics noted. |
| **Neuroscience** | Probabilistic-inference frame (Dayan 1995, Friston 2010); systems-neuro circuit analysis (Chung & Abbott 2021, Bernardi 2020, Kriegeskorte 2008). |
| **Developmental interpretability / SLT** | Watanabe 2009; Hoogland et al. 2023. "We see this community as seeking the same goal we suggest here." |
| **Science of deep learning** | Langley 1988; Gal 2015; Rahimi 2017; Baraniuk et al. 2020. "**Nonetheless, the training and application of large models remains more alchemy than science.**" |

### §3.1 Learning mechanics ⇄ mechanistic interpretability (p18-20, LR 1088-1179) — VERIFIED v2

**Mech interp's working assumptions** (per footnote 11): "(1) that neural networks encode the state of internal computational variables in their activations, often referred to as 'features'; (2) that successive layers transform and combine these features in structured 'circuits'; and (3) that, taken together, these circuits implement algorithms that admit some level of human-understandable description."

⚡ Lane C pull-quote ⚡ (footnote 12):
> "Mechanistic interpretability is deeply associated with Anthropic and the AI safety and Effective Altruism communities, though it is increasingly pursued in academic labs. We also note that mechanistic interpretability has recently split into an **ambitious camp** that hopes to develop full, explanatory scientific theory and a **pragmatic camp** which is mostly interested in targeted interventions for particular cases."

#### Learning mechanics → mech interp

Two avenues:

**1. Formalizing core assumptions**, with primary citations:
- *linear representability* — Mikolov et al. 2013; Park et al. 2023a; Nanda et al. 2023b; Marks & Tegmark 2023; Jiang et al. 2024; Csordás et al. 2024
- *locality* — Meng et al. 2022; Wang et al. 2022; Conmy et al. 2023; Arora et al. 2025
- *sparsity* — Cunningham et al. 2023; Bricken et al. 2023
- *compositionality* — Thorpe 1989; Smolensky 1990; Lepori et al. 2023; Schug et al. 2023; Ramesh et al. 2023

> "A mathematical theory of learning offers a way to clarify the regimes in which these assumptions hold, the conditions under which they fail, and the sense in which they can be derived from training dynamics and data statistics (see Open Direction 4)."

**2. Explaining how mechanisms develop through training**:
- Induction heads (Elhage et al. 2021; Olsson et al. 2022)
- Grokking and progress measures (Nanda et al. 2023a)
- Sudden phase transitions in circuit formation (Elhage et al. 2022; Chen et al. 2023; Gopalani et al. 2024; Park et al. 2024)
- Developmental interpretability program (Hoogland et al. 2023, 2025)

> "Echoing Saphra [2022], we hope that learning mechanics can play a role analogous to evolution in biology: just as 'nothing in biology makes sense except in the light of evolution,' the internal mechanisms of trained networks may be most naturally understood in the light of the processes that give rise to them."

#### Learning mechanics ← mech interp

> "Learning mechanics has been deeply influenced by the empirical discoveries of mechanistic interpretability, which often identify concrete phenomena that invite first-principles explanation."

Specific influences:
- Induction heads for in-context learning (Bietti et al. 2023; Reddy 2023; Nichani et al. 2024)
- Fourier features in algebraic tasks (Morwani et al. 2023; Kunin et al. 2025; Marchetti et al. 2026)
- Geometry of features from data correlations (Engels et al. 2024; Prieto et al. 2025; Karkada et al. 2026)

---

## §4 Reasons for skepticism and responses (p20-21, LR 1181-1247) — VERIFIED v2

The **5 numbered objections** (verbatim headings, abridged responses):

### O1. "Competent researchers have been trying to develop a theory of deep learning for decades, and we don't have one. Surely if there was a theory, we would have already found it."

**Response**: Three reasons for optimism:
1. Practical success of deep learning is recent — wealth of new empirical phenomena to mine; "These developments have turned the search for a theory of deep learning from a mathematics into an empirical science"
2. Field is bigger — physics, mathematics, neuroscience, more diverse minds
3. Major sciences usually take decades

### O2. "The objects currently understood from theory are very primitive compared to e.g. LLMs. Surely first-principles understanding of large models is too heavy a lift."

**Response**: "Local theories" of small pieces are already useful (scaling laws, hyperparameter scaling, NTK-based data attribution per Park 2023b, theoretically motivated optimizers per Gupta 2018, Jordan et al. 2024). Identifying the right basic objects often makes applied questions tractable — atoms underlying chemistry, EM enabling optics.

### O3. "What matters is a model's high-level behavior. Microscopic theories are too zoomed in to see this."

**Response**: ⚡ Notable framing ⚡
> "We argue that deep learning may be studied at the level of physics, biology, or psychology, with this last including the study of the model's capabilities, personality [Betley et al., 2026], and goals. ... Learning mechanics (the physics of deep learning) is the farthest from model psychology, with mechanistic interpretability (the biology) lying in the middle and connecting the two."

Footnote 14: roughly maps to **Marr's levels of analysis** (physical implementation / algorithmic / what is being computed).

### O4. "We don't need a theory of deep learning, we need a theory of data."

**Response (verbatim, brief)**: "We think we need both: we need a theory of the structure in data and a theory of how a parameterized model learns it. ... These are both part of the project of developing a mechanics of learning." (Open Direction 2 picks this up.)

### O5. "AI will understand itself before we do. Why try to build theory?"

**Response**: Three parts —
1. Theory is already useful and growing in impact in the near term
2. Unlikely AI in isolation "solves deep learning theory" — breakthroughs likely from human scientists working with AI
3. AI safety requires human oversight; human-parseable theory provides "a foot in the door"

---

## §5 Open directions (p21-23, LR 1248-1352) — VERIFIED v2 — ALL 10 EXTRACTED

See `open-questions-from-paper.md` for the full verbatim text of each. Headlines:

1. What are simple, solvable models of genuinely deep, nonlinear learning?
2. What would a theory capable of capturing natural data look like?
3. Does deep learning implicitly minimize some notion of functional complexity?
4. How do we formally define the features learned by neural networks?
5. Are finite neural networks properly understood as approximations to infinite limits? (Discretization Hypothesis)
6. Can we understand and eliminate all hyperparameters?
7. Can we predict scaling law exponents a priori?
8. How does loss curvature interplay with architecture, features, and generalization?
9. What makes for a good optimizer in deep learning?
10. In what sense do large models trained differently learn similar representations?

---

## §6 How to get involved (p23-24, LR 1354-1364) — VERIFIED v2

> "There is no specific academic background required to do useful work in this field. Well-regarded researchers in deep learning theory come from backgrounds in physics, mathematics, computer science, neuroscience, statistics, and more. ... A firm grasp of undergraduate mathematics, a familiarity with deep learning, and a desire to learn are the only definite prerequisites."

### §6.1 Tenets for getting started (p24-25, LR 1366-1428) — VERIFIED v2 — ALL 6 EXTRACTED

The paper offers **6 tenets** (verbatim headings):

1. **Do experiments frequently.** Deep learning has low-cost, fast-turnaround experiments. "Use that to your advantage! ... Try to include experiments in every paper, and make them as simple and revealing as possible."

2. **Simplicity and insight matter more than technical complexity.** "If you want to do work that is useful for others, they need to understand it, not merely be impressed by it. ... Your conference reviewers may disagree with this philosophy — the conference system tends to reward technical complexity and undervalue simplicity — but it will make your work more impactful in the long run."

3. **Value scientific understanding over state-of-the-art performance.** "For scientists of deep learning, the game is different: your contribution is gauged by your contribution to collective understanding. It is easy to feel pressure to tack on some engineering benefit ... but doing so usually dilutes the paper's scientific contribution without really affecting practice."

4. **Don't try to do it alone.** "Deep learning is a field with a lot of history and many known results, and guidance from a live human will help you. You can get pretty far from reading material online and talking to AI, but it doesn't replace human collaboration and mentorship." (Recommends: watch talk versions, e.g. Physics Meets ML, Physics of Learning.)

5. **Try a few different problems before going deep into one.** "Knowing multiple areas is essential to having high-level ideas anyways, and working in an area is the best way to learn it." (Footnote 16: "Most authors of this paper did this.")

6. **Invest in fundamental tools and techniques.** Statistical physics + random matrix theory (for high-dimensional interacting systems / infinite limits); classical optimization theory; statistical signal processing (wavelets, graphical models, info theory) "have been comparatively less leveraged so far, but may prove to be useful and complementary tools."

Closes: "Work hard, have fun, and best of luck — we hope to see a great deal more fundamental science of deep learning in the next few years!"

---

## Acknowledgements (p25, LR 1430-1439)

Names listed in the paper (relevant for Lane C adjacency tracking — these are the people who saw the draft and gave feedback, indicating who in the field is "in the tent"):

> Alberto Bietti, Alex Infanger, Alex Williams, Amil Dravid, Anthony Thomas, Avrajit Ghosh, Bin Yu, Bruno Loureiro, Chandan Singh, Clémentine Doménē, David Berman, David Klindt, Denny Wu, Ev Gunter, Honam Wong, Itay Lavie, Jacob Yates, Jacob Zavatone-Veth, Jeff Gore, Jesse Hoogland, Jiechao Feng, Jingfeng Wu, Kaden Tro, Lauren Greenspan, Lenka Zdeborová, Lily Stelling, Lukas Bongartz, Nina Miolane, Noa Rubin, Peter Bartlett, Raymond Fan, Samyak Jain, Soufiane Hayou, Sultan Daniels, Wanyu Lei, Yasaman Bahri, Zohar Ringel

Notable presences: **Yasaman Bahri** (physics-of-DL canon), **Lenka Zdeborová** (statistical physics of ML), **Peter Bartlett** (statistical learning theory), **Jesse Hoogland** (developmental interp / SLT), **Nina Miolane** (alternating gradient flows co-author).

---

## References (p25+, LR 1444+)

The bibliography is extensive (the PDF is 41 pages total, references occupy
roughly p25-end). Lane B/C should grep `paper/2604.21691v1.txt` for specific
citations rather than re-extract here.

---

## v2 changes from v1

- All quoted text now cites a PDF page (±1) AND a line range in the extracted text file
- §1.1 seven desiderata expanded with full descriptions (paragraph form, verbatim)
- §1.2 reasons-to-care expanded with the regulation/safety pull-quote (Lane E)
- §1.3 audience targeting added
- §2.5 universal phenomena fully extracted with citations
- §3 perspectives-table built with primary citations per perspective
- §3.1 mech interp section fully extracted including the **ambitious vs pragmatic camp split** (Lane C critical)
- §4 5 objections fully extracted with verbatim headings + reduced responses
- §5 ALL 10 open directions captured (was: 5 of 10 in v1)
- §6.1 ALL 6 tenets captured (was: not extracted in v1)
- Acknowledgements list added (Lane C: who's in the tent)
- All `[UNVERIFIED via WebFetch summarizer]` tags from v1 are gone for the verified sections; remain on §2.1-§2.4 pending Lane B re-verification

## Remaining v3 work (low priority)

- §2.1-§2.4 detail re-verification from PDF (Lane B will likely cover this naturally)
- Page-anchor refinement (currently ±1)
