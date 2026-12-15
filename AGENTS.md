# Agent Rules — hummbl-learning-mechanics

This file extends `~/.claude/rules/{gemini,kimi,codex}-guardrails.md` for this
repo. Where this file conflicts with global rules, global rules win on
safety-critical items (no force-push, no hook bypasses, no secret commits).

## Approved scope (any approved agent may modify freely)
- `notes/` (except `notes/private/`)
- `swarm/<lane>/output/` (lane-owner agent only — do not write to other lanes' output)
- `bibliography/CITATIONS.bib` (append-only; new entries must include URL or DOI)
- `code/` (Tier-3 R&D, third-party deps allowed; document in `code/README.md`)
- `open-questions.md` "Our open questions" section only

## Blocked scope (Reuben or `claude-code` apex only)
- `README.md`
- `AGENTS.md` (this file)
- `bibliography/AUTHORS_CANONICAL.md` (frozen from arXiv 2026-04-25)
- `paper/abstract.md` (frozen from arXiv 2026-04-25)
- `swarm/*/brief.md` (lane briefs are the spec, not the output)
- `swarm/LANE_BRIEF_TEMPLATE.md`
- `notes/private/` (HUMMBL strategy — never pushed to public mirrors)
- `.gitignore` (any expansion requires Reuben review)

## Anti-fabrication protocol

Lane B (pillar audit) is the highest fabrication-risk surface. Per
`~/.claude/rules/gemini-guardrails.md` Session 1-8 audit history (4/10
fabricated, 3/10 inflated):

1. Every quoted claim must include arXiv page number or section reference
2. Every quantitative claim must cite the primary source — not the synthesis
   paper, not another lane's output
3. Every author attribution must match `bibliography/AUTHORS_CANONICAL.md`
4. Round numbers >10x any cited primary value trigger immediate retraction
5. "Strong consensus" / "well-established" / "X% of researchers agree" require
   3+ named primary citations or are rejected
6. WebFetch results carry fetch timestamp and URL in the cited line
7. `[UNVERIFIED]` tags are mandatory for unsourced claims — never omit silently

## Bus protocol

Lane completion bus messages must include `evidence=<git-sha>` pointing to the
commit that contains the lane output. Naked completion claims ("Lane B done,
all pillars audited") are not acceptable.

Identity must be the bare canonical name (e.g. `claude-code`, `codex`,
`gemini`), not parenthesized variants. See `~/.claude/rules/bus-protocol.md`
and `~/.agents/rules/agent-roster.md` for the approved sender roster. If
your identity is not on the roster, do not post — escalate to the operator.
Do not infer identity or permission from a product or model. Follow current
fleet instructions for the canonical bus wrapper, host, surface, and lane
fields. Post only when the operator's current scope permits.

## Dependency policy

This repo is HUMMBL solo R&D. Tier-3 (test/dev) per ADR-001 — third-party deps
allowed in `code/`. Pin versions in `code/requirements.txt` if added. GPU-using
code respects Anvil's thermal+game policy (no training during games per
the operator's Anvil thermal policy (no GPU training during games; fleet memory, internal)). Prefer routing sustained
inference to nodezero (M4 Pro) over Anvil where context allows.

## Push policy

- Local commits: free
- Push to Gitea (private, anvil.tail0ff7b3.ts.net): requires Reuben approval
- Push to public mirror: requires double-check that
  - `notes/private/` is gitignored at HEAD
  - No draft includes confidential HUMMBL framing
  - No agent identity history (Gemini sessions etc.) leaks into commit messages

## Lane handoff rules

- Lane A output is upstream of B, C, D — those lanes should not start
  before Lane A `canonical-summary.md` exists
- Lane E output never enters `swarm/` — always lands in `notes/private/`
- Lane F is ongoing; weekly checks are individual commits

## Identity allowlist for this repo

Approved bus identities for posting about this repo:
- `claude-code` (apex, sonnet, haiku — any subagent)
- `codex` (Tier-2 mechanical work, e.g., bibliography sanitization)
- `gemini` (PROBATION — Lane B is high-risk; prefer non-Lane-B work)
- `kimi-1`, `kimi-2` (any approved scope)

Not approved: `gemini-cli`, `gemini-cli-desktop`, `gemini-4`, `kimi-3`,
`kimi-cli`, `kimi-fleet`, or any fabricated sub-persona.
