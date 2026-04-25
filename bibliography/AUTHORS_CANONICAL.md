# Authors — Canonical Reference

**Source**: arXiv 2604.21691 v1, fetched 2026-04-25.
**Status**: FROZEN as of 2026-04-25 update. Any agent edit requires diff vs arXiv re-fetch.

**Update history**:
- 2026-04-25 (initial): seeded from arXiv abstract + Imbue announcement (low-fidelity)
- 2026-04-25 (Lane A v1): corrected per-author affiliations from arXiv HTML title-page extraction. Imbue announcement had several errors. Changes called out below.

This file is the source of truth for author attribution in all swarm output.
If an agent attributes a claim to an author, the name and order must match
this file exactly. Discrepancies trigger rollback per `AGENTS.md`
anti-fabrication protocol.

## Author list (canonical order, with arXiv-confirmed affiliations)

| # | Name              | Affiliation (arXiv)                  | Notes                                          |
|---|-------------------|--------------------------------------|------------------------------------------------|
| 1 | Jamie Simon       | UC Berkeley **and Imbue**            | First author. Email: james.simon@berkeley.edu. Berkeley physics PhD '24, "Eigenthesis". "Jamie" is short for James. |
| 2 | Daniel Kunin      | UC Berkeley **(NOT Stanford)**       | Imbue announcement said Stanford — this was wrong. "Neural Mechanics" 2020 precursor (with Ganguli, Yamins, Tanaka, Sagastuy-Breña). |
| 3 | Alexander Atanasov| Harvard University                   |                                                |
| 4 | Enric Boix-Adserà | University of Pennsylvania **(NOT NYU/Apple)** | Imbue/prelim said NYU/Apple — corrected. FACT theorem co-author. |
| 5 | Blake Bordelon    | Harvard University                   | Scaling theory                                 |
| 6 | Jeremy Cohen      | Flatiron Institute **(specific affiliation; was just "edge of stability")** | Edge of stability (Cohen 2021a) |
| 7 | Nikhil Ghosh      | Flatiron Institute **(NOT Berkeley)**| Imbue/prelim implied Berkeley — corrected. Eigenframework co-author. |
| 8 | Florentin Guth    | NYU & Flatiron Institute             | "Science plays the long game" companion essay  |
| 9 | Arthur Jacot      | New York University                  | NTK originator (Jacot/Gabriel/Hongler 2018)    |
|10 | Mason Kamb        | Stanford University **(was unspecified)** |                                          |
|11 | Dhruva Karkada    | UC Berkeley                          | "Atlas of deep learning" companion essay       |
|12 | Eric J. Michaud   | Astera Institute                     | Quanta hypothesis (companion essay + own preprint) |
|13 | Berkan Ottlik     | University of Pennsylvania **(was unspecified)** |                                    |
|14 | Joseph Turnbull   | UC Berkeley **(was unspecified)**    | Eigenframework co-author                       |

## Affiliations (institutional summary)

- **UC Berkeley**: Simon, Kunin, Karkada, Turnbull (4)
- **Harvard**: Atanasov, Bordelon (2)
- **University of Pennsylvania**: Boix-Adserà, Ottlik (2)
- **Flatiron Institute**: Cohen, Ghosh, Guth (3, with Guth joint with NYU)
- **NYU**: Jacot, Guth (2, with Guth joint with Flatiron)
- **Stanford**: Kamb (1)
- **Astera Institute**: Michaud (1)
- **Imbue**: Simon (joint with Berkeley) (1)

**Note on Imbue announcement** (Kanjun Qiu / Josh Albrecht, 2026-04-24): listed
authors at "Berkeley, Harvard, NYU, Stanford, Flatiron, Penn, Astera." This
list of institutions was correct *as a set* — but the Imbue post left
per-author mapping unclear, and the prelim-brief inferences about specific
authors (Kunin → Stanford, Boix-Adserà → NYU/Apple, Ghosh → Berkeley) were
wrong. Always prefer the arXiv title page over secondary announcements.

## Common attribution traps to avoid

- **"Neural Mechanics" vs "learning mechanics"**: Daniel Kunin's 2020 paper is
  *Neural Mechanics: Symmetry and Broken Conservation Laws in Deep Learning
  Dynamics* (arXiv 2012.04728). This 2026 paper coins "**learning mechanics**"
  — a related but distinct term. Do not conflate.
- **"Jamie Simon" — NOT** "Jamie Imon", "James Simon", "J. Simons", or any
  other variant. The user's initial prompt had "Imon" → corrected to "Simon".
- **Quanta hypothesis**: Eric J. Michaud's quanta hypothesis predates this
  synthesis paper. Cite the original Michaud preprint for the hypothesis
  itself, not this 2026 paper.
- **NTK attribution**: Neural Tangent Kernel is Jacot, Gabriel, Hongler 2018,
  not just Jacot.
- **FACT theorem**: Boix-Adserà, Mallinar, Simon, Belkin 2026 (ICLR). Note
  Mallinar and Belkin are NOT co-authors on the 2026 synthesis paper.
- **Eigenframework**: Simon, Dickens, Karkada, DeWeese 2023 (TMLR). DeWeese is
  Simon's PhD advisor at Berkeley but is NOT a co-author on the 2026 paper.

## Verification command

If an agent suspects this file may be stale, re-fetch:

```
WebFetch https://arxiv.org/abs/2604.21691 "list authors in order"
```

Compare against this file. Any diff requires Reuben review before merge.
