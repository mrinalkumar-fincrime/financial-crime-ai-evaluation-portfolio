import pytest
from fraud_risk.scorer import RiskConfig, Transaction, score_transaction


def tx(**changes):
    values = dict(
        transaction_id="TX-1", customer_id="C-1", amount=100,
        timestamp="2026-12-19T10:00:00+05:30", device_id="D-1"
    )
    values.update(changes)
    return Transaction(**values)


def test_no_rules_produces_zero_score():
    result = score_transaction(tx())
    assert result["risk_score"] == 0
    assert result["triggered_rules"] == []


def test_high_amount_rule_triggers_at_boundary():
    result = score_transaction(tx(amount=5000))
    assert "HIGH_AMOUNT" in result["triggered_rules"]
    assert result["risk_score"] == 35


def test_new_device_and_cross_border_are_explained():
    result = score_transaction(tx(is_new_device=True, is_cross_border=True))
    assert result["triggered_rules"] == ["NEW_DEVICE", "CROSS_BORDER"]
    assert len(result["reasons"]) == 2


def test_velocity_counts_current_transaction():
    history = [
        tx(transaction_id="TX-OLD1", timestamp="2026-12-19T09:55:00+05:30"),
        tx(transaction_id="TX-OLD2", timestamp="2026-12-19T09:57:00+05:30"),
    ]
    result = score_transaction(tx(), history)
    assert "RAPID_VELOCITY" in result["triggered_rules"]


def test_score_is_capped_at_100():
    result = score_transaction(tx(amount=9000, is_new_device=True, is_cross_border=True),
                               config=RiskConfig(high_amount_points=80))
    assert result["risk_score"] == 100


def test_invalid_amount_rejected():
    with pytest.raises(ValueError):
        score_transaction(tx(amount=0))


def test_timezone_required():
    with pytest.raises(ValueError, match="timezone"):
        score_transaction(tx(timestamp="2026-12-19T10:00:00"))


def test_output_is_not_claiming_fraud():
    result = score_transaction(tx())
    assert "not proof of fraud" in result["disclaimer"]
