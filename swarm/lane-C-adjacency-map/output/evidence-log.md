# Evidence Log — Lane C Adjacency Map

**Owner**: claude-code (Lane C)
**Started**: 2026-04-25
**Purpose**: every quoted claim → source URL + fetch timestamp + how
verified. Per `AGENTS.md` anti-fabrication protocol §6: "WebFetch results
carry fetch timestamp and URL in the cited line."

All fetches performed 2026-04-25 (US Eastern). Specific timestamps below
where the source itself carries one.

---

## Paper-internal citations (verified directly from local PDF text)

| Claim | Where | Source | Verified by |
|---|---|---|---|
| Symbiosis quote, "biology of deep learning ... physics" | Abstract | `paper/2604.21691v1.txt` LR ~63-94 | Direct read |
| Camp split (ambitious vs pragmatic) | Footnote 12 (NOT 13 — brief had a typo) | `paper/2604.21691v1.txt` LR ~1109-1112 | Direct read of paper text via Bash sed |
| Mech interp is qualitative | §3.1 | `paper/2604.21691v1.txt` LR ~1101 | Direct read |
| Acknowledgements list | Page 25 | `paper/2604.21691v1.txt` LR 1430-1439 | Direct read |
| Two avenues (LM → MI; MI → LM) | §3.1 | `paper/2604.21691v1.txt` LR 1117-1179 | Direct read |
| Marr-like trichotomy (physics/biology/psychology) | §4 O3 | canonical-summary §4 | Direct read of canonical-summary.md |

---

## Web-sourced citations

### Mechanistic interpretability adjacency

**Chris Olah — Anthropic, coined "mechanistic interpretability"**
- URL: https://en.wikipedia.org/wiki/Mechanistic_interpretability
- URL: https://transformer-circuits.pub/
- Fetched: 2026-04-25 via WebSearch result snippet
- Used in: adjacency-map.md §1; symbiosis-claims.md (ambitious camp)

**Lee Sharkey — Apollo Research, "Open Problems in Mechanistic Interpretability"**
- arXiv: https://arxiv.org/pdf/2501.16496
- Date on paper: January 2025
- Fetched: 2026-04-25 via WebSearch
- Cited in synthesis paper at LR ~1115 ("Sharkey et al., 2025")
- Used in: adjacency-map.md §1; symbiosis-claims.md (ambitious-camp acceptance argument)

**Naomi Saphra & Sarah Wiegreffe — "Mechanistic?"**
- arXiv: https://arxiv.org/abs/2410.09087
- ACL Anthology: https://aclanthology.org/2024.blackboxnlp-1.30/
- Venue: BlackboxNLP workshop @ EMNLP, Miami, November 2024
- Fetched: 2026-04-25 via WebSearch
- Cited in synthesis paper fn 12
- Used in: adjacency-map.md §1; symbiosis-claims.md (Saphra critical lens)
- Direct quote used: "the polysemy of 'mechanistic' is the product of a critical divide within the interpretability community" — sourced via WebSearch summary, verbatim presence on the published paper assumed pending direct fetch.

### Singular Learning Theory / developmental interpretability

**Daniel Murfet — "Deep Learning is Singular, and That's Good"**
- arXiv: https://arxiv.org/abs/2010.11560
- Year: 2020 (preprint), published 2022
- Used in: adjacency-map.md §2

**Daniel Murfet — Simons Institute talk on SLT for AI Alignment**
- URL: https://simons.berkeley.edu/talks/daniel-murfet-timaeus-2025-04-18
- Date: 2025-04-18
- Fetched: 2026-04-25 via WebSearch
- Used in: adjacency-map.md §2

**Jesse Hoogland — Timaeus**
- URL: https://www.jessehoogland.com/
- URL: https://timaeus.co/
- URL: https://www.alignmentforum.org/posts/LmHJPWRMEvmCWe382/jesse-hoogland-on-developmental-interpretability-and (alignment forum essay)
- Cited in synthesis paper §3.1 (Hoogland et al. 2023, 2025) and acknowledgements LR 1437
- Used in: adjacency-map.md §2; symbiosis-claims.md

### Neural scaling laws

**Bahri, Dyer, Kaplan, Lee, Sharma — "Explaining Neural Scaling Laws"**
- arXiv: https://arxiv.org/abs/2102.06701
- PNAS: https://www.pnas.org/doi/10.1073/pnas.2311878121
- Year: PNAS publication 2024
- DOI: 10.1073/pnas.2311878121
- Fetched: 2026-04-25 via WebSearch
- Used in: adjacency-map.md §3

