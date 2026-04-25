# Open Questions — From arXiv 2604.21691 §5

**Source**: `paper/2604.21691v1.txt` lines 1248-1352 (extracted from PDF p21-23 via `pdftotext -layout`).
**Status v2**: VERIFIED — all 10 Open Directions captured verbatim or near-verbatim.
**Note**: Paper says these are "loosely ordered by their connection to the lines of evidence introduced in Section 2."

The paper's §5 opens:

> "It is important for any field, at any stage of development, to have a sense of its important open questions and goals. In this section, we present a curated list of open directions which we expect can be solved by a theory of the mechanics of learning in the next decade. ... For a longer catalog and a forum for community discussion, see learningmechanics.pub/openquestions."

---

## Open Direction 1: What are simple, solvable models of genuinely deep, nonlinear learning?

> "As discussed in Section 2.1, deep linear networks and kernel methods are the two main workhorse solvable models of learning mechanics. The first captures nonlinear dynamics of the parameters, and the second learns nonlinear functions of the data. While a few special cases of solvable models with both forms of nonlinearity are known, no unified framework has emerged.
>
> Can we get the best of both worlds while maintaining some level of generality? Is there a class of solvable model that captures both deep, nonlinear dynamics and nonlinear function learning? Can such models illuminate new things about feature learning, the role of depth, optimization phenomena (e.g. progressive sharpening), and architectural innovations (e.g. normalization layers, residual streams, self-attention, and gated nonlinearities)? Can it be usefully applied to modern learning paradigms like self-supervised learning, reinforcement learning, and denoising diffusion?"

## Open Direction 2: What would a theory capable of capturing natural data look like?

> "Deep neural networks find and exploit structure in natural data. This means that the structure of the data must somehow enter into our theories. What is this structure, and how do we find it?
>
> Despite the complexity of data, in many cases models appear to derive their learning signal from a small set of sufficient statistics. What are these minimal data statistics, and how do they enter into a predictive theory of what the model learns? Are these statistics different for different models and at different stages of training? Can we describe the relevant structure in a dataset in terms of a model with free parameters found via an empirical fit?"

## Open Direction 3: Does deep learning implicitly minimize some notion of functional complexity?

> "Deep networks trained by conventional optimizers are widely believed to have some sort of bias towards learning simple functions. This idea has surfaced many times under different names (e.g. implicit regularization, maximum margin bias, simplicity bias, and spectral bias), but has only been characterized precisely in highly specific settings, and a general picture has not been found. Do deep neural networks broadly seek to minimize some precise notion of complexity among functions with low loss?
>
> If so, what is the appropriate notion of complexity — Kolmogorov, circuit, weight norm, or something else? In what settings or limits is this minimization exact, and when is it only approximate? **Do the sparse features and circuitry studied by mechanistic interpretability naturally emerge as the solution to this minimization problem?**"

## Open Direction 4: How do we formally define the features learned by neural networks?

> "Mechanistic interpretability seeks to identify and disentangle the features, circuits, and mechanisms learned by neural networks. Can these concepts be given precise mathematical definitions grounded in first principles? What formal structures naturally emerge from such a definition? Can we use these notions to evaluate and formalize central assumptions of mechanistic interpretability, including **linear representability, locality, sparsity, and compositionality**, as discussed in Section 3? How do these ideas connect with the less semantically-meaningful — but more precise — rich vs. lazy picture of feature learning discussed in Section 2.2?"

## Open Direction 5: Are finite neural networks properly understood as approximations to infinite limits?

> "In Section 2.2, we articulated the **Discretization Hypothesis**, which states that finite neural networks are simply discretized approximations to infinite networks, analogous to how a spatiotemporal discretization is used to numerically approximate the solution to a differential equation. For network width, the limiting continuous object is the measure of neuron activity in hidden layers, while finite depth in a residual network can be viewed as a discretization of a neural SDE or ODE. Small step sizes can render stochastic optimization algorithms approximately equivalent to some kind of flow. In this view, increasing model size (and decreasing learning rate while commensurately increasing step count) serve essentially to improve model performance by decreasing discretization error, at the price of additional computation. Is this the right way to understand width, depth, learning rate, and other finite hyperparameters in deep learning? What does the limiting continuum system look like?"

## Open Direction 6: Can we understand and eliminate all hyperparameters?

