# Strongest Objections — Steel-manned

**Lane D output 1/4** — for arXiv 2604.21691v1 (Simon, Kunin et al. 2026, "There
Will Be a Scientific Theory of Deep Learning"). Steel-manned versions of every
skeptic frame, both those the paper engages (§4 O1-O5) and those it does not.

Steel-man rule: each objection is the strongest version a thoughtful proponent
would actually make. Where a position is attributed to a named researcher, only
public statements are cited. No quote is invented. See `evidence-log.md` for
sources.

---

## Part 1 — Objections the paper engages (§4)

### O1-Steel. The history-of-failed-attempts objection

**Paper's framing**: "Competent researchers have been trying to develop a
theory of deep learning for decades, and we don't have one. Surely if there was
a theory, we would have already found it." (§4, p20, LR 1187-1190)

**Steel-manned version**: This is not just an inductive argument from past
failure. The strongest form is a *capacity* argument — the field has had
multiple decades, exceptional talent (Vapnik, Bartlett, LeCun, Hinton, Bengio,
Watanabe, Sompolinsky, etc.), enormous compute resources, and several
foundational frameworks (VC theory, PAC-Bayes, NTK, mean-field, SLT, IB) that
each *partially* deliver and then stall before reaching frontier-relevant
predictions. The pattern is not "we haven't tried" — it is "every promising
program degrades when scaled to the regime that matters." A skeptic in this
camp would point out that empirical success has *outpaced* theory by a widening
margin in the very period (2017-2026) the paper claims represents new
optimism. Representative voice: Ali Rahimi's NeurIPS 2017 Test-of-Time talk
("machine learning has become alchemy") — Rahimi argued not that theory is
impossible but that the *gap is growing*, not closing (Rahimi 2017).

### O2-Steel. The complexity-mismatch objection

**Paper's framing**: "The objects currently understood from theory are very
primitive compared to e.g. LLMs. Surely first-principles understanding of large
models is too heavy a lift." (§4, p20, LR 1204-1206)

**Steel-manned version**: This is not "small toys can never grow up." The
strongest version is that the *kinds* of objects amenable to first-principles
analysis (deep linear nets, NTK, mean-field, two-layer ReLU) admit
*qualitatively* different behavior than frontier transformers — most
prominently, they do not feature-learn in the regime the theory characterizes
(Yang & Hu 2021, "Feature Learning in Infinite-Width Neural Networks"; the
Dynamical Dichotomy result). The paper itself flags this in §2.2 as the
lazy/rich dichotomy. The skeptic argument is structural: any analytically
tractable limit either kills the very phenomenon (feature learning, in-context
learning, instruction following) you wanted to explain, or requires
non-rigorous infinite/joint limits whose finite-network corrections dominate
real behavior. Representative work: Yang & Hu 2021 (NTK ≠ feature learning);
Petersen et al.; the broader "infinite-width is descriptively wrong at
practical scale" line.

### O3-Steel. The wrong-level-of-analysis objection

**Paper's framing**: "What matters is a model's high-level behavior.
Microscopic theories are too zoomed in to see this." (§4, p20, LR 1223-1224)

**Steel-manned version**: The strongest version is not anti-reductionism in
general — it is that learning mechanics *as defined* (training-process
dynamics, coarse aggregate statistics, gradient flows in parameter space)
operates at a level systematically distant from what we *care* about for
safety, capability evaluation, governance, and deployment decisions. A theory
that predicts loss-curve exponents, edge-of-stability sharpness, and
representation similarity does not predict whether the model will refuse a
jailbreak, hallucinate a citation, exhibit deceptive alignment, or pass a
specific benchmark. The Marr-levels rebuttal in the paper concedes the point —
it admits learning mechanics is "the farthest from model psychology." A
thoughtful skeptic asks: if the levels are genuinely independent, why prioritize
the level *most* removed from the decision-relevant phenomena? Representative
position: parts of the AI safety community focused on capabilities evaluation
and behavioral red-teaming (Anthropic's responsible-scaling-policies framing,
Apollo Research's evaluations work) implicitly bet that progress at the
psychology level is more tractable than at the physics level.

### O4-Steel. The data-theory primacy objection

**Paper's framing**: "We don't need a theory of deep learning, we need a
theory of data." (§4, p20, LR 1230)

**Steel-manned version**: The paper's response ("we need both") is
non-engaging. The actual claim is stronger: the residual variance in model
behavior, after fixing data and compute, is small. Convnets and transformers
reach matched performance with matched compute and data (the paper itself
cites Liu et al. 2022, Smith et al. 2023 in §2.5). UNets and DiTs generate
near-identical images from the same noise (Zhang et al. 2024, also in §2.5).
The Platonic representation hypothesis says representations converge across
architectures (Huh et al. 2024). If those claims hold, the *interesting*
explanatory variable is data structure — not training dynamics, not
architecture, not optimizer. A theory of how a fixed family of high-capacity
function approximators absorbs structure in its training distribution is
mostly a theory of the training distribution. Representative voice: Naomi
Saphra's positions on data-centric work; the broader "data is the hyperparameter"
line. The skeptic argues the paper's own §2.5 evidence is *for* this objection,
not against it.

### O5-Steel. The AI-solves-itself objection

**Paper's framing**: "AI will understand itself before we do. Why try to
build theory?" (§4, p21, LR 1239)

**Steel-manned version**: This is the strongest version: at current
trajectories, automated ML research (AlphaProof-style theorem proving, Sakana's
AI Scientist, Anthropic's interpretability agents, AlphaEvolve) will close
specific learning-mechanics open questions before human researchers do. The
paper's three-part response (theory useful now; AI-only unlikely; safety needs
human-parseable theory) does not address the timing argument: even granting
all three, the *marginal* return on a human-led learning-mechanics program
falls if AI systems make most of the progress within a 5-10 year window. The
skeptic asks: should the field invest in graduate students, PhD pipelines, and
a new sub-discipline if compute-scaled automated discovery will dominate the
production function? Representative voice: parts of the OpenAI/Anthropic
research-agenda discourse on automated alignment research; Leopold
Aschenbrenner's "automated AI researcher" framing.

---

## Part 2 — Frames the paper does not engage

### B1-Steel. The Bitter Lesson (Sutton 2019)

Richard Sutton's 2019 essay "The Bitter Lesson" is the canonical statement.
Verbatim from Sutton (via web-cite): "they are not what should be built in,
as their complexity is endless; instead we should build in only the
meta-methods that can find and capture this arbitrary complexity." (See
evidence-log.) The Wikipedia summary: "general approaches that scale with
available computational power tend to outperform ones based on domain-specific
understanding."

**Steel-manned application to learning mechanics**: A theory of deep learning
is a form of human-imposed structure on an inherently scale-driven phenomenon.
Sutton's argument predicts: any theory that purchases prediction by encoding
human intuitions about training (linearization, lazy/rich dichotomy, NTK,
mean-field) will be outperformed at the frontier by methods that simply scale
search and learning over flexible families. The 70-year history Sutton cites
(chess, Go, speech, vision) shows this pattern repeatedly. Learning mechanics
self-describes as "first-principles" (Desideratum 1) — exactly the kind of
human-knowledge-engineering Sutton predicts will be sidelined.

The paper does not cite Sutton or address the Bitter Lesson by name.

### B2-Steel. Replication / measurement skepticism

Steel-manned: scaling-law claims have non-trivial uncertainty. The Besiroglu
et al. 2024 replication of Hoffmann/Chinchilla found α ≈ 0.348 ± 0.039 and
β ≈ 0.366 ± 0.039 — bootstrap standard errors near 0.04, with point-estimate
shifts of ~0.05-0.09 between Hoffmann's original and the replication
(Besiroglu et al. 2024). When the paper itself admits "no framework can
robustly do so across realistic settings" for predicting scaling-law exponents
(Open Direction 7, p23, LR 1320), the universality claim is weaker than the
abstract suggests. Add seed variance, dataset-mix sensitivity, and
optimizer-dependent shifts (Adam vs SGD vs Muon — paper's own Open Direction 9
admits this is unsolved), and "universal behaviors" looks more like
"behaviors with stable two-significant-figure averages and noisy
exponents."

Representative voice: Besiroglu, Erdil, Barnett, You ("Chinchilla Scaling: A
Replication Attempt", arXiv 2404.10102). Not cited in the paper.

### B3-Steel. Domain skepticism — RL, diffusion, multi-modal

Steel-manned: the paper's five pillars are derived from supervised learning
on vision and language, with diffusion appearing only via passing references
in §2.5 (Zhang et al. 2024; Kadkhodaie 2024; Kamb & Ganguli 2025; Niedoba
2025). RL appears mostly as Open Direction 1's wishlist item. Multi-modal
training, RLHF, mixture-of-experts, agentic systems, and tool-use training
loops are not engaged. A skeptic notes that the "training dynamics" frame
fundamentally requires a stationary loss surface and identifiable gradient
flow — which RL with non-stationary policies, RLHF with reward models that
co-train, and multi-step agentic systems with bootstrapped trajectories all
violate. The mechanics framework as stated may not generalize.

The paper does not have a section addressing RL or RLHF directly. Open
Direction 1 lists RL and diffusion as items the framework *hopes* to extend
to.

### B4-Steel. SLT camp — already-formalized objection

Steel-manned: Sumio Watanabe's Singular Learning Theory (Watanabe 2009 book
*Algebraic Geometry and Statistical Learning Theory*) provides a rigorous
algebraic-geometry-based foundation for learning in singular models — exactly
the regime deep neural networks occupy. Watanabe's RLCT (real log canonical
threshold) and singular fluctuation are well-defined birational invariants
that play the role of effective parameter counts in deep networks
(see Watanabe's website; nLab; the Hoogland et al. devinterp program). The
skeptic argues: the paper's "learning mechanics" repackages, with a physics
vocabulary, what SLT already provides with mathematical rigor. The paper
itself acknowledges SLT and devinterp in §3 ("We see this community as seeking
the same goal we suggest here" — table row in §3) but does not engage why a
new name and program is warranted given SLT's existing mathematical
infrastructure.

Representative voices: Sumio Watanabe (SLT founder, Tokyo Tech); Jesse
Hoogland and the developmental-interp / SLT community (Hoogland et al. 2023,
2025 — also in the paper's acknowledgements list).

### B5-Steel. Empiricist-reductionist — emergent capabilities

Steel-manned: the paper insists learning mechanics studies "coarse aggregate
statistics" (abstract; §1.1). Reuben's safety/governance frame requires
predicting capability cliffs (when a model gains a discrete capability),
training instabilities (when loss diverges or grokking-like sudden phase
transitions occur), and emergent behaviors (when scaling crosses a threshold).
These are the phenomena that matter for AI safety regulation — exactly the
"clarity needed for reliability, oversight, and control" the paper itself
invokes in §1.2 (LR 207-217).

A coarse-aggregate-statistics theory by construction averages over the
fine-grained, non-monotone, threshold phenomena. The Schaeffer et al. 2023
"mirage" paper cuts both ways: it argues some emergence is metric artifact —
which the paper could use as a rebuttal — but does not eliminate genuine
phase transitions, grokking, or the suddenness of in-context learning's
appearance in induction-head circuits. Wei et al.'s emergent-abilities work
and Anthropic's interp-driven phase-transition work (Olsson et al. 2022; the
"superposition" line) describe phenomena that *are* discrete and that coarse
statistics cannot resolve.

Representative voices: Jason Wei et al. (emergent abilities); Anthropic interp
team; Apollo Research; the broader safety-evaluations community.

### B6-Steel. Practitioner skepticism — toy models don't transfer

Steel-manned: this is the engineering counterpart to B1. Predictions from
deep linear networks, two-layer mean-field nets, NTK regression, and
infinite-width limits have a track record of *qualitatively* failing to
predict frontier behavior. The most-cited example: NTK does not feature-learn
(Yang & Hu 2021), so any NTK-derived prediction about transfer learning,
fine-tuning, or pretraining-induced representations is at best a
zeroth-order baseline. A frontier engineer at OpenAI/Anthropic/DeepMind sees
the behaviors that matter (instruction following, in-context learning, tool
use, jailbreak susceptibility) emerge from interactions the toy models cannot
reach. The paper's bet is that "local theories" of small pieces compose to
useful applied tools — a skeptic argues this composition has not yet
demonstrated frontier impact at the level the paper's optimism implies, and
the most-celebrated success (μP / Maximal Update Parameterization, Yang & Hu)
relies on a parameterization choice that was not the practitioner default
until the theory was developed and adopted.

Representative voices: Yann LeCun's 2018 response to Rahimi (LeCun 2018,
Facebook post — argued "engineering is fine"); the broader scaling-pragmatist
view at frontier labs; the criticism summarized in Hron et al. and others
that NTK predictions about realistic networks have known failure modes.
