# Lane C — Adjacency Map

**Owner**: unassigned (planned)
**Status**: pending — BLOCKED on Lane A
**Output dir**: `swarm/lane-C-adjacency-map/output/`
**Started**: —
**Completed**: —

## Goal

Map the relationship between learning mechanics and adjacent fields. The
paper claims symbiosis with mechanistic interpretability, complementarity
with statistical learning theory, and demarcation from information theory.
Verify these positionings by checking what the adjacent fields' own leading
voices have written.

## Adjacencies to map

- **Mechanistic interpretability**: Anthropic interpretability team (Olah,
  Cammarata, etc.), Apollo Research, sparse autoencoder camp
- **Singular Learning Theory (SLT)**: Watanabe (foundational), Murfet, Wei
- **Neural scaling laws**: Kaplan et al. 2020, Hoffmann et al. (Chinchilla)
  2022, recent scaling-law followups
- **Physics of Deep Learning**: Roberts & Yaida book, Bahri et al. 2020
  "Statistical Mechanics of Deep Learning"
- **Statistical learning theory**: VC, Rademacher, PAC-Bayes camp
- **Information bottleneck**: Tishby lineage, Saxe critiques
- **Mean-field theory of NN**: Chizat-Bach, Mei-Montanari-Nguyen

## Inputs

- `swarm/lane-A-deep-read/output/canonical-summary.md` (REQUIRED)
- `paper/abstract.md` (frozen)
- `bibliography/AUTHORS_CANONICAL.md` (frozen — required when attributing
  positions to learning-mechanics co-authors vs adjacent-field researchers)
- Public statements from each adjacent camp, especially post-2026-04-23
  reactions
- Imbue podcast and YouTube discussion (transcripts where available)

## Deliverables

- `output/adjacency-map.md` — one section per adjacency with positioning
- `output/reactions-tracker.md` — public reactions to the paper, dated
- `output/symbiosis-claims.md` — specifically: does mech interp camp accept
  the symbiosis framing the paper proposes?

## Source verification protocol

See template. Plus: when characterizing what an adjacent field "thinks", cite
named representative — never "the SLT camp believes X" without naming who.

## Specific traps

- Mech interp ≠ a single position. Anthropic-internal vs academic interp may
  differ.
- SLT has a strong "our framework already does this" stance — be careful to
  represent steel-manned, not as turf-protection
- Scaling laws ≠ unified theory; many labs have produced laws with different
  exponents
- "Physics of DL" is overloaded — Bahri's review vs Roberts/Yaida book vs
  this paper's "mechanics" framing are three distinct things

## Completion criteria

(template criteria, plus)

- [ ] Each adjacency section names ≥2 representative researchers
- [ ] Reactions tracker covers Twitter/X, blogs, OpenReview, Discord (high
      level only — no Discord quotes committed per privacy norms)
- [ ] Symbiosis claims explicitly checked against mech interp leaders'
      statements
