# Adjacency Map — Learning Mechanics vs Adjacent Fields

**Owner**: claude-code (Lane C)
**Status**: in_progress
**Started**: 2026-04-25
**Source paper**: arXiv 2604.21691 v1 (Simon, Kunin et al. 2026); see `paper/2604.21691v1.txt`
**Upstream**: `swarm/lane-A-deep-read/output/canonical-summary.md` v2 (esp. §3, §3.1)
**Frozen authors**: `bibliography/AUTHORS_CANONICAL.md`

For each adjacency below: (a) the paper's positioning, (b) ≥2 named representative
voices currently active in the field, (c) the most likely camp reaction. Every
researcher position cites a primary URL — see `evidence-log.md` for fetch
timestamps and exact URLs.

---

## 1. Mechanistic interpretability

**Paper's positioning** (canonical-summary §3.1, paper LR 1088-1179): symbiotic.
"Mechanistic interpretability is the biology of deep learning, learning mechanics
should aspire to be its physics" (abstract). Two avenues claimed: formalizing
core assumptions (linear representability, locality, sparsity, compositionality)
and explaining mechanism formation through training. Footnote 12 (paper LR ~1109,
NOT footnote 13 as the brief stated — verified in paper text):
> "mechanistic interpretability has recently split into an **ambitious camp**
> that hopes to develop full, explanatory scientific theory and a **pragmatic
> camp** which is mostly interested in targeted interventions for particular
> cases."

**Representative voices**

| Name | Affiliation | Primary citation supporting position |
|---|---|---|
| Chris Olah | Anthropic | Coined the term; founded the ambitious-camp programme. Wikipedia entry on mechanistic interpretability (en.wikipedia.org/wiki/Mechanistic_interpretability) and Anthropic's Transformer Circuits Thread (transformer-circuits.pub) frame the goal as "completely specify a neural network's computation, potentially in a format as explicit as pseudocode." |
| Lee Sharkey | Apollo Research | Lead author of "Open Problems in Mechanistic Interpretability" (arXiv 2501.16496, Jan 2025), 30 authors / 18 orgs. Catalogues sparse-autoencoder limitations (feature splitting, absorption, compositional artifacts). The synthesis paper cites Sharkey et al. 2025 explicitly (paper LR ~1115) as a "call for rigorous foundations." |
| Naomi Saphra | Kempner Institute @ Harvard | "Mechanistic?" with Sarah Wiegreffe (arXiv 2410.09087, BlackboxNLP 2024) — explicitly argues "the polysemy of 'mechanistic' is the product of a critical divide within the interpretability community." Cited in paper footnote 12. |

**Likely reaction**: The **ambitious camp** (Olah, Sharkey, the
Anthropic/Apollo lineage that has called for rigorous foundations) is the
natural home for the symbiosis claim — the paper's two avenues directly
address Sharkey 2025's open-problems framing. The **pragmatic camp** (those
focused on targeted interventions on specific safety-relevant behaviours)
will be more lukewarm: the paper itself concedes "mechanistic interpretability
remains largely a qualitative science, more reliant on human-judged empirics
than on compact mathematical principles" (paper LR ~1101). Saphra & Wiegreffe
2024 documents this divide independently and predates the paper, so the split
is real, not a paper artefact. See `symbiosis-claims.md` for the detailed
acceptance question.

---

## 2. Singular Learning Theory (SLT) / developmental interpretability

**Paper's positioning** (canonical-summary §3 perspectives table): "We see this
community as seeking the same goal we suggest here." Cites Watanabe 2009;
Hoogland et al. 2023.

**Representative voices**

