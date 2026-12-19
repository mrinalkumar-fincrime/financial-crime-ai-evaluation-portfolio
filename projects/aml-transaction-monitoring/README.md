# AML Transaction Monitoring Evaluation Lab

A reproducible Python benchmark prototype for three illustrative alert scenarios:
1. Individual transaction at or above a configurable high-value threshold.
2. Potential structuring: same-customer qualifying transactions within an inclusive rolling time window, meeting both count and aggregate thresholds.
3. Cross-border transaction touching a configured illustrative higher-risk jurisdiction.

Alerts include rule ID, customer ID, transaction references and rationale. An alert is a review lead, not proof of criminal conduct. Jurisdiction codes and thresholds are fictional demonstration configuration, not legal guidance.

## Run
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest -q
python -m fincrime_eval
```

The project includes `TASK.md`, `RUBRIC.md`, `tests/`, `reference_solution/`, `alternative_solution/` and `failure_cases/`.

Limitations: no real-time streaming, real sanctions list, production risk scoring, currency conversion, SAR filing or regulatory reporting. No real customer data is included.
