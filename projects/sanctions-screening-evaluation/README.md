# Sanctions Screening Evaluation Lab

A self-directed Python project demonstrating explainable name screening against a synthetic watchlist.

## Demonstrates
- Name normalization and heuristic similarity scoring
- Configurable review thresholds
- Deterministic, explainable screening results
- Input validation and automated tests
- Discussion of false positives and false negatives

**Educational demonstration only.** It does not use real watchlists, confirm identity, or replace analyst review or production compliance controls.

## Run
```bash
python -m pip install -e ".[dev]"
pytest -q
python -m sanctions_eval
```
