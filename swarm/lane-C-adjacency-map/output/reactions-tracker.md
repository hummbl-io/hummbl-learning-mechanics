# Public Reactions Tracker — arXiv 2604.21691

**Owner**: claude-code (Lane C)
**Started**: 2026-04-25
**Coverage window**: paper announced 2026-04-23 (arXiv) and 2026-04-24
(Imbue podcast episode 38). All reactions surfaced through this tracker
postdate 2026-04-23. WebSearch fetched 2026-04-25.
**Privacy norm**: no Discord direct quotes (per `brief.md`). Aggregate
descriptions only.

For every reaction below: name (or handle if pseudonymous), platform, date,
URL. Verbatim quotes use blockquote. See `evidence-log.md` for fetch
timestamps.

---

## 1. LessWrong — formal review

**LawrenceC** — "Quick Paper Review: 'There Will Be a Scientific Theory of
Deep Learning'" — LessWrong, 2026-04-25.
URL: https://www.lesswrong.com/posts/2WkeiYFT5p3ph8Pkf/quick-paper-review-there-will-be-a-scientific-theory-of-deep

Stance: skeptical-but-engaged. Frames the paper as a *manifesto* rather than
neutral assessment.

Key extracted critiques (paraphrased from the WebFetch summary; verbatim
quotes preserved as blockquotes only when present in the summary):

1. On the physics/biology framing: "learning mechanics is not even trying to
   be a theory of *all of* deep learning" — i.e., it is more limited than
   ambitious mech interp's reverse-engineering target.

