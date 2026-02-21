"""
Test Type: Integration Test
Validation: NPS returns computation structure
Run Command: pytest test/
"""

from app.services.investment_service import apply_nps_returns


def test_nps_returns():
    data = [{
        "start": "2023-01-01 00:00:00",
        "end": "2023-12-31 23:59:59",
        "amount": 1000
    }]

    results = apply_nps_returns(data, age=30, monthly_wage=50000)

    assert "futureValue" in results[0]
    assert "realAdjustedValue" in results[0]
    assert "profit" in results[0]
    assert "taxBenefit" in results[0]