| Name | Affiliation | Primary citation |
|---|---|---|
| Daniel Murfet | University of Melbourne / Timaeus | "Deep Learning is Singular, and That's Good" (arXiv 2010.11560, 2020/2022); Simons Institute talk "Theoretical and Empirical Aspects of Singular Learning Theory for AI Alignment" (2025-04-18, simons.berkeley.edu/talks/daniel-murfet-timaeus-2025-04-18). Argues SLT is "a mathematical theory of Bayesian statistics that is sufficiently general...to say non-trivial things about neural networks." |
| Jesse Hoogland | Timaeus (co-founder, executive director) | jessehoogland.com and the Timaeus blog frame developmental interpretability as "studying how structure forms over the course of training." Cited in paper §3.1 (Hoogland et al. 2023, 2025). Also listed in the synthesis paper acknowledgements (LR 1430-1439) — i.e., he was shown the draft. |
| Susan Wei | (formerly Melbourne, now Monash) | Co-author with Murfet on SLT-for-deep-learning work; collaborator on the local-learning-coefficient (LLC) programme. |

**Likely reaction**: Broadly receptive. The SLT camp has explicitly framed
itself as a *mathematical* theory of singular models (which neural networks
are), with strong claims to first-principles status — it shares the synthesis
paper's "Mathematical, Predictive, Fundamental" desiderata. Hoogland's
presence in the acknowledgements is a strong "in the tent" signal. Possible
friction: the paper's choice to call its programme "learning mechanics" rather
than acknowledge SLT as an existing answer to the same call could be read as
turf-marking. Steel-manned, though, the paper *does* explicitly say SLT is
"seeking the same goal."

---

## 3. Neural scaling laws

