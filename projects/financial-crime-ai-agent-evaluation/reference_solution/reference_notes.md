# Reference solution notes

The reference implementation uses `Decimal` for amounts, timezone-aware ISO-8601 parsing, per-customer grouping, and an inclusive rolling-window comparison. It returns traceable transaction IDs and an explicit analyst-review disclaimer.

This is one valid implementation, not the only acceptable design. A reviewer should assess behaviour against the task and rubric rather than requiring identical code structure.

Known limitation: this compact reference implementation is intentionally simple and can be inefficient for large transaction sets. Production systems would need performance engineering, richer data quality controls, monitoring, governance, and validated detection strategies.
