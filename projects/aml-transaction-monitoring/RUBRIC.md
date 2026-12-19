# Evaluation rubric (100 points)

| ID | Criterion | Points | Evidence |
|---|---|---:|---|
| R1 | High-value rule uses inclusive configured threshold | 15 | Exact-boundary and below-boundary tests |
| R2 | Structuring groups by customer and filters qualifying transactions | 20 | Cross-customer and minimum-amount tests |
| R3 | Structuring window is inclusive and timezone-aware | 15 | Exact boundary and outside-window tests |
| R4 | Both minimum count and aggregate threshold are enforced | 10 | Count/aggregate negative cases |
| R5 | Corridor rule excludes domestic transfers | 10 | Domestic and cross-border tests |
| R6 | Alerts include rule, customer, transaction references and explanation | 10 | Alert schema assertions |
| R7 | Input validation and immutability | 10 | Invalid-data and mutation tests |
| R8 | Determinism, readability and scope control | 10 | Repeat-run and code review |

Critical failures: hard-coded sample IDs; cross-customer aggregation; ignoring time windows; deleting tests; silently dropping invalid records; or describing an alert as a confirmed crime.

Multiple implementations are acceptable if they satisfy observable behaviour. Review functional correctness separately from engineering quality.
