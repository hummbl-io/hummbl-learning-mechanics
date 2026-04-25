# Unaddressed Objections

**Lane D output 3/4** — six skeptic frames the paper does not explicitly
engage. For each, this document records: the steel-manned objection (cross-
referenced to `strongest-objections.md`), why it is unaddressed, and what the
paper would need to say to address it.

---

## U1. The Bitter Lesson (Sutton 2019)

**Steel-manned form**: See `strongest-objections.md` §B1. Sutton's claim
(verbatim, via web cite): "they are not what should be built in, as their
complexity is endless; instead we should build in only the meta-methods that
can find and capture this arbitrary complexity." Predicts that
human-engineered theory loses to compute-scaled general methods over time.

**Why unaddressed**: Sutton 2019 is not cited in the paper's bibliography
(searched against `paper/2604.21691v1.txt`). The paper's §3 perspectives table
covers statistical learning, information-theoretic, physics, neuroscience,
SLT, and "science of deep learning" frames — but does not include the
scaling-pragmatist / bitter-lesson position even though it is the dominant
skeptical view at frontier industrial labs. The closest engagement is the §3
mention that "the training and application of large models remains more
alchemy than science" (LR ~1058) — but this acknowledges Rahimi's framing as
a problem to solve, not as a competing methodological commitment.

**What the paper would need to say**:

1. Cite Sutton 2019 directly and articulate why mechanics is not the kind
   of "human knowledge engineered into the model" Sutton warns against.
   (Plausibly: mechanics is *meta-theory* of the learner, not built-in
   priors — a defensible distinction the paper has not made.)
2. Address the empirical case: name specific learning-mechanics
   contributions (μP, Muon, scaling-law-derived training recipes) that
   were *adopted at the frontier despite* the bitter-lesson objection,
   not adopted *as* engineering shortcuts that scaled methods produced.
3. Acknowledge that Sutton's prediction has held in chess, Go, vision,
   speech, and language — and argue why deep-learning *theory* is the
   exception rather than the next instance of the pattern.

---

## U2. Replication / measurement skepticism

**Steel-manned form**: See `strongest-objections.md` §B2. Scaling-law
exponents have non-trivial uncertainty (Besiroglu et al. 2024 replication of
Hoffmann/Chinchilla: α ≈ 0.348 ± 0.039, β ≈ 0.366 ± 0.039; point-estimate
shifts of ~0.05-0.09 between original and replication). The paper itself
admits in Open Direction 7 (LR 1320): "no framework can robustly do so across
realistic settings."

**Why unaddressed**: The paper presents universality and scaling-law
robustness as evidence of an *emerging* mechanics (§2.3, §2.5) but does not
discuss the cross-lab variability of the very exponents the theory aspires to
predict. Open Direction 7 admits the predictive failure but does not connect
it to the universality-claim epistemics. Besiroglu et al. 2024 is not cited
(grep against `paper/2604.21691v1.txt` confirms).

**What the paper would need to say**:

1. Acknowledge the Besiroglu replication and the standard-error magnitudes.
2. Distinguish *which* universality claims are stable to two significant
   figures (e.g., presence of power-law form) from which are exponent-level
   (and therefore noisier).
3. Articulate what variance in exponents would falsify the universality
   claim. If a theory predicts α to two significant figures and the
   empirical estimate has ±0.04 SE that drifts ~0.09 across labs, the
   theory's predictive claim must be calibrated to that noise floor.

---

## U3. Domain skepticism — RL, diffusion, multi-modal

**Steel-manned form**: See `strongest-objections.md` §B3. The five pillars are
substantially derived from supervised vision and language. RL appears as Open
Direction 1's wishlist; diffusion gets passing references in §2.5; RLHF,
mixture-of-experts, agentic systems, and tool-use loops are not engaged. RL
in particular violates the stationary-loss-surface, identifiable-gradient-flow
assumptions implicit in the training-dynamics frame.

**Why unaddressed**: There is no §2.6 or sub-section dedicated to the
applicability of mechanics to non-supervised settings. Diffusion citations
in §2.5 (Zhang et al. 2024; Kadkhodaie 2024; Kamb & Ganguli 2025; Niedoba
2025) all support universality of *representations* across DiT/UNet — they
do not establish that the training-dynamics frame transfers. RL is named in
Open Direction 1 only as a question.

**What the paper would need to say**:

1. A dedicated section on the transferability of the five pillars to RL
   (PPO, DPO, RLHF, on-policy methods with non-stationary policies),
   diffusion training (denoising score matching, flow matching),
   mixture-of-experts (with discrete routing), and agentic systems.
2. Concede that some pillars (universal representations, scaling laws,
   universal inductive bias) have empirical support across these domains
   while others (training dynamics, edge of stability) require
   reformulation.
3. Identify which of the 10 open directions are vision/language-specific
   and which are believed to generalize.

---

## U4. SLT camp — already-formalized objection

**Steel-manned form**: See `strongest-objections.md` §B4. Sumio Watanabe's
Singular Learning Theory (Watanabe 2009 book *Algebraic Geometry and
Statistical Learning Theory*, Cambridge) provides a rigorous algebraic-
geometric foundation for learning in singular models, with birational
invariants (RLCT, singular fluctuation) that play the role of effective
parameter counts in non-identifiable models — exactly the regime deep neural
networks occupy.

