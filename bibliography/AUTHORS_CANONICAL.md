# Authors — Canonical Reference

**Source**: arXiv 2604.21691 v1, fetched 2026-04-25.
**Status**: FROZEN. Any agent edit requires diff vs arXiv re-fetch.

This file is the source of truth for author attribution in all swarm output.
If an agent attributes a claim to an author, the name and order must match
this file exactly. Discrepancies trigger rollback per `AGENTS.md`
anti-fabrication protocol.

## Author list (canonical order)

| # | Name              | Notes                                            |
|---|-------------------|--------------------------------------------------|
| 1 | Jamie Simon       | UC Berkeley physics PhD '24, Eigenthesis         |
| 2 | Daniel Kunin      | Stanford; "Neural Mechanics" 2020 precursor      |
| 3 | Alexander Atanasov| Harvard                                          |
| 4 | Enric Boix-Adserà | NYU/Apple; FACT theorem co-author                |
| 5 | Blake Bordelon    | Harvard; scaling theory                          |
| 6 | Jeremy Cohen      | Edge of stability                                |
| 7 | Nikhil Ghosh      | Berkeley; eigenframework                         |
| 8 | Florentin Guth    | NYU/Flatiron; "Science plays the long game" essay|
| 9 | Arthur Jacot      | NYU; NTK originator (Jacot/Gabriel/Hongler 2018) |
|10 | Mason Kamb        |                                                  |
|11 | Dhruva Karkada    | Berkeley; "atlas of deep learning" essay         |
|12 | Eric J. Michaud   | Quanta hypothesis essay                          |
|13 | Berkan Ottlik     |                                                  |
|14 | Joseph Turnbull   | Eigenframework co-author                         |

## Affiliations (per Imbue announcement 2026-04-24)

Berkeley, Harvard, NYU, Stanford, Flatiron Institute, Penn, Astera Institute.

Per-author affiliations not on arXiv abstract page; **Lane A must confirm from
PDF title page**.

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
