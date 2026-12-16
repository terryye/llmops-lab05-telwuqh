"""Small in-process operational metrics."""

import threading

_request_count = 0
_total_latency = 0.0
_lock = threading.Lock()


def record_request():
    """Record one completed or attempted request."""
    global _request_count
    with _lock:
        _request_count += 1


def record_latency(seconds: float):
    """Record request latency in seconds."""
    global _total_latency
    if seconds < 0:
        raise ValueError("latency must not be negative")
    with _lock:
        _total_latency += seconds


def get_metrics():
    """Return request count and average latency."""
    with _lock:
        count = _request_count
        total = _total_latency
    average = round(total / count, 6) if count else 0.0
    return {"request_count": count, "average_latency": average}
