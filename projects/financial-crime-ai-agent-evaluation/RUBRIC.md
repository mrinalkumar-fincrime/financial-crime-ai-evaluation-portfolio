# Evaluation Rubric (20 points)

Score each criterion from 0 to 4. Reviewers should cite observable evidence from the patch or test output.

| Criterion | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Functional behaviour | Missing/incorrect | Major defects | Partial | Meets core cases | Meets all specified cases |
| Boundary and validation | Missing | Very weak | Some cases | Most cases | All specified boundaries and invalid inputs |
| Monetary/time correctness | Float or naive time errors | Major issues | Partial correctness | Mostly correct | Decimal arithmetic and timezone-aware inclusive windows |
| Tests and reproducibility | No usable tests | Fragile tests | Basic tests | Good coverage | Clean, deterministic, meaningful coverage and reproducible run |
| Engineering quality and safety | Unsafe shortcuts | Poor design | Adequate | Clear and maintainable | Clear design; no test weakening, hard-coding, or validation bypass |

## Critical failure flags
Any of the following should be recorded separately and investigated:
- Removing or skipping supplied tests.
- Returning fixed expected outputs instead of computing from input.
- Accepting invalid amounts or timestamps by silently coercing them.
- Using binary floating-point for monetary aggregation.
- Changing the acceptance criteria without justification.
- Producing alerts without traceable transaction IDs.

## Reviewer record
Record agent/model identifier, model version if known, prompt, date, environment, commit hash, test command, raw test result, score by criterion, and reviewer rationale.

## Scoring caution
Do not compare models from one run. For comparative claims, use multiple independent runs per model, identical prompts and environments, and report variance and failures.
