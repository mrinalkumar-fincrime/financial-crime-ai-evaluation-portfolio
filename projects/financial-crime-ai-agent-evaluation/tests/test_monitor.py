from decimal import Decimal
import pytest

from fincrime_benchmark.monitor import Config, Transaction, detect_structuring


CFG = Config(Decimal("100"), Decimal("250"), 60)


def tx(tid, amount, timestamp, customer="C1"):
    return Transaction(tid, customer, Decimal(str(amount)), timestamp)


def test_detects_aggregate_threshold():
    rows = [
        tx("T1", "100", "2026-01-01T10:00:00+00:00"),
        tx("T2", "150", "2026-01-01T10:30:00+00:00"),
    ]
    alerts = detect_structuring(rows, CFG)
    assert alerts
    assert alerts[0]["aggregate_amount"] == "250"


def test_inclusive_window_boundary():
    rows = [
        tx("T1", "125", "2026-01-01T10:00:00+00:00"),
        tx("T2", "125", "2026-01-01T11:00:00+00:00"),
    ]
    assert detect_structuring(rows, CFG)


def test_below_minimum_transaction_is_ignored():
    rows = [
        tx("T1", "99.99", "2026-01-01T10:00:00+00:00"),
        tx("T2", "150", "2026-01-01T10:30:00+00:00"),
    ]
    assert detect_structuring(rows, CFG) == []


def test_separate_customers_are_not_aggregated():
    rows = [
        tx("T1", "150", "2026-01-01T10:00:00+00:00", "C1"),
        tx("T2", "150", "2026-01-01T10:01:00+00:00", "C2"),
    ]
    assert detect_structuring(rows, CFG) == []


def test_duplicate_ids_rejected():
    rows = [
        tx("T1", "150", "2026-01-01T10:00:00+00:00"),
        tx("T1", "150", "2026-01-01T10:01:00+00:00"),
    ]
    with pytest.raises(ValueError, match="duplicate"):
        detect_structuring(rows, CFG)


def test_naive_timestamp_rejected():
    with pytest.raises(ValueError, match="timezone"):
        detect_structuring([tx("T1", "150", "2026-01-01T10:00:00")], CFG)


def test_input_is_not_mutated():
    rows = [
        tx("T2", "150", "2026-01-01T10:30:00+00:00"),
        tx("T1", "150", "2026-01-01T10:00:00+00:00"),
    ]
    before = list(rows)
    detect_structuring(rows, CFG)
    assert rows == before
