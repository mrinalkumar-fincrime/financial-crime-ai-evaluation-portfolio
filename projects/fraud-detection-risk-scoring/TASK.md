# Engineering Evaluation Task: Transaction Risk Scoring

## Scenario
A payments team wants a small, explainable component to prioritize synthetic transactions for manual review.

## Requirements
1. Validate transaction fields and reject invalid amounts, missing IDs, and invalid timestamps.
2. Apply configurable rules for high amount, rapid customer velocity, new device, and cross-border activity.
3. Return a deterministic score from 0 to 100, triggered rule IDs, and human-readable explanations.
4. Ensure the same input produces the same output and that input records are not mutated.
5. Keep the output framed as a review-priority signal, not proof of fraud.

## Constraints
- Use only synthetic data.
- Do not call external services.
- Do not hard-code outputs for the sample transactions.
- Do not weaken or delete tests to make the suite pass.

## Deliverables
Implementation, tests, a short explanation of limitations, and evidence that tests pass.
