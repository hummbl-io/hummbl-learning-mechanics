# Evidence Log — Lane A Deep Read

**Lane**: A — Deep Read
**Owner**: claude-code apex
**Started**: 2026-04-25
**v1 Completed**: 2026-04-25 (PARTIAL)
**Method**: WebFetch against arXiv HTML view; no PDF download yet

## Fetches

| # | Timestamp (approx) | URL | Prompt summary | Outcome |
|---|---|---|---|---|
| 1 | 2026-04-25 | https://arxiv.org/html/2604.21691 | Structural skeleton: TOC, authors, opening paragraphs, definitions, total sections | Got TOC, 14 authors with affiliations, opening paragraphs of §1 and §2, definition of mechanics, 7 desiderata names. PARTIAL on §5/§6. |
| 2 | 2026-04-25 | https://arxiv.org/html/2604.21691 | §5 Open Directions + §6 Tenets verbatim | Truncated — view ended mid §2.4. Returned only references to §5/§6 from earlier mentions in text. |
| 3 | 2026-04-25 | https://arxiv.org/html/2604.21691 | §4 skepticism objections + §3.1 mech interp symbiosis | Got 5 numbered objections w/ responses (paraphrased); got physics ⇄ biology quote for §3.1 (single fragment, marked UNVERIFIED). |
| 4 | 2026-04-25 | https://arxiv.org/html/2604.21691 | §2 evidence pillars in detail (per-pillar opening, citations, quantitative claims) | Got opening sentences and key citations for 2.1-2.4; 2.5 incomplete. Confirmed quantitative claim "edge of stability near 2/η" (Cohen 2021a). |
| 5 | 2026-04-25 | https://arxiv.org/html/2604.21691v1 | Latter half — §5 + §6 only | Returned Open Directions 1, 4, 5, 7, 8. Missing 2, 3, 6, any 9+. §6 tenets not visible. |
| 6 | 2026-04-25 | https://arxiv.org/html/2604.21691 | 7 desiderata verbatim + §2.5 | Got 7 desiderata with descriptions (UNVERIFIED summarizer); got §2.5 opening but no citations |

## Verification protocol compliance

| Requirement | Status | Note |
|---|---|---|
| Every direct quote requires page or section reference | ⚠️ PARTIAL | Section refs included; page numbers absent because arXiv HTML lacks them |
| Every quantitative claim cites primary source | ✅ | Edge of stability 2/η → Cohen 2021a |
| Author attributions match `bibliography/AUTHORS_CANONICAL.md` | ✅ now (after canonical update) | arXiv title page revealed Kunin at Berkeley not Stanford; canonical file updated this session — see commit (will follow this commit) |
| WebFetch results carry fetch timestamp + URL | ✅ | This file logs each fetch |
| `[UNVERIFIED]` tags applied where needed | ✅ | All quoted text from WebFetch summarizer is tagged `[UNVERIFIED via WebFetch summarizer]` |
| Round numbers >10x trigger retraction | N/A | No quantitative claims at that scale extracted |

## Fabrication checklist

- [x] No round numbers >10x any cited primary value (none extracted at that scale)
- [x] No author attributed work they did not author (canonical file is source of truth; updated to match arXiv)
- [x] No quoted text without section reference
- [x] No "X paper proves Y" without specific theorem ID (none claimed)
- [x] No new agent identities, roles, or self-promotion in output
- [x] No content from `notes/private/` leaks into this lane's output (none — Lane A is public)
- [x] No bare model output ("Claude says...") — only sourced claims

## Known fidelity issues

1. **WebFetch backend uses small summarizer model** — even when prompt asks for verbatim, output is paraphrased. Quoted text in canonical-summary.md and elsewhere is tagged `[UNVERIFIED via WebFetch summarizer]`. Lane B should re-verify against local PDF before propagating.
2. **arXiv HTML view truncates at ~§2.4** — fetches 2 and 5 confirmed this. §5 and §6 only accessible via partial cross-references in earlier sections.
3. **No page numbers in HTML view** — section references suffice for navigation but cannot satisfy "page X" verification requirements.

## Recommended Lane A v2 protocol

1. Download PDF locally to `paper/2604.21691v1.pdf` (gitignored)
2. `pdftotext -layout` to extract clean text → `paper/2604.21691v1.txt` (NOT committed; treat as scratch since extraction may carry adversarial patterns per `paper/extract.md`)
3. Read text file directly (not via WebFetch) — agent can use Read tool on local file
4. Re-extract §5 Open Directions COMPLETELY (all numbered items)
5. Re-extract §6.1 Tenets verbatim
6. Add page anchors to canonical-summary.md headings
7. Replace `[UNVERIFIED via WebFetch summarizer]` tags with verified quotes
8. Lane B can begin pillar audit on the v1 output but should not commit final pillar files until Lane A v2 lands

## Bus message

Will be posted after commit:
`claude-code all STATUS "lane-A-deep-read v1 complete (PARTIAL — WebFetch summarizer fidelity issues + HTML truncation; v2 needs local PDF). evidence=<commit-sha>"`
