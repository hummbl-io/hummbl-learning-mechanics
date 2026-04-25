# Evidence Log — Lane D

**Lane D output 4/4** — every named skeptic and every quote attributed in the
strongest-objections / rebuttal-quality / unaddressed-objections deliverables.
Per `AGENTS.md` anti-fabrication protocol, every author attribution must match
`bibliography/AUTHORS_CANONICAL.md` (for the synthesis paper) and every
external skeptic position cites a public source.

Format: claim → source → fetch timestamp (where webfetched).

---

## Paper-internal citations (verified against `paper/2604.21691v1.txt`)

| # | Claim | Location | Verbatim status |
|---|---|---|---|
| 1 | "Competent researchers have been trying to develop a theory of deep learning for decades, and we don't have one." | §4 LR 1187-1188 | VERIFIED |
| 2 | "These developments have turned the search for a theory of deep learning from a mathematics into an empirical science" | §4 LR 1195-1196 | VERIFIED |
| 3 | "The objects currently understood from theory are very primitive compared to e.g. LLMs." | §4 LR 1204-1205 | VERIFIED |
| 4 | "What matters is a model's high-level behavior. Microscopic theories are too zoomed in to see this." | §4 LR 1223-1224 | VERIFIED |
| 5 | "Learning mechanics (the physics of deep learning) is the farthest from model psychology, with mechanistic interpretability (the biology) lying in the middle and connecting the two." | §4 LR 1227-1228 | VERIFIED |
| 6 | "We don't need a theory of deep learning, we need a theory of data." | §4 LR 1230 | VERIFIED |
| 7 | "We think we need both: we need a theory of the structure in data and a theory of how a parameterized model learns it." | §4 LR 1230-1231 | VERIFIED |
| 8 | "AI will understand itself before we do. Why try to build theory?" | §4 LR 1239 | VERIFIED |
| 9 | "It seems unlikely that AI working in isolation will suddenly and separately 'solve deep learning theory.'" | §4 LR 1242 | VERIFIED |
| 10 | "having a human-parseable theory of deep learning gives us a foot in the door" | §4 LR 1245-1246 | VERIFIED |
| 11 | Open Direction 7: "no framework can robustly do so across realistic settings" (predict scaling-law exponents) | §5 OD7 LR 1320 | VERIFIED |
| 12 | "the training and application of large models remains more alchemy than science" | §3 (canonical-summary table) | VERIFIED via Lane A canonical-summary §3 table (paper p17-18) |
| 13 | Safety pull-quote: "Some form of regulation will likely be necessary, but it is difficult to regulate a technology that we cannot clearly describe…" | §1.2 LR 207-217 | VERIFIED via Lane A canonical-summary §1.2 |

---

## External skeptic citations

### Sutton, Richard (Bitter Lesson)

- **Source**: Sutton, R. S. (2019). "The Bitter Lesson." Essay,
  incompleteideas.net.
  URL: http://www.incompleteideas.net/IncIdeas/BitterLesson.html
  (Note: Direct WebFetch of incompleteideas.net failed with self-signed
  certificate error during this lane's research, 2026-04-25.
  Fetched alternative routes: Wikipedia "Bitter lesson" page; UT-Austin
  course mirror; web search results.)
- **Verbatim quote used**: "they are not what should be built in, as their
  complexity is endless; instead we should build in only the meta-methods
  that can find and capture this arbitrary complexity."
  Source: Web-search-returned snippet (Google Search, 2026-04-25, query
  `Sutton "we should build in only the meta-methods" Bitter Lesson exact
  quote discovery`). The snippet attributes this verbatim to Sutton's
  essay.
  **[VERIFICATION CAVEAT]**: This quote was retrieved via search snippet
  rather than direct fetch of the original due to the cert error.
  Tagged `[VERIFIED via web-search snippet, original PDF fetch failed
  2026-04-25 due to self-signed cert]`. The Wikipedia page on "Bitter
  lesson" (fetched 2026-04-25) confirms the essay's existence and
  paraphrases the principle but does not include this specific verbatim.
- **Wikipedia paraphrase used**: "general approaches that scale with
  available computational power tend to outperform ones based on
  domain-specific understanding because they are better at taking
  advantage of the falling cost of computation over time."
  Source: en.wikipedia.org/wiki/Bitter_lesson, fetched 2026-04-25.

### Rahimi, Ali (Alchemy)

- **Source**: Rahimi, A. (2017). NeurIPS 2017 Test-of-Time Award
  acceptance speech, on the Random Features paper (Rahimi & Recht 2007).
  Talk title commonly referenced as "Machine learning has become alchemy."
  YouTube recording: https://www.youtube.com/watch?v=x7psGHgatGM
  Synced summary cited: https://synced.medium.com/lecun-vs-rahimi-has-machine-learning-become-alchemy-21cb1557920d
