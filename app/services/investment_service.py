import math


# ===================================================
# YEARS TO RETIREMENT
# ===================================================

def years_to_retirement(age: int) -> int:
    return max(0, 60 - age)


# ===================================================
# FUTURE VALUE
# ===================================================

def future_value(principal: float, rate: float, years: int) -> float:
    if principal <= 0 or years <= 0:
        return 0.0
    return principal * ((1 + rate) ** years)


# ===================================================
# INFLATION ADJUSTMENT
# ===================================================

def adjust_for_inflation(amount: float, inflation_rate: float, years: int) -> float:
    if amount <= 0 or years <= 0:
        return 0.0
    return amount / ((1 + inflation_rate) ** years)


# ===================================================
# TAX BENEFIT
# ===================================================

def tax_benefit(invested: float, monthly_wage: float) -> float:

    if invested <= 0:
        return 0.0

    annual_income = monthly_wage * 12

    deduction_limit = min(
        invested,
        0.10 * annual_income,
        200000
    )

    if annual_income <= 700000:
        return 0.0
    elif annual_income <= 1000000:
        rate = 0.10
    elif annual_income <= 1200000:
        rate = 0.15
    elif annual_income <= 1500000:
        rate = 0.20
    else:
        rate = 0.30

    return deduction_limit * rate


# ===================================================
# AGE-BASED RISK ALLOCATOR
# ===================================================

def nps_index_allocator(age: int):
    if age < 30:
        return 0.3, 0.7
    elif age < 40:
        return 0.4, 0.6
    elif age < 50:
        return 0.6, 0.4
    else:
        return 0.7, 0.3


# ===================================================
# MAIN COMPARISON ENGINE
# ===================================================

def apply_nps_index_comparison(
    k_results: list,
    age: int,
    monthly_wage: float,
    nps_rate: float,
    index_rate: float,
    inflation_rate: float
):

    years = years_to_retirement(age)
    nps_weight, index_weight = nps_index_allocator(age)

    for item in k_results:

        principal = item["amount"]

        # PURE NPS
        nps_fv = future_value(principal, nps_rate, years)
        nps_real = adjust_for_inflation(nps_fv, inflation_rate, years)
        nps_tax = tax_benefit(principal, monthly_wage)

        # PURE INDEX
        index_fv = future_value(principal, index_rate, years)
        index_real = adjust_for_inflation(index_fv, inflation_rate, years)

        # RISK MIX
        nps_part = principal * nps_weight
        index_part = principal * index_weight

        mix_fv = (
            future_value(nps_part, nps_rate, years) +
            future_value(index_part, index_rate, years)
        )
        mix_real = adjust_for_inflation(mix_fv, inflation_rate, years)
        mix_tax = tax_benefit(nps_part, monthly_wage)

        # BEST STRATEGY (compare real value)
        strategy_map = {
            "PURE_NPS": nps_real,
            "PURE_INDEX": index_real,
            "RISK_ALLOCATED_MIX": mix_real
        }

        best_strategy = max(strategy_map, key=strategy_map.get)

        item["strategies"] = {
            "PURE_NPS": {
                "futureValue": round(nps_fv, 2),
                "realAdjustedValue": round(nps_real, 2),
                "taxBenefit": round(nps_tax, 2)
            },
            "PURE_INDEX": {
                "futureValue": round(index_fv, 2),
                "realAdjustedValue": round(index_real, 2)
            },
            "RISK_ALLOCATED_MIX": {
                "futureValue": round(mix_fv, 2),
                "realAdjustedValue": round(mix_real, 2),
                "allocation": {
                    "NPS": nps_weight,
                    "INDEX": index_weight
                },
                "taxBenefit": round(mix_tax, 2)
            },
            "BEST_STRATEGY": best_strategy
        }

    return k_results