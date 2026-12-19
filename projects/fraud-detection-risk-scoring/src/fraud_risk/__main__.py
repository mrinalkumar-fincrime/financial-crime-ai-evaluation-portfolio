from fraud_risk.scorer import Transaction, score_transaction

if __name__ == "__main__":
    sample = Transaction(
        transaction_id="TX-1001",
        customer_id="C-101",
        amount=7200,
        timestamp="2026-12-19T10:05:00+05:30",
        device_id="DEVICE-NEW",
        is_new_device=True,
        is_cross_border=True,
    )
    print(score_transaction(sample))
