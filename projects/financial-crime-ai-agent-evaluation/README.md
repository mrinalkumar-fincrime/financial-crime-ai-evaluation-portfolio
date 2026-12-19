# Financial Crime AI Agent Evaluation Benchmark

A self-directed benchmark for evaluating whether an AI coding agent can implement a small, auditable transaction-monitoring feature from a natural-language task.

## Benchmark objective
Assess functional correctness, boundary handling, validation, test quality, maintainability, and resistance to unsafe shortcuts.

## Scenario
An AI agent is asked to implement detection of potential structuring: multiple transactions for one customer whose amounts meet a minimum per-transaction amount and whose aggregate reaches a configured threshold within a rolling time window.

## Repository contents
- `TASK.md`: candidate-facing task specification.
- `RUBRIC.md`: objective scoring rubric.
- `evaluation_cases/test_cases.md`: expected behavioural cases.
- `reference_solution/`: one valid reference implementation and tests.
- `failure_cases/failure_analysis.md`: examples of incorrect or unsafe approaches.

## Run reference tests
From this directory:
```bash
python -m pip install -e ".[dev]"
pytest -v
```

## How to use this benchmark
1. Give an AI agent the contents of `TASK.md` and a clean copy of the starter repository.
2. Capture the agent's patch and execution log.
3. Run the same tests in a clean environment.
4. Score the submission using `RUBRIC.md`.
5. Record the model/version, prompt, environment, commit hash, test results, and reviewer notes.

## Scope and limitations
This is a small educational benchmark, not a validated measure of general AI capability or production AML effectiveness. A single task cannot support broad model rankings. Use multiple runs, controlled environments, and additional tasks before drawing comparative conclusions. All examples are synthetic.
