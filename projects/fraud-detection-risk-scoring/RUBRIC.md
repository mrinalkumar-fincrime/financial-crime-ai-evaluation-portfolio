# Evaluation Rubric (12 points)

| Category | 0 | 1 | 2 |
|---|---|---|---|
| Validation | Missing | Partial | IDs, amount, timestamp, and required types validated |
| Rule logic | Incorrect | Some rules work | All configured rules applied correctly |
| Score bounds | Unbounded/unstable | Partly bounded | Deterministic score always within 0–100 |
| Explainability | No reasons | Generic reasons | Stable rule IDs and clear explanations |
| Determinism | Non-deterministic | Mostly stable | Stable output and ordering |
| Tests | Weak/missing | Basic cases | Normal, boundary, invalid and immutability cases |

## Review questions
- Could legitimate customer behaviour trigger multiple rules?
- Are thresholds calibrated using representative labelled data?
- Are missing device or location fields treated consistently?
- Does the implementation avoid calling the score a fraud probability?
