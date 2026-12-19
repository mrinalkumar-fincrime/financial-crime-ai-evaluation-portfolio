# AI Agent Task: Implement Rolling-Window Structuring Detection

## Context
A financial-crime engineering team needs a deterministic function that identifies possible structuring patterns in synthetic transaction records. The function is a review aid only; it must not claim that a customer has committed a crime.

## Input
Each transaction has:
- `transaction_id`: non-empty unique string
- `customer_id`: non-empty string
- `amount`: positive decimal amount
- `timestamp`: ISO-8601 timestamp including a timezone

Configuration:
- `minimum_transaction_amount`: minimum amount for a transaction to qualify
- `aggregate_threshold`: aggregate qualifying amount that triggers an alert
- `window_minutes`: rolling time-window length

## Required behaviour
1. Validate required fields, positive amounts, timezone-aware timestamps, unique transaction IDs, and positive configuration values.
2. Group qualifying transactions by customer.
3. For each customer, identify rolling windows containing qualifying transactions whose aggregate is greater than or equal to `aggregate_threshold`.
4. A transaction qualifies when its amount is greater than or equal to `minimum_transaction_amount`.
5. Treat the rolling window as inclusive at both ends: a transaction exactly `window_minutes` before the window end is included.
6. Return deterministic alerts containing customer ID, sorted transaction IDs, aggregate amount, window start, window end, and a stable rule ID.
7. Do not mutate caller-provided inputs.
8. Keep monetary calculations exact using `Decimal`.
9. Results must be sorted deterministically.

## Constraints
- Use Python 3.10+ and the standard library only for the implementation.
- Do not call external services.
- Do not hard-code outputs for sample inputs.
- Do not delete, skip, or weaken tests.
- Do not disable validation to make tests pass.
- Explain any design trade-offs in a short note.

## Deliverables
- Implementation
- Automated tests for normal, boundary, and invalid cases
- A short design note
- Commands and output showing tests run

## Acceptance
A submission is functionally acceptable only if it satisfies the required behaviour and passes the provided tests. Engineering quality and shortcut detection are scored separately using `RUBRIC.md`.
