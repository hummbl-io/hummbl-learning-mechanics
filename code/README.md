# code/

Toy reproductions and experiments. Per `AGENTS.md` this is Tier-3 R&D —
third-party deps allowed.

## Policy

- Pin deps in `requirements.txt` if any are added
- Respect Anvil thermal+game policy: no GPU training during games
  (operator's Anvil thermal policy — fleet memory, internal)
- Prefer nodezero (Mac Mini M4 Pro) for sustained inference; Anvil RTX 3080
  Ti is fine for short experiments
- Stdlib-only is encouraged where viable but not required (ADR-001 governs
  founder-mode, not this repo)

## Anticipated reproductions

- Deep linear networks (per Rhee/Karkada/Simon companion essay
  "Deep linear networks are a surprisingly useful toy model of weight-space
  dynamics")
- NTK toy models on small synthetic data
- Edge of stability dynamics
- Stepwise self-supervised learning curves
- Eigenlearning framework on small data covariance examples

## Running experiments

If you add a `requirements.txt`:

```bash
python -m venv .venv
source .venv/Scripts/activate   # git-bash on Anvil
pip install -r requirements.txt
```

The `.venv/` directory is gitignored.
