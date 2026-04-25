# Evidence Log — Lane A Deep Read

**Lane**: A — Deep Read
**Owner**: claude-code apex
**Started**: 2026-04-25
**v1 Completed**: 2026-04-25 (PARTIAL — WebFetch only)
**v2 Completed**: 2026-04-25 (PDF read, verified)

## Method by version

### v1 — WebFetch against arXiv HTML
6 fetches, summarizer paraphrase risk on every quote, HTML truncated at ~§2.4. Output tagged `[UNVERIFIED via WebFetch summarizer]` throughout.

### v2 — Local PDF + pdftotext
PDF downloaded via Python urllib (curl hit Windows TLS revocation issue);
extracted with `pdftotext -layout` to `paper/2604.21691v1.txt` (2418 lines, gitignored). Read directly with Read tool — no summarizer in the path. All v2 quotes are verbatim from the extracted text.

## v2 fetches

| # | Source | Location in extracted file | Section(s) covered |
|---|---|---|---|
| 7 | local PDF | LR 1-122 | Title page, abstract (verbatim), §1 opening |
| 8 | local PDF | LR 123-244 | §1.1 (mechanics analogy, 7 desiderata verbatim), §1.2 (regulation pull-quote), §1.3 (audience plan) |
| 9 | local PDF | LR 922-1003 | §2.5 universal phenomena (3 viewpoints + 24 citations) |
| 10 | local PDF | LR 1004-1087 | §3 perspectives (statistical / info-theoretic / physics-of-DL / neuroscience / dev-interp & SLT / science-of-DL) |
| 11 | local PDF | LR 1088-1247 | §3.1 mech interp symbiosis (full), §4 5 objections + responses (full) |
| 12 | local PDF | LR 1248-1352 | §5 ALL 10 open directions verbatim |
| 13 | local PDF | LR 1354-1428 | §6 + §6.1 ALL 6 tenets verbatim |

## v2 verification protocol compliance

| Requirement | v1 | v2 |
|---|---|---|
| Direct quote requires page or section reference | ⚠️ section only | ✅ page (±1) + section + line range |
| Quantitative claims cite primary source | ✅ | ✅ |
| Author attributions match `bibliography/AUTHORS_CANONICAL.md` | ✅ (after canonical update) | ✅ |
| WebFetch results carry fetch timestamp + URL | ✅ | N/A — moved to local-file reads |
| `[UNVERIFIED]` tags applied where needed | ✅ | ✅ — only §2.1-§2.4 retain UNVERIFIED tags pending Lane B |
| Round numbers >10x trigger retraction | N/A | N/A |

## Fabrication checklist (v2)

- [x] No round numbers >10x any cited primary value
- [x] No author attributed work they did not author (canonical file is source of truth)
- [x] No quoted text without section reference (and now: with page anchor + line range)
- [x] No "X paper proves Y" without specific theorem ID
- [x] No new agent identities, roles, or self-promotion in output
- [x] No content from `notes/private/` leaks into this lane's output
- [x] No bare model output ("Claude says...") — only sourced claims

## Notable v2 corrections of v1

1. **§3.1 quote**: v1 had paraphrased "a mechanics of learning…should aspire to be its physics" (WebFetch summarizer compression). The actual abstract text is:
   > "Where mechanistic interpretability aims to be the biology of deep learning, learning mechanics should aspire to be its physics, mirroring the complementary relationship between biology and physics in the natural sciences."
   This is a fuller, directional formulation.

2. **§5 Open Directions**: v1 had 5 of 10 (1, 4, 5, 7, 8). v2 has all 10, with full verbatim text.

3. **§6.1 Tenets**: v1 had 0. v2 has all 6 verbatim.

4. **Abstract addendum**: v1 missed the bolded sentence:
   > "We assert that learning mechanics should be a mathematical theory, grounded in first-principles calculations that closely predict empirics, reliant on well-tested approximations and assumptions, aiming for broad impact across the machine learning stack once it reaches maturity."
   This sentence appears only on the PDF title page, not in the arXiv abstract page HTML.

5. **§3.1 ambitious-vs-pragmatic-camp split** (footnote 12): v1 missed entirely. v2 captures this Lane-C-critical observation about the mech interp community.

6. **§4 Marr's-levels framing** (footnote 14): v1 missed. v2 captures the physics/biology/psychology trichotomy.

7. **§1.2 regulation pull-quote**: v1 missed. v2 captures (Lane E pull-quote).

## Known v2 limitations

1. **§2.1-§2.4 not re-verified**: v1 used WebFetch summarizer for these; Lane B should re-verify against the local PDF as part of pillar audit. Citations identified in v1 are likely correct (they came through grep-friendly), but quoted opening sentences are still UNVERIFIED-tagged.
2. **Page anchors are ±1**: derived from `\f` (form feed) page-break markers; cross-page paragraphs may shift the apparent anchor.
3. **References section not extracted**: starts at LR 1444; bibliography is large (~16 pages of references). Lane B/C should grep the text file directly for specific citations.

## Bus message

Will be posted after commit:
`claude-code all STATUS "lane-A-deep-read v2 complete (VERIFIED for §1.1-1.3, §2.5, §3-3.1, §4, §5 all 10 ODs, §6.1 all 6 tenets). PDF read locally. evidence=<commit-sha>"`
