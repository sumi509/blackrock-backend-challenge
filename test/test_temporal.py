"""
Test Type: Unit Test
Validation: Q override + P addition + K aggregation
Run Command: pytest test/
"""

from app.services.temporal_service import (
    apply_q_rules,
    apply_p_rules,
    compute_k_savings
)


def test_temporal_engine():
    transactions = [
        {
            "date": "2023-06-01 10:00:00",
            "timestamp": 1685613600,
            "amount": 100,
            "remanent": 50
        }
    ]

    q = [{
        "start": "2023-05-01 00:00:00",
        "end": "2023-07-01 00:00:00",
        "fixed": 80
    }]

    p = [{
        "start": "2023-05-01 00:00:00",
        "end": "2023-07-01 00:00:00",
        "extra": 20
    }]

    k = [{
        "start": "2023-01-01 00:00:00",
        "end": "2023-12-31 23:59:59"
    }]

    transactions = apply_q_rules(transactions, q)
    transactions = apply_p_rules(transactions, p)

    results = compute_k_savings(transactions, k)

    # 80 (Q override) + 20 (P addition)
    assert results[0]["amount"] == 100