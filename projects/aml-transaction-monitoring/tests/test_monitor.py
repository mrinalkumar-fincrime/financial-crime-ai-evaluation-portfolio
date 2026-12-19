from datetime import datetime, timedelta, timezone
from decimal import Decimal
import pytest
from fincrime_eval.monitor import MonitorConfig, Transaction, evaluate

def tx(tid, customer="C1", amount="1000", hour=0, origin="US", dest="US"):
    return Transaction(tid, customer, Decimal(amount), "USD",
        datetime(2026,1,1,tzinfo=timezone.utc)+timedelta(hours=hour), origin, dest)

def test_high_value_inclusive():
    assert any(a.rule_id=="HIGH_VALUE" for a in evaluate([tx("A",amount="10000")]))
    assert not any(a.rule_id=="HIGH_VALUE" for a in evaluate([tx("B",amount="9999.99")]))

def test_structuring_same_customer_and_minimum_count():
    items=[tx("A",amount="1800",hour=0),tx("B",amount="1800",hour=2),tx("C",amount="1800",hour=4,customer="C2")]
    assert not any(a.rule_id=="POTENTIAL_STRUCTURING" for a in evaluate(items))

def test_structuring_detected():
    items=[tx("A",amount="1800",hour=0),tx("B",amount="1800",hour=2),tx("C",amount="1800",hour=4)]
    alert=next(a for a in evaluate(items) if a.rule_id=="POTENTIAL_STRUCTURING")
    assert set(alert.transaction_ids)=={"A","B","C"}
    assert alert.amount==Decimal("5400")

def test_window_boundary_inclusive():
    items=[tx("A",amount="1800",hour=0),tx("B",amount="1800",hour=12),tx("C",amount="1800",hour=24)]
    assert any(a.rule_id=="POTENTIAL_STRUCTURING" for a in evaluate(items))

def test_outside_window_not_alerted():
    items=[tx("A",amount="1800",hour=0),tx("B",amount="1800",hour=12),tx("C",amount="1800",hour=25)]
    assert not any(a.rule_id=="POTENTIAL_STRUCTURING" for a in evaluate(items))

def test_corridor_requires_cross_border():
    cfg=MonitorConfig(higher_risk_countries=frozenset({"XZ"}))
    alerts=evaluate([tx("A",origin="US",dest="XZ"),tx("B",origin="XZ",dest="XZ")],cfg)
    assert [a.transaction_ids[0] for a in alerts if a.rule_id=="HIGHER_RISK_CORRIDOR"]==["A"]

def test_invalid_amount_and_timezone_rejected():
    raw={"transaction_id":"A","customer_id":"C","amount":"NaN","currency":"USD","timestamp":"2026-01-01T00:00:00","origin_country":"US","destination_country":"US"}
    with pytest.raises(ValueError): Transaction.from_dict(raw)

def test_duplicate_ids_rejected():
    with pytest.raises(ValueError,match="unique"): evaluate([tx("A"),tx("A",hour=1)])

def test_input_unchanged():
    items=[tx("A",amount="12000")]
    before=items.copy()
    evaluate(items)
    assert items==before

def test_repeatable():
    items=[tx("B",amount="12000"),tx("A",amount="12000",hour=1)]
    assert [a.to_dict() for a in evaluate(items)]==[a.to_dict() for a in evaluate(items)]