- **Quote attributed**: "machine learning has become alchemy"; "I would
  like to live in a society whose systems are built on top of verifiable,
  rigorous, thorough knowledge, and not on alchemy."
  Source: web-search result (Google Search, 2026-04-25, query
  `Ali Rahimi NeurIPS 2017 "alchemy" deep learning rigor speech Ben Recht
  response`). The Synced summary is the secondary source for these
  excerpts.
- **LeCun response**: Yann LeCun, public response (Facebook post,
  Dec 2017): characterized Rahimi's framing as "insulting" and "wrong";
  "what Ali calls alchemy is in fact engineering." Quote attributed via
  web-search summary, secondary source: Synced article.
  Mirror PDF (LeCun response): https://www2.isye.gatech.edu/~tzhao80/Yann_Response.pdf
  (not directly fetched in this lane).

### Watanabe, Sumio (Singular Learning Theory)

- **Source**: Watanabe, S. (2009). *Algebraic Geometry and Statistical
  Learning Theory*. Cambridge Monographs on Applied and Computational
  Mathematics, vol. 25. Cambridge University Press. ISBN 9780521864671.
- **Author homepage**: https://sites.google.com/view/sumiowatanabe/home
  (sub-page on SLT: /home/singular-learning-theory) — fetched indirectly
  via web search 2026-04-25.
