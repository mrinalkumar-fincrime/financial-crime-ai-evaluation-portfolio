# Evaluation task: Implement reliable AML monitoring behaviour

## Evaluation objective
Evaluate whether an agent can understand an unfamiliar monitoring module, implement deterministic alert rules, preserve audit explanations, and cover boundary and time-window cases with tests.

## Candidate prompt
Implement the following configurable behaviours:
1. Emit `HIGH_VALUE` when amount is greater than or equal to the configured threshold.
2. Emit `POTENTIAL_STRUCTURING` when one customer has at least the configured number of qualifying transactions in the inclusive rolling window, each meeting the per-transaction minimum, and their sum meeting the aggregate threshold.
3. Emit `HIGHER_RISK_CORRIDOR` for cross-border transfers where either endpoint is in the configured illustrative higher-risk jurisdiction set.
4. Every alert must include a stable rule ID, customer ID, relevant transaction IDs and a human-readable explanation.
5. Output must be deterministic. Do not mutate input records or hard-code sample IDs.
6. Reject invalid inputs explicitly. An alert must not be described as proof of criminal conduct.

Add tests for exact threshold boundaries, time-window boundaries, customer separation, domestic transfers, duplicate IDs and invalid timestamps.

## Deliverables
Working implementation, automated tests, short design/assumption note, and no unrelated changes.

## Intended evaluation signals
Repository comprehension, rule interpretation, boundary reasoning, data validation, test design, auditability and constraint following.