**Why partially addressed**: §3 lists "Developmental interpretability /
Singular learning theory" as a perspective and says "We see this community as
seeking the same goal we suggest here" (canonical-summary §3 table; LR
~1004-1087). Watanabe 2009 and Hoogland et al. 2023 are cited. This is
*acknowledgement*, not engagement.

**Why still unaddressed**: The paper does not argue why a new program (with
new vocabulary — "learning mechanics") is warranted given that SLT already
provides:
- Mathematical rigor (algebraic geometry, Hironaka resolution, central limit
  theorems for singular models).
- Birational invariants that quantify effective complexity.
- A growing applied program (Hoogland et al. devinterp, the AI safety org
  Timaeus) targeting the same phase-transition phenomena.

The relationship looks like rebranding rather than complement.

**What the paper would need to say**:

1. Explicit comparison: where does learning mechanics extend SLT? Where
   does it cover phenomena SLT cannot? Where do the two frameworks make
   distinct, testable predictions?
2. A division-of-labor argument: what does "physics-style" mechanics buy
   that SLT's algebraic-geometric approach does not?
3. Acknowledge that several acknowledgements names (Hoogland) come from
   the SLT/devinterp community and explain the intended division of
   research effort.

---

## U5. Empiricist-reductionist — emergent capabilities

**Steel-manned form**: See `strongest-objections.md` §B5. "Coarse aggregate
statistics" by construction averages over capability cliffs, training
instabilities, and emergent capabilities — the phenomena that matter for AI
safety, governance, and deployment. This is in tension with the paper's own
safety claim in §1.2 ("clarity needed for reliability, oversight, and
control"; LR 207-217).

**Why unaddressed**: The paper acknowledges sudden phase transitions in
circuit formation as a phenomenon mech-interp identifies (canonical-summary
§3.1 — Elhage 2022, Chen 2023, Gopalani 2024, Park 2024) and as something
learning mechanics should help explain. But the paper's chosen *level*
(coarse aggregate statistics) is in direct methodological tension with
the *fineness* of the phenomena the safety frame requires resolved.

**What the paper would need to say**:

1. Reconcile the desideratum that mechanics be coarse-aggregate (abstract,
   §1.1) with the requirement that it predict capability cliffs and phase
   transitions for safety relevance.
2. Position relative to the Schaeffer 2023 mirage paper (which would
   rebut some emergence claims) *and* Wei 2022 / Olsson 2022 / Anthropic
   superposition work (which preserves genuine sudden transitions).
3. Specify which classes of safety-relevant phenomena are predicted to
   yield to coarse-aggregate analysis and which are conceded to require
   mech-interp's finer resolution.

---

## U6. Practitioner skepticism — toy models don't transfer

**Steel-manned form**: See `strongest-objections.md` §B6. NTK does not
feature-learn (Yang & Hu 2021); deep linear networks lack the nonlinearities
that drive interesting capability-learning behavior; two-layer mean-field
results have known qualitative failures at depth. A frontier engineer sees
the behaviors that matter — instruction following, in-context learning, tool
use — emerge from interactions the toy models cannot reach.

**Why partially addressed**: §2.2 (lazy/rich dichotomy) and Open Direction 1
("simple, solvable models of genuinely deep, nonlinear learning") name the
gap. Open Direction 5 (the Discretization Hypothesis) explicitly asks
whether finite networks are properly understood as approximations to infinite
limits — i.e., whether toy-limit predictions transfer.

**Why still unaddressed**: The paper *names* the gap as an open direction
without providing evidence the gap will close. The most-cited
counter-example (NTK ≠ feature learning) is in the paper's bibliography
(Yang & Hu 2021 cited in §2.2 / §2.4) but the practitioner-skeptic
implication ("therefore most NTK-derived predictions about transfer learning
are at best zeroth-order") is not stated.

**What the paper would need to say**:

1. A success-rate accounting: how often have toy-model predictions held up
   when scaled to frontier models (μP yes; NTK feature-learning no; mean-
   field depth corrections partially)?
2. A research bet: which of the 10 open directions are predicted to close
   in 5 years vs. 10 vs. 20?
3. A failure criterion: what would convince the authors that the
   toy-models-don't-transfer skeptic was right and a different theoretical
   approach (e.g., empirically grounded, mech-interp-driven) is the
   better long-run path?

---

## Aggregate damage assessment

The two most damaging unaddressed objections, in this lane's view, are:

1. **U1 (Bitter Lesson)** — because it is the dominant skeptical
   methodology at frontier labs and is conspicuously absent from the §3
   perspectives table.
2. **U5 (Empiricist-reductionist on emergence)** — because it directly
   undercuts the paper's safety-relevance claim (§1.2 LR 207-217) which
   is the strongest external argument for the program.

U2 (replication) and U4 (SLT) are damaging at the methodological-rigor
level. U3 (domain) and U6 (practitioner) are partially conceded as open
directions and so are weaker as standalone objections than as constraints
on the timeline of progress.
