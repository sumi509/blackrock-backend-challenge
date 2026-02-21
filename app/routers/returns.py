from fastapi import APIRouter
from datetime import datetime
from app.services.transaction_service import build_transactions
from app.services.validation_service import validate_transactions
from app.services.temporal_service import (
    apply_q_rules,
    apply_p_rules,
    compute_k_savings
)
from app.services.investment_service import apply_nps_index_comparison
from app.services.performance_service import track_api

router = APIRouter()


@router.post("/returns:compare")
@track_api("/returns:compare")
def returns_compare(data: dict):

    transactions, total_amount, total_ceiling = build_transactions(
        data.get("transactions", [])
    )

    valid, _ = validate_transactions(transactions)

    valid = apply_q_rules(valid, data.get("q", []))
    valid = apply_p_rules(valid, data.get("p", []))

    k_input = data.get("k")

    if not k_input and valid:
        min_ts = min(t["timestamp"] for t in valid)
        max_ts = max(t["timestamp"] for t in valid)

        k_input = [{
            "start": datetime.fromtimestamp(min_ts).strftime("%Y-%m-%d %H:%M:%S"),
            "end": datetime.fromtimestamp(max_ts).strftime("%Y-%m-%d %H:%M:%S")
        }]

    k_results = compute_k_savings(valid, k_input or [])

    rates = data.get("rates", {})

    strategy_results = apply_nps_index_comparison(
        k_results,
        age=int(data.get("age", 30)),
        monthly_wage=float(data.get("wage", 0)),
        nps_rate=float(rates.get("nps", 0.08)),
        index_rate=float(rates.get("index", 0.12)),
        inflation_rate=float(rates.get("inflation", 0.06))
    )

    return {
        "totalTransactionAmount": total_amount,
        "totalCeiling": total_ceiling,
        "strategyAnalysis": strategy_results
    }