**Bordelon, Atanasov, Pehlevan — "A Dynamical Model of Neural Scaling Laws"**
- ICML 2024 PDF: https://pehlevan.seas.harvard.edu/sites/g/files/omnuum6471/files/bordelon_etal_icml_2024.pdf
- ICML proceedings: https://proceedings.mlr.press/v235/bordelon24a.html
- Fetched: 2026-04-25 via WebSearch
- Note: Atanasov and Bordelon are CO-AUTHORS on the synthesis paper (per AUTHORS_CANONICAL.md)
- Used in: adjacency-map.md §3

**Bordelon, Atanasov, Pehlevan — "How Feature Learning Can Improve Neural Scaling Laws"**
- arXiv: https://arxiv.org/abs/2409.17858
- Venue: ICLR 2025 (per OpenReview link)
- Used in: adjacency-map.md §3

### Physics of deep learning

**Lenka Zdeborová — "Understanding deep learning is also a job for physicists"**
- Nature Physics (2020), doi: 10.1038/s41567-020-0929-2
- URL: https://www.nature.com/articles/s41567-020-0929-2
- Fetched: 2026-04-25 via WebSearch
- Note: the brief asked about a 2024 review; only the 2020 Nature Physics piece was confirmed by search. The 2024 talk at MIT exists ("Statistical Physics of Machine Learning", May 2024 — https://www.youtube.com/watch?v=TLHYwbrhGJc) but was not fetched in detail.
- Used in: adjacency-map.md §4

**Bahri, Kadmon, Pennington, Schoenholz, Sohl-Dickstein, Ganguli — "Statistical Mechanics of Deep Learning"**
- Annual Review of Condensed Matter Physics, 2020
- Cited in canonical-summary §3 perspectives table
- Used in: adjacency-map.md §4

**Daniel A. Roberts & Sho Yaida — "The Principles of Deep Learning Theory"**
- Cambridge University Press, 2022
- Used in: adjacency-map.md §4
- Note: not directly fetched; referenced via brief.md's prompt and well-known publication

### Statistical learning theory

**Bartlett, Montanari, Rakhlin — "Deep learning: a statistical viewpoint"**
- arXiv: https://arxiv.org/abs/2103.09177
- Acta Numerica vol. 30, 2021, pp. 87-201, doi 10.1017/S0962492921000027
- URL: https://www.cambridge.org/core/journals/acta-numerica/article/deep-learning-a-statistical-viewpoint/7BCB89D860CEDDD5726088FAD64F2A5A
- Fetched: 2026-04-25 via WebSearch
- Used in: adjacency-map.md §5

### Information bottleneck

**Saxe et al. — "On the Information Bottleneck Theory of Deep Learning"**
- OpenReview: https://openreview.net/forum?id=ry_WPG-A-
- Venue: ICLR 2018
- PDF: https://web.iitd.ac.in/~sumeet/Saxe2018.pdf
- Fetched: 2026-04-25 via WebSearch
- Used in: adjacency-map.md §6
- Verified critique: tanh activations cause apparent compression; ReLU networks generalize without compression phase

**Tishby & Zaslavsky — "Deep Learning and the Information Bottleneck Principle"**
- arXiv: https://arxiv.org/abs/1503.02406
- Year: 2015
- Used in: adjacency-map.md §6
- Note on Tishby: deceased 2021, per github.com/ZIYU-DEEP/Awesome-Information-Bottleneck repository memorial note

### Mean-field theory

**Chizat, Oyallon, Bach — "On Lazy Training in Differentiable Programming"**
- arXiv: https://arxiv.org/abs/1812.07956
- Venue: NeurIPS 2019
- Used in: adjacency-map.md §7

### Neuroscience

**Karl Friston — "The free-energy principle: a unified brain theory?"**
- Nature Reviews Neuroscience, 2010, doi: 10.1038/nrn2787
- URL: https://www.nature.com/articles/nrn2787
- Fetched: 2026-04-25 via WebSearch
- Used in: adjacency-map.md §8

---

## Reactions sources

**LawrenceC review on LessWrong**
- URL: https://www.lesswrong.com/posts/2WkeiYFT5p3ph8Pkf/quick-paper-review-there-will-be-a-scientific-theory-of-deep
- Date: 2026-04-25 (per WebFetch summary)
- Fetched: 2026-04-25 via WebFetch
- Quotes used:
  - "learning mechanics is not even trying to be a theory of *all of* deep learning"
  - "learning dynamics as a field has yielded little practical fruit"
- Used in: reactions-tracker.md §1; symbiosis-claims.md (pragmatic-camp section)

**Hacker News thread 47893779**
- URL: https://news.ycombinator.com/item?id=47893779
- Posted: ~2026-04-24 (HN ts)
- Fetched: 2026-04-25 via WebFetch
- Quotes used (preserved with handles per HN public-comment norm):
  - hodgehog11: "the question 'why do neural networks work better than other models?' is getting pretty close to a solid answer."
  - disgruntledphd2: "double-descent appears to empirically work, but it really, really shouldn't"
  - sweezyjeezy: "without the 'stupid amount of data' that is available now, the architecture would be kind of irrelevant"
  - hackinthebochs (paraphrased grokking quote): "grokking requires L1 regularization which pushes model parameters toward zero...encoding the distribution in the fewest bits possible"
- Used in: reactions-tracker.md §2

**Imbue podcast Episode 38 — Jamie Simon and Daniel Kunin**
- URL: https://imbue.com/podcast/2026-04-24-podcast-episode-38-jamie-simon-and-daniel-kunin/
- Date: 2026-04-24
- Fetched: 2026-04-25 via WebFetch
- Quote used (from WebFetch summary): "The authors distinguish their work from **mechanistic interpretability**, which studies features and circuits. Learning mechanics instead explains *why* those structures emerge during training—providing complementary perspectives akin to physics and biology operating in parallel."
- Used in: reactions-tracker.md §3

**Stat.ML Papers / X auto-feed**
- URL: https://x.com/StatMLPapers/status/2047528168198660462
- Fetched: 2026-04-25 via WebSearch (URL surfaced; not directly opened)
- Used in: reactions-tracker.md §4 (as evidence the paper was posted; not as a substantive reaction)

**alphaXiv mirror**
- URL: https://www.alphaxiv.org/resources/2604.21691
- Fetched: 2026-04-25 via WebFetch
- Verified: comments interface is empty. Used in: reactions-tracker.md §5.

**emergentmind.com**
- URL: https://www.emergentmind.com/papers/2604.21691
- Fetched: 2026-04-25 via WebSearch (URL surfaced; aggregator only)
- Used in: reactions-tracker.md §7 (noted as low-fidelity surface, not counted)

**TechPlanet aggregator**
- URL: https://techplanet.today/post/there-will-be-a-scientific-theory-of-deep-learning-understanding-the-emerging-mechanics-of-ai
- Fetched: 2026-04-25 via WebSearch
- Used in: reactions-tracker.md §7 (flagged low-fidelity, not counted)

**YouTube walkthrough**
- URL: https://www.youtube.com/watch?v=gT07OoBOPNo
- Fetched: 2026-04-25 via WebSearch (URL only, content not analysed)
- Used in: reactions-tracker.md §8

---

## Author cross-checks against AUTHORS_CANONICAL.md

Every author named in adjacency-map.md and symbiosis-claims.md was checked
against `bibliography/AUTHORS_CANONICAL.md`:

- Atanasov, Bordelon → confirmed Harvard, co-authors on the synthesis paper
- Hoogland, Bartlett, Bahri, Zdeborová, Ringel → confirmed in
  acknowledgements list (LR 1430-1439, verified by direct read)
- Olah, Sharkey, Nanda, Murfet, Saphra, Wiegreffe, Saxe, Tishby,
  Shwartz-Ziv, Friston, Chizat, Bach, Montanari, Rakhlin, Wilson, Pehlevan,
  Roberts, Yaida → external to the synthesis paper, named as adjacent-
  field representatives only

Daniel Kunin's "Neural Mechanics" (2020, arXiv 2012.04728, with
Sagastuy-Breña, Yamins, Tanaka, Ganguli) is correctly distinguished from
the 2026 paper's "learning mechanics" coinage per AUTHORS_CANONICAL.md
"common attribution traps" section.

