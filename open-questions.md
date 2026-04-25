# Open Questions

**Mirror policy**: Manual sync from https://learningmechanics.pub/openquestions
**Last sync**: 2026-04-25 (initial fetch did not return an explicit list yet)
**Next sync**: weekly via Lane F

The intent is to have three layers:

1. Open questions the paper itself raises (Lane A populates from conclusion)
2. Open questions on the companion site (Lane F mirrors)
3. Our own open questions (anyone may append)

---

## (1) From the paper itself

Populated by Lane A v2 from §5 (PDF p21-23). Full verbatim text and cross-references in `swarm/lane-A-deep-read/output/open-questions-from-paper.md`.

The paper presents **10 open directions**, "loosely ordered by their connection to the lines of evidence introduced in Section 2":

1. **Simple, solvable models of genuinely deep, nonlinear learning?** — unify deep linear net dynamics with kernel methods' function-learning nonlinearity. Apply to SSL, RL, diffusion?
2. **Theory capable of capturing natural data?** — what minimal data statistics drive learning? do they vary by model and training stage?
3. **Does deep learning implicitly minimize functional complexity?** — Kolmogorov, circuit, weight norm, or another notion? Do mech-interp's sparse features arise as solutions to this minimization?
4. **Formally define learned features.** — can linear representability, locality, sparsity, compositionality (mech interp's 4 working assumptions) be derived from training dynamics?
5. **Discretization Hypothesis.** — finite networks as discretized approximations to infinite limits; what does the limiting continuum look like?
6. **Eliminate all hyperparameters.** — can we reach zero hyperparameters, or are some irreducible?
7. **Predict scaling law exponents a priori.** — paper acknowledges "no framework can robustly do so across realistic settings."
8. **Loss curvature ⇄ architecture, features, generalization.** — progressive sharpening, edge of stability, why curvature regularization sometimes helps generalization.
9. **What makes a good optimizer?** — why Adam and Muon beat SGD on LLMs.
10. **Representation universality classes.** — when do different models learn similar reps? Which similarity metric is canonical?

Cross-references:
- 1, 5, 6 ↔ §2.1-§2.2 (solvable settings, tractable limits)
- 2, 10 ↔ §2.5 (universality)
- 3, 4 ↔ §3.1 (mech interp)
- 7, 8 ↔ §2.3 (empirical laws)
- 9 ↔ §2.4 (hyperparameters)

## (2) From learningmechanics.pub

*To be populated by Lane F from companion site mirror.* Paper points to
`learningmechanics.pub/openquestions` as "a longer catalog and a forum for
community discussion" — Lane F should mirror these as they accumulate.

## (3) Our open questions

- [ ] How will the SLT camp respond to "learning mechanics" naming? Specific
      voices to watch: Murfet, Wei, Watanabe lineage. (Note: paper credits
      Watanabe 2009 as basis for SLT in §3 perspectives.)
- [ ] Does the paper's "coarse aggregate statistics" framing exclude
      mechanistic interpretability's atomic findings (specific circuits,
      specific features)? **§3.1 is more nuanced than this** — paper claims
      symbiosis, with mech interp providing data-points and learning
      mechanics providing the "physics" beneath. Is this coherent?
- [ ] Does learning mechanics make any prediction that frontier-lab
      practitioners would find non-obvious / novel? Open Direction 7
      acknowledges scaling-law exponent prediction is **not yet possible**
      "across realistic settings" — so the answer at v1 is: not in general.
- [ ] What would falsify the theory? The abstract claims "falsifiable
      quantitative predictions" — but the paper itself does not offer a
      single falsifying experiment. Lane D should pursue this gap.
- [ ] Where does diffusion / generative modeling fit in the five pillars?
      §2.5 mentions diffusion (Zhang 2024, Kadkhodaie 2024, Kamb 2025);
      RL gets a passing mention in OD1; both warrant Lane D scrutiny.
- [ ] Is "learning mechanics" the right name? Paper's defense: "By analogy
      to classical, continuum, statistical, and quantum mechanics..." (§1.1).
      But §3.1 uses physics/biology metaphor heavily — is "mechanics"
      narrower than the framing implies?
- [ ] (NEW from Lane A v2) The paper notes mech interp has **split into
      "ambitious" and "pragmatic" camps** (§3.1 fn 12). Which camp is
      learning mechanics most natural ally to? The ambitious camp seems
      obvious. What does this mean for adoption among the pragmatic camp?
- [ ] (NEW from Lane A v2) Tenet 4 says "guidance from a live human will
      help you" and "you can get pretty far... talking to AI, but it
      doesn't replace human collaboration." How does this play with
      Reuben's multi-agent swarm? (The swarm may *be* an experiment in
      whether AI-assisted reading reaches the same insight as human
      mentorship — Lane E worth tracking.)