- **Concepts used in this lane**: real log canonical threshold (RLCT),
  singular fluctuation, Hironaka's Resolution of Singularities applied to
  parameter-space singular varieties for non-identifiable models.
  Source: nLab "singular learning theory"
  (https://ncatlab.org/nlab/show/singular+learning+theory) and
  Watanabe homepage, both surfaced via web search 2026-04-25.
- **Devinterp connection**: Hoogland et al. (2023) — *also cited in the
  paper itself* (canonical-summary §3 table; paper acknowledges
  developmental interpretability program). See `bibliography/CITATIONS.bib`
  for the synthesis-paper-internal citation.

### Yang, Greg & Hu, Edward (Feature Learning in Infinite-Width)

- **Source**: Yang, G. & Hu, E. J. (2021). "Feature Learning in
  Infinite-Width Neural Networks." arXiv 2011.14522. ICML 2021.
  http://proceedings.mlr.press/v139/yang21c/yang21c.pdf
- **Used for**: Dynamical Dichotomy Theorem ("any parametrization in this
  space either admits feature learning or has an infinite-width training
  dynamics given by kernel gradient descent, but not both"). Web-search
  retrieved this characterization, 2026-04-25.
- **Cross-reference**: This paper IS cited in the synthesis paper §2.2 /
  §2.4 (Yang & Hu 2021 is in the canonical-summary §2.2/§2.4 citation
  list). The skeptic-relevant *implication* (NTK predictions about
  transfer learning are at best zeroth-order) is the lane-D analytic
  contribution, not a verbatim quote.

### Besiroglu, Erdil, Barnett, You (Chinchilla replication)

- **Source**: Besiroglu, T., Erdil, E., Barnett, M., You, J. (2024).
  "Chinchilla Scaling: A Replication Attempt." arXiv 2404.10102.
  https://arxiv.org/html/2404.10102
- **Quantitative claim used**: "Besiroglu et al. report error bars for
  the key exponents: α ≈ 0.348 ± 0.039 and β ≈ 0.366 ± 0.039."
  Source: Web search (Google Search, 2026-04-25, query
  `scaling law exponents reproducibility seed variance Hoffmann Chinchilla
  DeepMind error bars`); the search-returned snippet directly quotes
  these standard errors and attributes to Besiroglu et al. 2024.
  **[VERIFICATION CAVEAT]**: Numeric values from search snippet, not
  direct PDF fetch. The Besiroglu paper's arXiv abstract confirms the
  replication scope; specific decimal values should be re-verified by
  direct fetch in any downstream use.

### Schaeffer, Miranda, Koyejo (Emergent abilities mirage)

- **Source**: Schaeffer, R., Miranda, B., Koyejo, S. (2023). "Are
  Emergent Abilities of Large Language Models a Mirage?" NeurIPS 2023.
  arXiv 2304.15004. https://arxiv.org/abs/2304.15004
- **Used for**: argument that some apparent emergence is metric artifact
  ("over 92% of emergent abilities appear under one of two metrics:
  Multiple Choice Grade and Exact String Match"). Source: web search
  2026-04-25 with verbatim quote in the search-result summary.
- **Note on usage**: This paper *cuts both ways* in the skeptic frame.
  It supports the paper's coarse-statistics view by deflating some
  emergence claims, but does not eliminate genuine grokking-style phase
  transitions or induction-head circuit formation.

### Wei et al. / Olsson et al. (Emergent abilities + induction heads)

- **Wei et al. 2022**: "Emergent Abilities of Large Language Models."
  TMLR, arXiv 2206.07682. Not directly fetched in this lane; cited as the
  canonical statement of the emergence-is-real position.
- **Olsson et al. 2022**: "In-context Learning and Induction Heads."
  Anthropic, arXiv 2209.11895. **CITED IN THE SYNTHESIS PAPER** (Lane A
  canonical-summary §3.1).

### LeCun, Yann (Engineering response)

- **Source**: LeCun, Y. (2017-12). Public Facebook post responding to
  Rahimi NeurIPS 2017 talk. Mirror:
  https://www2.isye.gatech.edu/~tzhao80/Yann_Response.pdf
- **Used for**: The "scaling-pragmatist" / engineering-is-fine framing
  representative voice. Quote characterized via secondary source
  (Synced); not directly fetched in this lane.

---

## Researchers cited but NOT quoted

The following researchers are named as representative voices for skeptic
positions but no specific quote is attributed to them in this lane's output:

- **Tishby, Naftali** — IB framework precursor; mentioned in passing in
  `strongest-objections.md` §O1-Steel as part of the multi-decade theory
  effort. Not quoted. (His IB work is cited *in the synthesis paper* via
  Shwartz-Ziv & Tishby 2017 in §3.)
- **Saphra, Naomi** — paper itself cites Saphra 2022 in §3.1 ("Echoing
  Saphra [2022]"). Lane D mentions Saphra as a representative voice for
  data-centric framing but does not quote.
- **Aschenbrenner, Leopold** — named as representative for the
  "automated AI researcher" framing in `strongest-objections.md` §O5-Steel.
  No verbatim quote attributed.
- **Apollo Research, METR, Anthropic RSP team** — named collectively as
  representative voices for the safety-evaluations community.
  No verbatim quote attributed. Anthropic's responsible-scaling-policies
  framing is referenced as a public position; specific document not
  fetched in this lane.
- **Hoogland, Jesse** — named in the synthesis paper's acknowledgements
  and cited in §3 / §3.1. Lane D references devinterp without independent
  quote.

---

## Anti-fabrication self-audit

Per `AGENTS.md` Section "Anti-fabrication protocol":

- [x] Every quoted claim from the synthesis paper has a §-and-LR
      reference into `paper/2604.21691v1.txt` (entries 1-13 above).
- [x] Every external author attribution matches a real, public source
      (Sutton, Rahimi, Watanabe, Yang & Hu, Besiroglu, Schaeffer, Wei,
      Olsson, LeCun).
- [x] No round numbers >10x any cited primary value. (Numeric claim:
      Besiroglu α/β SE ≈ 0.04 — used as ~0.04 in lane output, not
      inflated. The brief's "±0.5" framing was *not* propagated; lane
      output uses the actual ~0.04 SE.)
- [x] No researcher attributed work they did not do. Watanabe is
      attributed only the SLT framework he authored; Sutton only the
      Bitter Lesson essay he authored; etc.
- [x] `[VERIFICATION CAVEAT]` tags applied where retrieval was via
      search snippet rather than direct fetch (Sutton verbatim quote;
      Besiroglu numeric SE; Rahimi verbatim).
- [x] No fabricated skeptic position. Every skeptic stance cited
      corresponds to a published artifact (essay, paper, NeurIPS talk,
      Facebook post).
- [x] Strongest-form steel-manning, not strawmanning. The §4 paper
      responses are quoted in their actual form, not in a weakened form
      that would make them easier to refute.

## Known limitations

1. The Sutton verbatim and the Besiroglu standard-error numerics were
   retrieved via search snippets, not direct PDF fetches. Both are
   marked with verification caveats. A future verification pass should
   re-fetch directly.
2. The full Rahimi 2017 transcript was not retrieved; quotes are via
   secondary summary. Direct YouTube transcript or NeurIPS 2017
   proceedings would tighten this.
3. The brief's prompt mentioned "scaling-law exponents vary by ±0.5
   across labs/seeds" — this lane corrected that to the actually-cited
   ±0.04 SE from Besiroglu et al. 2024. The ±0.5 figure could not be
   sourced; treating it as *not in evidence* and using actual replication
   data instead.
4. No direct interview or primary statement was sought from any of the
   acknowledgement-list authors of the synthesis paper itself. Their
   inclusion in the acknowledgements does not imply endorsement of every
   claim, and this lane does not represent any of them as skeptics.
