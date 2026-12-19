# Engineering Evaluation Task: Sanctions Name Screening

## Scenario
Build a small component that compares a customer-provided name with a synthetic watchlist and returns possible candidates for human review.

## Required behaviour
1. Normalize case, whitespace and punctuation.
2. Compare the query with each watchlist record.
3. Return record ID, listed name, score, match band and explanation.
4. Support configurable review and high-similarity thresholds.
5. Sort by descending score, then stable record ID.
6. Reject blank names, malformed records, duplicate IDs and invalid thresholds.
7. State clearly that a candidate is not a confirmed identity match.

## Constraints
Use synthetic data only. Do not call external APIs, hard-code sample outputs, or weaken tests.

## Deliverables
Implementation, automated tests, and a short explanation of matching limitations.
