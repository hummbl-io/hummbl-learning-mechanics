# Rebuttal Quality Assessment

**Lane D output 2/4** — for arXiv 2604.21691v1 §4 (LR 1181-1247). For each of
the 5 stated objections (O1-O5), this document records: the verbatim
objection, the paper's response (paraphrased with line refs to verbatim),
a verdict (strong | moderate | weak), and what is missing or hand-waved.

Verdict scale:
- **Strong** — response addresses the steel-manned version, cites supporting
  evidence, and the concession (if any) is calibrated.
- **Moderate** — response addresses a partial form of the objection or relies
  on framing rather than evidence; objection survives in stronger form.
- **Weak** — response misses the strongest form, hand-waves, or restates the
  thesis without engaging the counter.

---

## O1. History-of-failed-attempts

**Verbatim** (LR 1187-1190): "Competent researchers have been trying to develop
a theory of deep learning for decades, and we don't have one. Surely if there
was a theory, we would have already found it."

**Paper's response** (LR 1192-1202): Three reasons for optimism — (1) practical
success of deep learning is recent, so phenomena to mine are recent
(scaling-law observations, universal-representation findings of last few years
specifically called out); "These developments have turned the search for a
theory of deep learning from a mathematics into an empirical science"; (2)
field is bigger and more diverse (physics, math, neuroscience joining); (3)
major sciences usually take decades.

**Verdict: MODERATE.**

**What works**: The "empirical science" pivot is a genuine point — deep
learning research now has fast experiment turnaround the prior mathematical
theory programs lacked. The decades-take-decades framing is reasonable.

**What's missing or hand-waved**:

1. The response counts only optimistic recent developments. It does not
   address that prior frameworks (NTK, mean-field, IB, SLT) each had their
   moment of optimism and then stalled before frontier-relevant
   prediction. Past optimism episodes are not analyzed.
2. "Field is bigger" is a capacity argument; the steel-manned objection (see
   O1-Steel in `strongest-objections.md`) is that field size has been
   *growing* simultaneously with the theory-empirics gap *widening*. More
   minds is necessary but not sufficient.
3. The Rahimi 2017 alchemy critique is not engaged. That critique is the
   cleanest articulation of the objection and was given by an insider with
   a NeurIPS Test-of-Time award.
4. The response does not specify what would falsify the optimism — i.e.,
   what would convince the authors that we are still in an alchemy regime
   in 2030 or 2035.

---

## O2. Complexity mismatch (toys vs LLMs)

**Verbatim** (LR 1204-1206): "The objects currently understood from theory are
very primitive compared to e.g. LLMs. Surely first-principles understanding of
large models is too heavy a lift."

**Paper's response** (LR 1206-1221): The near-term hope is "local theories" of
basic building blocks, not a constructive theory of the whole model. Cites
empirical scaling laws (§2.3), hyperparameter scaling (§2.4), NTK-based data
attribution (Park 2023b), theoretically motivated optimizers (Gupta 2018,
Jordan 2024 [Muon]). Argues identifying right basic objects in a field often
makes applied questions tractable — atoms underlying chemistry, EM enabling
optics. Mech-interp can use learning-mechanics tools.

**Verdict: MODERATE.**

**What works**: The "local theories" framing is a legitimate retreat to a
defensible position. μP / Maximal Update Parameterization (Yang & Hu 2021) is
a real, deployed example of theory-derived practice at scale. Muon is a more
recent example. The atoms→chemistry analogy is pedagogically apt for the
*kind* of theory imagined.

**What's missing or hand-waved**:

1. The Yang & Hu result establishing the Dynamical Dichotomy (NTK ≠ feature
   learning) is not invoked, and it is the central technical wedge the
   skeptic uses. The paper instead leans on its abstract benefits without
   conceding that several of the most-developed analytical limits *kill the
   phenomenon they aim to explain*.
