from dataclasses import dataclass
from datetime import datetime, timedelta
from decimal import Decimal, InvalidOperation
from typing import Iterable

@dataclass(frozen=True)
class Transaction:
    transaction_id: str
    customer_id: str
    amount: Decimal
    currency: str
    timestamp: datetime
    origin_country: str
    destination_country: str

    @classmethod
    def from_dict(cls, raw: dict):
        fields = ("transaction_id", "customer_id", "amount", "currency",
                  "timestamp", "origin_country", "destination_country")
        missing = [f for f in fields if f not in raw]
        if missing:
            raise ValueError(f"Missing required fields: {', '.join(missing)}")
        try:
            amount = Decimal(str(raw["amount"]))
        except (InvalidOperation, ValueError, TypeError) as exc:
            raise ValueError("amount must be a valid decimal") from exc
        if not amount.is_finite() or amount <= 0:
            raise ValueError("amount must be a finite positive number")
        timestamp = raw["timestamp"]
        if isinstance(timestamp, str):
            try:
                timestamp = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
            except ValueError as exc:
                raise ValueError("timestamp must be ISO-8601") from exc
        if not isinstance(timestamp, datetime) or timestamp.tzinfo is None:
            raise ValueError("timestamp must include a timezone")
        for field in ("transaction_id", "customer_id", "currency", "origin_country", "destination_country"):
            if not isinstance(raw[field], str) or not raw[field].strip():
                raise ValueError(f"{field} must be a non-empty string")
        return cls(raw["transaction_id"].strip(), raw["customer_id"].strip(), amount,
                   raw["currency"].strip().upper(), timestamp,
                   raw["origin_country"].strip().upper(), raw["destination_country"].strip().upper())

@dataclass(frozen=True)
class MonitorConfig:
    high_value_threshold: Decimal = Decimal("10000")
    structuring_minimum_each: Decimal = Decimal("1000")
    structuring_aggregate_threshold: Decimal = Decimal("5000")
    structuring_minimum_count: int = 3
    structuring_window: timedelta = timedelta(hours=24)
    higher_risk_countries: frozenset[str] = frozenset({"XZ", "QY"})

@dataclass(frozen=True)
class Alert:
    rule_id: str
    customer_id: str
    transaction_ids: tuple[str, ...]
    explanation: str
    amount: Decimal | None = None

    def to_dict(self):
        result = {"rule_id": self.rule_id, "customer_id": self.customer_id,
                  "transaction_ids": list(self.transaction_ids), "explanation": self.explanation}
        if self.amount is not None:
            result["amount"] = str(self.amount)
        return result

def evaluate(transactions: Iterable[Transaction], config: MonitorConfig = MonitorConfig()):
    txs = list(transactions)
    ids = [tx.transaction_id for tx in txs]
    if len(ids) != len(set(ids)):
        raise ValueError("transaction_id values must be unique")
    if config.structuring_minimum_count < 2 or config.structuring_window.total_seconds() <= 0:
        raise ValueError("structuring count must be >= 2 and window must be positive")
    alerts = []
    for tx in sorted(txs, key=lambda x: (x.timestamp, x.transaction_id)):
        if tx.amount >= config.high_value_threshold:
            alerts.append(Alert("HIGH_VALUE", tx.customer_id, (tx.transaction_id,),
                f"Transaction meets or exceeds configured threshold {config.high_value_threshold}.", tx.amount))
        if tx.origin_country != tx.destination_country and (
            tx.origin_country in config.higher_risk_countries or
            tx.destination_country in config.higher_risk_countries
        ):
            alerts.append(Alert("HIGHER_RISK_CORRIDOR", tx.customer_id, (tx.transaction_id,),
                "Cross-border transaction touches a configured illustrative higher-risk jurisdiction.", tx.amount))
    grouped = {}
    for tx in txs:
        if tx.amount >= config.structuring_minimum_each:
            grouped.setdefault(tx.customer_id, []).append(tx)
    for customer, items in sorted(grouped.items()):
        ordered = sorted(items, key=lambda x: (x.timestamp, x.transaction_id))
        for end in range(len(ordered)):
            end_time = ordered[end].timestamp
            start_time = end_time - config.structuring_window
            window = [t for t in ordered[:end + 1] if start_time <= t.timestamp <= end_time]
            total = sum((t.amount for t in window), Decimal("0"))
            if len(window) >= config.structuring_minimum_count and total >= config.structuring_aggregate_threshold:
                alerts.append(Alert("POTENTIAL_STRUCTURING", customer,
                    tuple(t.transaction_id for t in window),
                    "Qualifying transactions for one customer meet the configured count and aggregate within the inclusive window.",
                    total))
                break
    return sorted(alerts, key=lambda a: (a.rule_id, a.customer_id, a.transaction_ids))