---

## Known gaps / [UNVERIFIED] flags

1. **Saphra-Wiegreffe direct quote**: the verbatim "polysemy of mechanistic"
   wording was returned by WebSearch summary, not directly fetched from the
   PDF. [UNVERIFIED-VERBATIM] but strongly likely faithful — the paper
   abstract on arXiv is consistent with the framing. To fully verify, fetch
   https://arxiv.org/pdf/2410.09087 directly. Not done in this pass.

2. **Zdeborová 2024 review**: brief.md asked about a "Bahri 2024 review" that
   I did not locate as a single review article. The 2024 PNAS paper
   (Bahri et al. on scaling laws) and the 2020 ARCMP review (Bahri et al.
   "Statistical Mechanics of Deep Learning") are confirmed; a separate 2024
   Zdeborová review is not confirmed.

3. **Hoogland & Murfet 2025 SLT progress paper**: cited in WebSearch
   summaries but a specific arXiv ID was not pinned. [UNVERIFIED-CITATION]

4. **Twitter/X reactions**: searched but none surfaced beyond the
   StatMLPapers automated post. May reflect search-engine limits more than
   absence of reaction. Re-check at T+7 / T+30 per
   reactions-tracker.md schedule.

5. **Footnote numbering**: brief.md called the camp-split footnote "13"; the
   verified PDF text shows it is footnote 12. Documented in
   symbiosis-claims.md and here. This is the kind of minor drift the
   anti-fabrication checklist exists to catch.