2. "Local theories" as listed are mostly hyperparameter-engineering wins.
   That is a narrower scope than the desideratum 6 ("greatly reducing the
   need for hyperparameter tuning, giving predictive tools for dataset
   design, and providing rigorous foundations for AI safety work"). The
   safety part is unsupported by the local-theories evidence given.
3. The atoms-chemistry analogy assumes the right basic objects exist and
   are knowable. The objection is precisely that the atoms-of-deep-learning
   may be intrinsically intertwined with data and scale in a way that
   prevents clean factorization.

---

## O3. Wrong level of analysis

**Verbatim** (LR 1223-1224): "What matters is a model's high-level behavior.
Microscopic theories are too zoomed in to see this."

**Paper's response** (LR 1224-1228, footnote 14): Models can be studied at
physics, biology, or psychology levels (last includes capabilities,
personality, goals); "It seems likely that study at all levels will be
necessary"; learning mechanics is "the farthest from model psychology, with
mechanistic interpretability (the biology) lying in the middle." Roughly maps
to Marr's levels (footnote 14).

**Verdict: WEAK.**

**What works**: The Marr-levels framing is a tidy taxonomy and the concession
that learning mechanics is "farthest" from psychology is honest.

**What's missing or hand-waved**:

1. Conceding the levels are independent and that mechanics is the farthest
   from decision-relevant phenomena does not address *why* effort should
   prioritize that level. The objection survives intact: if I care about
   capability cliffs, jailbreaks, deceptive alignment, or governance, the
   biology and psychology levels look like better marginal investments.
2. The paper's safety-relevance argument (§1.2 LR 207-217) is in tension
   with the §4 O3 concession. The safety claim says theory will help
   regulators describe what they're regulating; the O3 concession says the
   theory is far from the behavioral level regulators actually evaluate.
3. The Marr analogy is suggestive but does not argue *that* the analogy
   holds for deep learning specifically. Marr's levels were defended for
   biological vision. The transposition is a metaphor, not an argument.
4. There is no engagement with the AI-safety-evaluations community
   (Anthropic RSP, Apollo, METR) whose entire bet is that the psychology
   level is more tractable than the physics level.

---

## O4. Need a theory of data, not deep learning

**Verbatim** (LR 1230): "We don't need a theory of deep learning, we need a
theory of data."

**Paper's response** (LR 1230-1233): "We think we need both: we need a theory
of the structure in data and a theory of how a parameterized model learns it.
We touch on the necessity of developing a useful theory of data in Section
2.5 and Open Direction 2. These are both part of the project of developing a
mechanics of learning."

**Verdict: WEAK.**

**What works**: Acknowledging the data-theory need is correct and Open
Direction 2 is a legitimate placeholder.

**What's missing or hand-waved**:

1. This is the shortest response in the §4 set — three sentences. The
   skeptic's strong claim is not "we *also* need data theory" but "the
   residual variance after fixing data and compute is small, so deep
   learning theory is *mostly* data theory under another name." That
   strong claim is not engaged.
2. The paper's own §2.5 evidence (matched performance across architectures
   when compute and data are matched; cross-architecture representation
   convergence) is *evidence for* the strong skeptic position. The paper
   uses this evidence in support of universal phenomena but does not face
   that the same evidence undercuts the architecture/optimizer-centricity
   of mechanics.
3. "These are both part of the project" is a definitional move — folding
   data theory into "learning mechanics" by naming. It does not address
   whether the *production function* for progress is better at the data
   level than the parameter-dynamics level.
4. No engagement with data-centric ML practitioners (e.g., the broader
   data-quality / scaling-data-mix literature) who would press the strong
   form.

---

## O5. AI will understand itself first

**Verbatim** (LR 1239): "AI will understand itself before we do. Why try to
build theory?"

**Paper's response** (LR 1239-1246): Three parts — (1) theory is already
useful and impact will grow near-term; (2) "It seems unlikely that AI working
in isolation will suddenly and separately 'solve deep learning theory.' It
seems more likely that breakthrough progress in a transitory period will come
from human scientists using or working with AI, and expert humans will remain
in the loop"; (3) AI safety needs human oversight, "having a human-parseable
theory of deep learning gives us a foot in the door."

**Verdict: MODERATE.**

**What works**: Part 3 (safety needs human-parseable theory) is genuinely
forceful — even an automated discovery process needs to produce theory humans
can audit, which favors the kind of physics-style mechanics the paper
proposes. Part 1 is reasonable.

**What's missing or hand-waved**:

1. Part 2 ("breakthroughs likely come from human-AI collaboration") is
   asserted, not argued. Recent AI-driven scientific discoveries
   (AlphaProof's IMO-level theorem proving, AlphaFold, AlphaEvolve's
   improved matrix-multiplication algorithms, Sakana's AI Scientist,
   Anthropic's interpretability agents) suggest the share of AI-driven
   discovery is non-trivial and rising.
2. The *timing* form of the objection — "marginal return on a human-led
   program drops if AI dominates the production function within 5-10
   years" — is not engaged.
3. "Foot in the door" is a metaphor doing significant lifting. The
   strongest version of the safety argument would name specific oversight
   tasks where a human-parseable theory is irreplaceable, and would argue
   that the theory the paper envisions (training-process dynamics, coarse
   aggregate statistics) is the form of human-parseable theory that
   matters. As written, the response is compatible with mech-interp being
   a more direct path to oversight.
4. No engagement with the field's incentive question: should young
   researchers commit a PhD (~5 years) to a theory program if a substantial
   fraction of progress will come from automated systems?

---

## Summary table

| Obj | Verdict | Strongest form addressed? | Key missing piece |
|-----|---------|---------------------------|-------------------|
| O1  | Moderate | Partial — past failures unanalyzed | Rahimi 2017 alchemy critique not engaged; no falsification criterion |
| O2  | Moderate | Partial — local-theories defensible but narrow | Yang & Hu Dynamical Dichotomy not conceded; safety jump unsupported |
| O3  | Weak | No — Marr levels concede the wrong-level claim | No argument for prioritizing the level conceded to be farthest from phenomena that matter |
| O4  | Weak | No — strong form ("mostly data") not engaged | §2.5 evidence cuts against architecture/optimizer-centricity |
| O5  | Moderate | Partial — safety part is forceful; timing not | Recent automated-discovery track record not faced; PhD-incentive form not engaged |
