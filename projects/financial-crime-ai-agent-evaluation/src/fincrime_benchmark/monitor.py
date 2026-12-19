"""Reference implementation for the rolling-window structuring task."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
from decimal import Decimal, InvalidOperation
from typing import Iterable


@dataclass(frozen=True)
class Transaction:
    transaction_id: str
    customer_id: str
    amount: Decimal
    timestamp: str


@dataclass(frozen=True)
class Config:
    minimum_transaction_amount: Decimal
    aggregate_threshold: Decimal
    window_minutes: int

    def __post_init__(self) -> None:
        if self.minimum_transaction_amount <= 0 or self.aggregate_threshold <= 0:
            raise ValueError("amount thresholds must be positive")
        if self.window_minutes <= 0:
            raise ValueError("window_minutes must be positive")


def _parse_time(value: str) -> datetime:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (AttributeError, ValueError) as exc:
        raise ValueError("timestamp must be valid ISO-8601") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError("timestamp must include timezone")
    return parsed


def _decimal(value: Decimal) -> Decimal:
    try:
        result = value if isinstance(value, Decimal) else Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError) as exc:
        raise ValueError("amount must be a valid decimal") from exc
    if not result.is_finite() or result <= 0:
        raise ValueError("amount must be finite and positive")
    return result


def detect_structuring(
    transactions: Iterable[Transaction], config: Config
) -> list[dict]:
    rows = list(transactions)
    seen: set[str] = set()
    normalized = []

    for row in rows:
        if not isinstance(row, Transaction):
            raise ValueError("all rows must be Transaction instances")
        if not row.transaction_id.strip() or not row.customer_id.strip():
            raise ValueError("transaction_id and customer_id are required")
        if row.transaction_id in seen:
            raise ValueError(f"duplicate transaction_id: {row.transaction_id}")
        seen.add(row.transaction_id)
        amount = _decimal(row.amount)
        timestamp = _parse_time(row.timestamp)
        normalized.append((row, amount, timestamp))

    by_customer: dict[str, list] = {}
    for row, amount, timestamp in normalized:
        if amount >= config.minimum_transaction_amount:
            by_customer.setdefault(row.customer_id, []).append((row, amount, timestamp))

    alerts = []
    window = timedelta(minutes=config.window_minutes)
    for customer_id, items in by_customer.items():
        items.sort(key=lambda item: (item[2], item[0].transaction_id))
        for end_index, end_item in enumerate(items):
            end_time = end_item[2]
            start_time = end_time - window
            window_items = [
                item for item in items
                if start_time <= item[2] <= end_time
            ]
            total = sum((item[1] for item in window_items), Decimal("0"))
            if total >= config.aggregate_threshold:
                alerts.append({
                    "rule_id": "STRUCTURING_ROLLING_WINDOW",
                    "customer_id": customer_id,
                    "transaction_ids": sorted(item[0].transaction_id for item in window_items),
                    "aggregate_amount": str(total),
                    "window_start": start_time.isoformat(),
                    "window_end": end_time.isoformat(),
                    "explanation": "Qualifying transactions reached the configured aggregate threshold within the inclusive rolling window.",
                    "disclaimer": "Potential pattern for analyst review; not a determination of wrongdoing.",
                })

    # Deduplicate identical alerts that may arise from repeated end points.
    unique = {}
    for alert in alerts:
        key = (alert["customer_id"], tuple(alert["transaction_ids"]), alert["window_end"])
        unique[key] = alert
    return sorted(
        unique.values(),
        key=lambda a: (a["customer_id"], a["window_end"], a["transaction_ids"])
    )
