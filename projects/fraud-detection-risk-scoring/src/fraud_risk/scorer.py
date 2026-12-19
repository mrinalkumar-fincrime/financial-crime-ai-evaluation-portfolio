"""Explainable risk scoring for synthetic payment transactions."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Iterable


@dataclass(frozen=True)
class Transaction:
    transaction_id: str
    customer_id: str
    amount: float
    timestamp: str
    device_id: str
    is_new_device: bool = False
    is_cross_border: bool = False


@dataclass(frozen=True)
class RiskConfig:
    high_amount_threshold: float = 5000.0
    velocity_window_minutes: int = 10
    velocity_count_threshold: int = 3
    high_amount_points: int = 35
    velocity_points: int = 30
    new_device_points: int = 20
    cross_border_points: int = 15

    def __post_init__(self):
        if self.high_amount_threshold <= 0:
            raise ValueError("high_amount_threshold must be positive")
        if self.velocity_window_minutes <= 0 or self.velocity_count_threshold < 1:
            raise ValueError("velocity settings must be positive")
        for value in (self.high_amount_points, self.velocity_points,
                      self.new_device_points, self.cross_border_points):
            if not isinstance(value, int) or value < 0:
                raise ValueError("risk points must be non-negative integers")


def _parse_timestamp(value: str) -> datetime:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (AttributeError, ValueError) as exc:
        raise ValueError("timestamp must be a valid ISO-8601 string") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError("timestamp must include a timezone")
    return parsed


def score_transaction(
    transaction: Transaction,
    customer_transactions: Iterable[Transaction] = (),
    config: RiskConfig | None = None,
) -> dict:
    config = config or RiskConfig()
    if not isinstance(transaction, Transaction):
        raise ValueError("transaction must be a Transaction")
    if not transaction.transaction_id.strip() or not transaction.customer_id.strip():
        raise ValueError("transaction_id and customer_id are required")
    if not isinstance(transaction.amount, (int, float)) or isinstance(transaction.amount, bool):
        raise ValueError("amount must be numeric")
    if transaction.amount <= 0:
        raise ValueError("amount must be positive")
    if not isinstance(transaction.device_id, str):
        raise ValueError("device_id must be a string")

    current_time = _parse_timestamp(transaction.timestamp)
    history = list(customer_transactions)
    for item in history:
        if not isinstance(item, Transaction):
            raise ValueError("history entries must be Transaction instances")
        _parse_timestamp(item.timestamp)

    rules = []
    if transaction.amount >= config.high_amount_threshold:
        rules.append(("HIGH_AMOUNT", config.high_amount_points,
                      "Transaction amount meets or exceeds the configured high-amount threshold."))

    same_customer_recent = 0
    for item in history:
        if item.customer_id != transaction.customer_id or item.transaction_id == transaction.transaction_id:
            continue
        delta = current_time - _parse_timestamp(item.timestamp)
        if 0 <= delta.total_seconds() <= config.velocity_window_minutes * 60:
            same_customer_recent += 1
    if same_customer_recent + 1 >= config.velocity_count_threshold:
        rules.append(("RAPID_VELOCITY", config.velocity_points,
                      "Customer transaction count meets the configured time-window threshold."))

    if transaction.is_new_device:
        rules.append(("NEW_DEVICE", config.new_device_points,
                      "Transaction is associated with a device marked as new."))
    if transaction.is_cross_border:
        rules.append(("CROSS_BORDER", config.cross_border_points,
                      "Transaction is marked as cross-border."))

    score = min(100, sum(points for _, points, _ in rules))
    return {
        "transaction_id": transaction.transaction_id,
        "risk_score": score,
        "risk_band": "high_review_priority" if score >= 60 else
                     "medium_review_priority" if score >= 30 else "low_review_priority",
        "triggered_rules": [rule_id for rule_id, _, _ in rules],
        "reasons": [reason for _, _, reason in rules],
        "disclaimer": "Illustrative review-priority score only; not proof of fraud.",
    }
