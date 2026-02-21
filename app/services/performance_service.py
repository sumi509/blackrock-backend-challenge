import time
import psutil
import threading
from functools import wraps
from collections import defaultdict

START_TIME = time.perf_counter()
PROCESS = psutil.Process()

# Store API metrics
API_METRICS = defaultdict(lambda: {
    "calls": 0,
    "total_time": 0.0,
    "last_execution_ms": 0.0
})


# ---------------------------------------------------
# DECORATOR TO TRACK PERFORMANCE
# ---------------------------------------------------

def track_api(endpoint_name: str):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start = time.perf_counter()

            result = func(*args, **kwargs)

            end = time.perf_counter()
            execution_ms = (end - start) * 1000

            metrics = API_METRICS[endpoint_name]
            metrics["calls"] += 1
            metrics["total_time"] += execution_ms
            metrics["last_execution_ms"] = execution_ms

            return result

        return wrapper
    return decorator


# ---------------------------------------------------
# PERFORMANCE ENDPOINT DATA
# ---------------------------------------------------

def get_performance_metrics():
    uptime = time.perf_counter() - START_TIME
    memory_mb = PROCESS.memory_info().rss / (1024 * 1024)

    api_summary = {}

    for endpoint, data in API_METRICS.items():
        avg_time = (
            data["total_time"] / data["calls"]
            if data["calls"] > 0 else 0
        )

        api_summary[endpoint] = {
            "calls": data["calls"],
            "avgExecutionMs": round(avg_time, 3),
            "lastExecutionMs": round(data["last_execution_ms"], 3)
        }

    return {
        "uptimeSeconds": round(uptime, 3),
        "memoryMB": round(memory_mb, 2),
        "activeThreads": threading.active_count(),
        "apis": api_summary
    }