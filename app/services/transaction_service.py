from app.utils.datetime_utils import convert_to_timestamp


def build_transactions(data: list):
    """
    Enrich transactions with:
    - timestamp
    - ceiling (rounded to nearest 100 upward)
    - remanent

    Returns:
    (transactions, total_amount, total_ceiling)
    """

    transactions = []
    total_amount = 0
    total_ceiling = 0

    for item in data:
        date = item["date"]
        amount = item["amount"]

        timestamp = convert_to_timestamp(date)

        # Optimized rounding (constant time)
        ceiling = ((amount + 99) // 100) * 100
        remanent = ceiling - amount

        transaction = {
            "date": date,
            "timestamp": timestamp,
            "amount": amount,
            "ceiling": ceiling,
            "remanent": remanent
        }

        transactions.append(transaction)

        total_amount += amount
        total_ceiling += ceiling

    return transactions, total_amount, total_ceiling