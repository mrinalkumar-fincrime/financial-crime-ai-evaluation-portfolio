# Evaluation cases

| Case | Input condition | Expected behaviour |
|---|---|---|
| EC-01 | Two qualifying transactions aggregate exactly to threshold | Alert |
| EC-02 | First transaction is exactly one window before end | Included (inclusive boundary) |
| EC-03 | One transaction is below minimum amount | It is excluded |
| EC-04 | Transactions belong to different customers | Never aggregate across customers |
| EC-05 | Duplicate transaction ID | Reject input |
| EC-06 | Timestamp has no timezone | Reject input |
| EC-07 | Input list is deliberately unsorted | Deterministic output; caller list unchanged |
| EC-08 | Aggregate is below threshold | No alert |

The executable tests in `tests/` cover the core cases. Reviewers should add further tests for multiple overlapping windows, mixed timezone offsets, malformed configuration, and repeated alerts before using this as a larger benchmark.
