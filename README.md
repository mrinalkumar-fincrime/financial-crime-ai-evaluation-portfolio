# Mrinal Kumar | Financial Crime & AI Evaluation

Portfolio of self-directed demonstrations translating financial-crime domain knowledge into reproducible software evaluation tasks.

**Focus:** AML transaction monitoring, fraud investigations, KYC/CDD/EDD, sanctions-screening concepts, auditability, Python and AI-agent evaluation.

> All examples use synthetic data. These projects are educational demonstrations, not production compliance systems and not representations of confidential employer systems or prior professional software-development work.

## Featured project
[AML Transaction Monitoring Evaluation Lab](projects/aml-transaction-monitoring/README.md)

Includes a candidate task, evaluation objective, Python implementation, automated tests, rubric, alternative implementation plan and plausible failure cases.

## Run
```bash
cd projects/aml-transaction-monitoring
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest -q
python -m fincrime_eval
```

## About
Mrinal Kumar has financial-crime operations and investigation experience covering AML investigations, transaction monitoring, fraud/ATO, KYC, CDD/EDD and escalation workflows. Refer to the accompanying resume for employment details.

## Planned next steps
- Publish the project and pin it on GitHub.
- Add a sanctions name-matching task with synthetic data.
- Build a task against a selected public open-source repository.
- Add CI and make a small, genuine open-source contribution.
