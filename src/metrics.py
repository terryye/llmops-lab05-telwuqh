"""Small in-process operational metrics."""

_request_count = 0
_total_latency = 0.0


def record_request():
    """Record one completed or attempted request."""
    # TODO: STUDENT IMPLEMENT
    pass


def record_latency(seconds: float):
    """Record request latency in seconds."""
    # TODO: STUDENT IMPLEMENT
    pass


def get_metrics():
    """Return request count and average latency."""
    # TODO: STUDENT IMPLEMENT
    pass
