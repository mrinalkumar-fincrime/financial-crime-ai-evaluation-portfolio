# Fraud Detection & Transaction Risk Scoring

A self-directed Python evaluation project that assigns explainable risk scores to synthetic payment transactions.

## Features
- Configurable risk rules for unusually high amounts, rapid transaction velocity, new-device usage, and cross-border activity.
- Deterministic score calculation with a capped 0–100 score.
- Human-readable reasons for each triggered rule.
- Input validation and automated tests.
- Synthetic data only.

## Run locally
```bash
python -m pip install -e ".[dev]"
pytest -v
python -m fraud_risk
```

## Important limitations
This is an educational rules-based example, not a production fraud model. It does not learn from data, estimate a probability of fraud, or make an adverse decision. Scores are illustrative prioritization signals and require investigation and calibration on appropriate, representative data.
