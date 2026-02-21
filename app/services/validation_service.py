from app.utils.datetime_utils import convert_to_timestamp


def validate_transactions(transactions: list):
    """
    Validates:
    - No negative amounts
    - No duplicate (timestamp, amount)

    Returns:
    (valid_transactions, invalid_transactions)
    """

    valid = []
    invalid = []
    seen = set()

    for t in transactions:
        ts = t.get("timestamp")
        amount = t.get("amount")

        # Auto-generate timestamp if missing
        if ts is None and "date" in t:
            ts = convert_to_timestamp(t["date"])
            t["timestamp"] = ts

        if amount is None:
            invalid.append({
                "date": t.get("date"),
                "amount": None,
                "message": "Missing amount"
            })
            continue

        if amount < 0:
            invalid.append({
                "date": t.get("date"),
                "amount": amount,
                "message": "Negative amounts are not allowed"
            })
            continue

        key = (ts, amount)

        if key in seen:
            invalid.append({
                "date": t.get("date"),
                "amount": amount,
                "message": "Duplicate transaction"
            })
            continue

        seen.add(key)
        valid.append(t)

    return valid, invalid