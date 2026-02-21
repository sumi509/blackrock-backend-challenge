"""
Test Type: Unit Test
Validation: Negative amount + Duplicate detection
Run Command: pytest test/
"""

from app.services.validation_service import validate_transactions


def test_negative_and_duplicate():
    data = [
        {"date": "2023-01-01 10:00:00", "amount": 100, "timestamp": 123},
        {"date": "2023-01-01 10:00:00", "amount": 100, "timestamp": 123},  # duplicate
        {"date": "2023-02-01 10:00:00", "amount": -50, "timestamp": 456}  # negative
    ]

    valid, invalid = validate_transactions(data)

    assert len(valid) == 1
    assert len(invalid) == 2