**Paper's positioning**: scaling laws are one of five evidence pillars
(canonical-summary §2.3, paper LR 632-766). Cites Kaplan 2020, Hestness 2017,
and uses Bordelon-Pehlevan 2024 implicitly via Open Direction 7 ("Can we
predict scaling law exponents a priori?").

**Representative voices**

| Name | Affiliation | Primary citation |
|---|---|---|
| Yasaman Bahri | Google DeepMind | "Explaining Neural Scaling Laws" (Bahri, Dyer, Kaplan, Lee, Sharma — PNAS 2024, doi 10.1073/pnas.2311878121, arXiv 2102.06701). Identifies four scaling regimes (variance-limited and resolution-limited × dataset/model). Bahri is in the synthesis paper acknowledgements (LR 1438) — strong "in the tent" signal. |
| Blake Bordelon | Harvard (Pehlevan group) | "A Dynamical Model of Neural Scaling Laws" (Bordelon, Atanasov, Pehlevan — ICML 2024); "How Feature Learning Can Improve Neural Scaling Laws" (arXiv 2409.17858, ICLR 2025). Bordelon and Atanasov are CO-AUTHORS on the synthesis paper — i.e., this camp is partially internal, not adjacent. |
| Cengiz Pehlevan | Harvard | Senior author on Bordelon scaling-law programme. Not a co-author of the synthesis paper but heavily cited. |

**Likely reaction**: Endorsing-by-overlap. The Harvard-Pehlevan-Bordelon
trajectory is essentially the methodological core of the "tractable limits +
mathematical laws" pillars (canonical §2.2-§2.3). With two Harvard co-authors
(Atanasov, Bordelon) the synthesis paper has the scaling-laws-as-physics camp
inside the tent already. Practitioners (Hoffmann/Chinchilla 2022 lineage,
DeepMind compute-optimal work) are differently oriented — they want
prescriptions, not theorems.

---

## 4. Physics of deep learning (statistical mechanics / dynamical systems)

**Paper's positioning** (canonical-summary §3 table, paper §3): "**This
approach is in line with (and has largely shaped) the perspective presented
in this paper, and the project of this community is arguably the development
of a mechanics of learning.**" Cites Hopfield 1982, Amit/Gutfreund/Sompolinsky
1985, Gardner 1988, Zdeborová 2020, Bahri et al. 2020, Michaud 2024, Ringel et
al. 2025. Notes the 2024 Nobel Prize in Physics.

**Representative voices**

| Name | Affiliation | Primary citation |
|---|---|---|
| Lenka Zdeborová | EPFL | Statistical Physics of Computation Lab. "Understanding deep learning is also a job for physicists" (Nature Physics, 2020, doi 10.1038/s41567-020-0929-2). In synthesis paper acknowledgements (LR 1438). |
| Yasaman Bahri | Google DeepMind | "Statistical Mechanics of Deep Learning" (Bahri, Kadmon, Pennington, Schoenholz, Sohl-Dickstein, Ganguli — Annual Review of Condensed Matter Physics, 2020). Also acknowledged. |
| Daniel Roberts & Sho Yaida | (Roberts: ex-Sequoia/MIT; Yaida: Meta) | "The Principles of Deep Learning Theory" (Cambridge, 2022) — explicit physics-of-DL textbook. |
| Zohar Ringel | Hebrew University | Statistical-physics-style treatment of NN training (e.g., Ringel et al. 2025 cited by the paper). In synthesis paper acknowledgements (LR 1438). |

**Likely reaction**: Strongly aligned, almost overlapping. The physics-of-DL
community is the synthesis paper's *parent culture* — multiple
physics-trained authors (Simon: Berkeley physics PhD; Atanasov, Bordelon: same
methodological lineage). Zdeborová, Bahri, Ringel acknowledged. The risk is
nomenclature: "physics of deep learning" already means three different things
(Bahri-style review, Roberts-Yaida book, this paper's mechanics). Lane C
brief flagged this as a trap.

---

## 5. Statistical learning theory

**Paper's positioning** (canonical-summary §3 table): the classical
statistical perspective is "basically correct" but needs to be made precise
via training-process study. References Bartlett-Montanari-Rakhlin 2021;
Wilson 2025 (implicit-bias view).

**Representative voices**

| Name | Affiliation | Primary citation |
|---|---|---|
| Peter L. Bartlett | UC Berkeley / Google | "Deep learning: a statistical viewpoint" (Bartlett, Montanari, Rakhlin — Acta Numerica 30, 2021, pp. 87-201, doi 10.1017/S0962492921000027; arXiv 2103.09177). Acknowledged in synthesis paper (LR 1438). |
| Andrea Montanari | Stanford | Co-author of Bartlett 2021. Not in synthesis-paper acknowledgements list. |
| Alexander Rakhlin | MIT IDSS | Co-author of Bartlett 2021. Not in synthesis-paper acknowledgements list. |
| Andrew Gordon Wilson | NYU | Cited as "Wilson 2025" in canonical-summary §3 — implicit-bias / overparameterization framing. |

**Likely reaction**: Wary cooperation. The Bartlett-Montanari-Rakhlin programme
already provides a unifying statistical lens (overparameterization +
implicit regularization + benign overfitting); they could reasonably ask
*what new content* "learning mechanics" adds beyond a renaming. Bartlett's
acknowledgement suggests private buy-in to the synthesis. Watch for
OpenReview-style critique on whether mechanics adds rigour or rebrands.

---

## 6. Information bottleneck

**Paper's positioning** (canonical-summary §3 table): "Insightful, but needs
to be made concrete via mechanics." Cites Shwartz-Ziv & Tishby 2017;
Xu & Raginsky 2017. The brief explicitly demarcates the paper from
information theory.

**Representative voices**

| Name | Affiliation | Primary citation |
|---|---|---|
| Naftali Tishby (deceased 2021) | Hebrew University | "Deep Learning and the Information Bottleneck Principle" (Tishby & Zaslavsky, 2015; arXiv 1503.02406). Foundational. The Awesome-Information-Bottleneck repo (github.com/ZIYU-DEEP/Awesome-Information-Bottleneck) explicitly memorialises him. |
| Ravid Shwartz-Ziv | NYU | "Opening the Black Box of Deep Neural Networks via Information" (with Tishby, 2017). Continues programme. |
| Andrew Saxe | UCL Gatsby | "On the Information Bottleneck Theory of Deep Learning" (ICLR 2018, openreview.net/forum?id=ry_WPG-A-) — showed that the IB compression phase is an artefact of double-saturating tanh activations, not a general property of deep nets. |

**Likely reaction**: Demarcation broadly accepted. Saxe 2018 already
weakened the IB story among practitioners; Tishby's death in 2021 and Shwartz-
Ziv's move to other topics has reduced the camp's organisational presence.
The synthesis paper's "needs to be made concrete via mechanics" is a polite
demotion the IB community is unlikely to dispute publicly.

---

## 7. Mean-field theory of neural networks

**Paper's positioning** (canonical-summary §2.2): mean-field is one of the
"insightful limits" pillars. Cites Chizat et al. 2019; Bordelon and Pehlevan
2022 (joint scaling limits).

**Representative voices**

| Name | Affiliation | Primary citation |
|---|---|---|
| Lénaïc Chizat | EPFL | "On Lazy Training in Differentiable Programming" (Chizat, Oyallon, Bach — NeurIPS 2019, arXiv 1812.07956). Established lazy-vs-feature-learning distinction the paper uses heavily (canonical §2.2). |
| Francis Bach | INRIA / ENS | Co-author with Chizat. Mean-field analysis of two-layer NNs. |
| Andrea Montanari | Stanford | Mei-Montanari-Nguyen 2018 mean-field 2-layer NN PDE analysis. |

**Likely reaction**: Methodological inheritance, not contention. Mean-field
limits are part of the synthesis paper's toolkit. No public objection
expected.

---

## 8. Neuroscience

**Paper's positioning** (canonical-summary §3 table): probabilistic-inference
frame and systems-neuro circuit analysis cited. Friston 2010 cited.

**Representative voices**

| Name | Affiliation | Primary citation |
|---|---|---|
| Karl Friston | UCL / VERSES AI | Free-energy principle — "The free-energy principle: a unified brain theory?" (Nature Reviews Neuroscience, 2010, doi 10.1038/nrn2787). |
| Surya Ganguli | Stanford | "Statistical Mechanics of Deep Learning" co-author (Bahri et al. 2020). Bridges neuroscience and DL theory. (Daniel Kunin's 2020 "Neural Mechanics" paper had Ganguli as co-author.) |
| Nikolaus Kriegeskorte | Columbia | Representational similarity analysis — cited in synthesis (canonical §2.5). |

**Likely reaction**: Mostly neutral. Friston's free-energy lineage operates
on a different abstraction (active inference) and has already engaged with
deep-learning bridges (e.g., the active-inference vs DL alternative
literature). Systems-neuro researchers (Kriegeskorte, Chung-Abbott) are
methodological consumers of DL theory more than positional rivals.

---

## Cross-adjacency: who was "in the tent" (paper acknowledgements LR 1430-1439)

The acknowledgements list is the strongest immediate signal of which adjacent
camps had advance access to the draft. Filtered to the names mapped to
adjacencies above:

- **Mech interp / safety**: Jesse Hoogland (also SLT)
- **Statistical learning theory**: Peter Bartlett
- **Physics of DL / statistical mechanics**: Yasaman Bahri, Lenka Zdeborová,
  Zohar Ringel, Jacob Zavatone-Veth, Bruno Loureiro
- **Neuroscience**: Nina Miolane (alternating gradient flows; bridges to
  geometric/neuro), Jacob Yates
- **Other**: Alberto Bietti (in-context learning theory), Denny Wu, Soufiane
  Hayou (NN dynamics), Noa Rubin

Notable adjacent-camp leaders **not** in the acknowledgements: Chris Olah,
Lee Sharkey, Daniel Murfet, Naftali Tishby (deceased), Ravid Shwartz-Ziv,
Andrew Saxe, Karl Friston, Andrea Montanari, Alexander Rakhlin, Lénaïc
Chizat, Francis Bach, Andrew Gordon Wilson. These absences are not damning —
acknowledgements are not coverage requirements — but indicate the symbiosis
claim is being made *to* mech interp and statistical learning theory rather
than *with* them.
