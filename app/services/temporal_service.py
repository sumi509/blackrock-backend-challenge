from app.utils.datetime_utils import convert_to_timestamp


# ==========================================================
# PREPROCESS PERIODS (SAFE + OPTIMIZED)
# ==========================================================

def preprocess_periods(periods: list, value_key: str | None = None):
    """
    Converts start/end datetime strings into timestamps.
    Safely handles missing fields.
    """

    if not periods:
        return []

    processed = []

    for p in periods:

        # Validate required fields
        if "start" not in p or "end" not in p:
            continue

        try:
            start_ts = convert_to_timestamp(p["start"])
            end_ts = convert_to_timestamp(p["end"])
        except Exception:
            continue  # skip invalid datetime formats

        item = {
            "start": p["start"],
            "end": p["end"],
            "start_ts": start_ts,
            "end_ts": end_ts
        }

        # Handle Q and P value safely
        if value_key:
            if value_key not in p:
                continue
            try:
                item[value_key] = float(p[value_key])
            except Exception:
                continue

        processed.append(item)

    processed.sort(key=lambda x: x["start_ts"])

    return processed


# ==========================================================
# Q RULES (Override remanent)
# ==========================================================

def apply_q_rules(transactions: list, q_periods: list):
    """
    If multiple Q match:
    Choose the one with latest start_ts
    """

    if not transactions or not q_periods:
        return transactions

    q_processed = preprocess_periods(q_periods, "fixed")

    if not q_processed:
        return transactions

    for t in transactions:

        ts = t.get("timestamp")
        if ts is None:
            continue

        best_fixed = None
        best_start = -1

        for q in q_processed:

            if q["start_ts"] > ts:
                break

            if q["start_ts"] <= ts <= q["end_ts"]:
                if q["start_ts"] > best_start:
                    best_start = q["start_ts"]
                    best_fixed = q["fixed"]

        if best_fixed is not None:
            t["remanent"] = best_fixed

    return transactions


# ==========================================================
# P RULES (Additive extras)
# ==========================================================

def apply_p_rules(transactions: list, p_periods: list):
    """
    Add all matching P extras
    """

    if not transactions or not p_periods:
        return transactions

    p_processed = preprocess_periods(p_periods, "extra")

    if not p_processed:
        return transactions

    for t in transactions:

        ts = t.get("timestamp")
        if ts is None:
            continue

        for p in p_processed:

            if p["start_ts"] > ts:
                break

            if p["start_ts"] <= ts <= p["end_ts"]:
                t["remanent"] += p["extra"]

    return transactions


# ==========================================================
# K PERIOD GROUPING (FIXED + SAFE + OPTIMIZED)
# ==========================================================

def compute_k_savings(transactions: list, k_periods: list):
    """
    For each K period:
    - Sum remanent inside range
    - Independent
    """

    if not transactions or not k_periods:
        return []

    # Sort transactions once
    transactions = sorted(transactions, key=lambda x: x.get("timestamp", 0))

    k_processed = preprocess_periods(k_periods)

    results = []

    for k in k_processed:

        start_ts = k["start_ts"]
        end_ts = k["end_ts"]

        total = 0.0

        for t in transactions:

            ts = t.get("timestamp")
            if ts is None:
                continue

            if ts < start_ts:
                continue

            if ts > end_ts:
                break

            total += t.get("remanent", 0)

        results.append({
            "start": k["start"],
            "end": k["end"],
            "amount": float(total)
        })

    return results