2. On practical impact:
   > "learning dynamics as a field has yielded little practical fruit"

   The reviewer notes hyperparameter scaling (μP — Yang & Hu 2021, the
   paper's canonical §2.4 citation) as a rare practical exception, but says
   it remains underutilized in real LLM development.

3. On SLT / developmental interp: mentioned among adjacent fields but not
   given substantive critique in this review.

**Lane C interpretation**: this is the most directly substantive public
reaction surfaced. It supports the synthesis paper's "we are a manifesto"
framing (the paper acknowledges this in §1.3 audience targeting) but pushes
back on the implied symbiosis-by-sufficiency: practical tools to come, not
yet delivered.

---

## 2. Hacker News thread

**Hacker News** — submission 47893779, posted ~2026-04-24/25.
URL: https://news.ycombinator.com/item?id=47893779

Top commenters and stances (handles preserved per HN public-comment norm):

- **hodgehog11** (~15h before fetch, so ~2026-04-24): substantive technical.
  > "the question 'why do neural networks work better than other models?' is
  > getting pretty close to a solid answer."

  Identifies implicit regularization through compression as the "secret
  sauce" and notes architecture design is "something of an art form" because
  loss landscapes depend on data. Mostly aligned with the paper's framing,
  with caveats.

- **disgruntledphd2** (~10 min before fetch, so 2026-04-25): finds the paper
  "well-written" but raises double-descent as a long-standing puzzle.
  > "double-descent appears to empirically work, but it really, really
  > shouldn't"

  The synthesis paper does discuss double-descent under the
  classical-statistical perspective (canonical §3) — this commenter wants
  more from that section.

- **mikelitoris** (~14h before fetch, so ~2026-04-24): fundamentally
  skeptical. Argues DL theory cannot match classical theories because (a)
  training data is "a hodgepodge of scraped internet data" with no coherent
  structure, and (b) understanding such large systems may require systems
  even larger to comprehend them.

- **sweezyjeezy**: emphasises data-centricity:
  > "without the 'stupid amount of data' that is available now, the
  > architecture would be kind of irrelevant"

  This rhymes with the paper's own §4 O4 ("we need a theory of data"), which
  the paper concedes ("we need both").

- **hackinthebochs**: technical contribution on grokking — points out it
  "requires L1 regularization which pushes model parameters toward zero...
  encoding the distribution in the fewest bits possible." The synthesis
  paper cites Nanda et al. 2023a on grokking but doesn't go deep into
  regularizer-specific mechanism.

**Lane C interpretation**: HN's reaction is **broadly positive but data-
sceptic**. The strongest pushback concentrates on whether a theory of *deep
learning* is the right level of abstraction vs a theory of *data structure*
(O4 in the paper).

---

## 3. Imbue podcast (Episode 38)

**Jamie Simon and Daniel Kunin on Imbue podcast** — 2026-04-24.
URL: https://imbue.com/podcast/2026-04-24-podcast-episode-38-jamie-simon-and-daniel-kunin/

This is **author-side promotion**, not an external reaction, but landed as
the rollout's anchor and is what most casual readers encountered first. Key
self-positioning extracted from WebFetch summary:

> "The authors distinguish their work from **mechanistic interpretability**,
> which studies features and circuits. Learning mechanics instead explains
> *why* those structures emerge during training—providing complementary
> perspectives akin to physics and biology operating in parallel."

Sets the symbiosis frame deliberately. Notable that the podcast emphasises
*distinction* as much as *symbiosis*.

---

## 4. Twitter / X — direct reactions

**Stat.ML Papers** (automated paper-feed account) — posted the abstract on X
on/around 2026-04-23.
URL: https://x.com/StatMLPapers/status/2047528168198660462

This is an automated re-post, not a reaction. **No substantive Twitter/X
reaction threads surfaced** via WebSearch on 2026-04-25. Possible reasons:
(a) X search is increasingly hostile to programmatic discovery, (b) the paper
is 2 days old at fetch time, (c) discussion may be happening in DMs / private
group chats.

**Status**: no reactions surfaced (date checked: 2026-04-25). Re-check at
T+7 days and T+30 days recommended.

---

## 5. OpenReview

The paper is on arXiv, not yet under formal venue review. **No OpenReview
discussion thread surfaced** as of 2026-04-25. The paper has an alphaXiv
mirror (https://www.alphaxiv.org/resources/2604.21691) which exposes a
"Comments" interface, but it is empty as of the 2026-04-25 fetch.

---

## 6. Discord

Per `brief.md` privacy norm: no direct quotes captured. **No specific Discord
discussion surfaced via WebSearch on 2026-04-25** that mentioned the paper.
This may reflect search-engine indexing limits more than absence — Discord
content is largely not indexed.

---

## 7. Blogs / Substack

**Sub-search "techplanet.today"** returned an aggregator post. URL:
https://techplanet.today/post/there-will-be-a-scientific-theory-of-deep-learning-understanding-the-emerging-mechanics-of-ai

This is a low-fidelity content-farm summary, not a domain-expert reaction.
Not counted as a substantive reaction.

**emergentmind.com** has a paper page (https://www.emergentmind.com/papers/2604.21691)
— also a paper-aggregator surface, not authored reaction.

**No expert blog reactions surfaced** as of 2026-04-25 from the usual
suspects (Andrew Ng's letter, Sebastian Raschka's substack, Lilian Weng,
Yannic Kilcher, Tim Dettmers, Andrej Karpathy, Sara Hooker, Cynthia Rudin).
This is consistent with the paper being 2 days old.

---

## 8. YouTube

**"There Will Be a Scientific Theory of Deep Learning"** — YouTube video,
URL: https://www.youtube.com/watch?v=gT07OoBOPNo

Likely a paper-walk-through. Not fetched in detail in this pass. Status:
present, content not analysed.

---

## Summary table

| Platform | Surface | Reaction count | Stance distribution |
|---|---|---|---|
| LessWrong | LawrenceC review | 1 | Skeptical-engaged |
| Hacker News | thread 47893779 | 5+ named comments | Mixed: positive-with-caveats / data-sceptic |
| Imbue podcast | author promo | n/a (author-side) | n/a |
| X / Twitter | StatMLPapers | 0 substantive | — |
| OpenReview | none | 0 | — |
| alphaXiv | empty | 0 | — |
| Discord | not indexed | unknown | — |
| Expert blogs | none surfaced | 0 | — |
| YouTube | walkthrough video | 0 (not analysed) | — |

---

## Open questions / re-check schedule

- **2026-05-02 (+7 days)**: re-run WebSearch for ML researcher Twitter/X
  posts; many ML academics post Friday/Monday after digesting.
- **2026-05-23 (+30 days)**: re-check for blog posts, podcast appearances,
  substack reactions. Watch especially for Anthropic / Apollo (mech interp
  camp), Timaeus / Hoogland / Murfet (SLT), and Andrew Saxe (statistical
  learning theory) responses, as these are most directly addressed by the
  paper.
- **OpenReview / NeurIPS workshop submission window**: if the paper is
  resubmitted to a venue, re-check for review threads.
