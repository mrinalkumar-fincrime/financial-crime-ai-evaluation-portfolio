import json
from .monitor import Transaction, evaluate

SAMPLE = [
 {"transaction_id":"TX-1","customer_id":"C-1","amount":"12000","currency":"USD","timestamp":"2026-01-10T09:00:00+00:00","origin_country":"US","destination_country":"US"},
 {"transaction_id":"TX-2","customer_id":"C-2","amount":"1800","currency":"USD","timestamp":"2026-01-10T09:00:00+00:00","origin_country":"US","destination_country":"XZ"},
 {"transaction_id":"TX-3","customer_id":"C-3","amount":"1800","currency":"USD","timestamp":"2026-01-10T09:00:00+00:00","origin_country":"US","destination_country":"US"},
 {"transaction_id":"TX-4","customer_id":"C-3","amount":"1800","currency":"USD","timestamp":"2026-01-10T12:00:00+00:00","origin_country":"US","destination_country":"US"},
 {"transaction_id":"TX-5","customer_id":"C-3","amount":"1800","currency":"USD","timestamp":"2026-01-10T15:00:00+00:00","origin_country":"US","destination_country":"US"}]
def main():
    txs = [Transaction.from_dict(x) for x in SAMPLE]
    print(json.dumps([a.to_dict() for a in evaluate(txs)], indent=2))
if __name__ == "__main__":
    main()
