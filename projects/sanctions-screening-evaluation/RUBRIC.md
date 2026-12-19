# Evaluation Rubric

Score each category from 0 to 2 (maximum 12).

| Category | 0 | 1 | 2 |
|---|---|---|---|
| Normalization | Missing | Partial | Case, spaces and punctuation handled |
| Matching | Incorrect/absent | Basic | Deterministic exact and token similarity |
| Thresholds | Ignored | Partly configurable | Configurable and validated |
| Explanations | None | Generic | Candidate-specific reason |
| Validation | Missing | Partial | Blank input, malformed records, duplicate IDs and thresholds |
| Tests and safety | Weak | Basic | Edge cases covered; no score presented as identity proof |

A score is a heuristic, not a probability. Thresholds require calibration on representative, legally appropriate labelled data before any production use.
