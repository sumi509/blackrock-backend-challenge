"""
Test Type: Unit Test
Validation: Performance metrics structure
Run Command: pytest test/
"""

from app.services.performance_service import get_performance_metrics


def test_performance_metrics():
    data = get_performance_metrics()

    assert "uptimeSeconds" in data
    assert "memoryMB" in data
    assert "activeThreads" in data