> "In Sections 2.2 and 2.4, we outlined a research program in which hyperparameters are systematically analyzed, disentangled, and in some cases removed by taking appropriate limits. How far can this program go? Can we reach **zero hyperparameters**, or are some hyperparameters irreducible? If we eliminate all hyperparameters, what remains?"

## Open Direction 7: Can we predict scaling law exponents a priori?

> "As discussed in Section 2.3, large models exhibit robust power-law scaling of loss with respect to model size, data, and compute. The observed exponents are nontrivial: they do not appear to be simple fractions which might result from elementary dimensionality arguments. It is widely believed that these values are driven largely by structure latent in the dataset, but may also depend on details of the architecture and optimizer. While many explanations for scaling laws have been proposed, a decisive test of any such theory is its ability to predict these exponents quantitatively from first principles. **At present, no framework can robustly do so across realistic settings.** Can we develop a theory of scaling laws that both explains why power laws arise and predicts their exponents a priori? What measurements of the dataset, architecture, and optimization are required to do so?"

## Open Direction 8: How does loss curvature interplay with architecture, features, and generalization?

> "As discussed in Sections 2.3 and 2.4, a significant feature of deep learning optimization is that the optimizer implicitly regularizes the curvature (i.e. Hessian) along its trajectory, by steering towards regions of the loss landscape with lower curvature. While progress has been made on formalizing this effect using curvature-penalized gradient flows, it remains unclear how these curvature dynamics relate to other concerns in deep learning theory. Why does the curvature tend to rise in the absence of any such implicit regularization, and can this 'progressive sharpening' be attributed to certain properties of the architecture or data distribution? How does the implicit curvature regularization affect the features that are learned? Why does it sometimes lead to improved generalization?"

## Open Direction 9: What makes for a good optimizer in deep learning?

> "It remains fundamentally unclear why some deep learning optimizers work better than others. Why do adaptive methods, such as **Adam and Muon**, consistently outperform simpler alternatives like SGD when training large language models? How does adaptive preconditioning in these optimizers interact with a network's architecture and loss landscape to lead to faster, more stable training? Can we identify fundamental principles that explain the success of modern optimizers, predict when they will fail, and guide the design of new ones?"

## Open Direction 10: In what sense do large models trained differently learn similar representations?

> "In Section 2.5, we discussed evidence that large models trained from different random seeds — and sometimes even with different widths, architectures, data, or objectives — tend to learn similar internal representations. A precise version of this claim would be very powerful: understanding how representation learning is universal would give us confidence that theory developed for one model and setting transfers to many others.
>
> The central difficulty here is methodological: how do we assess 'similarity'? There is no single way to compare high-dimensional representations — metrics based on kernel alignment, nearest-neighbors, model stitching, and more compare different aspects of representation geometry. Which ones are stable across training regimes? What is the appropriate metric that quantifies this similarity? What is the largest range of experimental settings under which convergence is observed — what are the **representation universality classes**?"

---

## Cross-references

- **Open Directions 1, 5, 6** ← §2.1, §2.2 (solvable settings + tractable limits)
- **Open Direction 2, 10** ← §2.5 (universal phenomena, structure in data)
- **Open Directions 3, 4** ← §3.1 (intersection with mechanistic interpretability)
- **Open Directions 7, 8** ← §2.3 (empirical laws, edge of stability, progressive sharpening)
- **Open Direction 9** ← §2.4 (hyperparameters / optimizer choice)

## Pull-out: language flagged as Lane-relevant

- **Lane B (pillar audit)**: Open Direction 7 explicitly admits "no framework can robustly" predict scaling law exponents — useful evidence for pillar (c) strength assessment
- **Lane C (adjacency map)**: Open Directions 3, 4 are explicitly framed as "where we hope to support mech interp" — good triangulation against §3.1 symbiosis claims
- **Lane D (skeptic case)**: the paper's admission in OD 7 ("no framework can robustly") is itself a self-cited limitation skeptics will quote
- **Lane F (watch list)**: companion site at learningmechanics.pub/openquestions hosts a longer catalog — Lane F should mirror periodically

## Cross-reference to repo `open-questions.md`

The repo-level `/open-questions.md` has three layers; this file is now the
authoritative source for layer (1) "From the paper itself". Lane F should
mirror these into that file as well, so the repo-level file stays the
single index for swarm-wide use.
