from src import metrics


def test_metrics_track_requests_and_average_latency(monkeypatch):
    monkeypatch.setattr(metrics, "_request_count", 0)
    monkeypatch.setattr(metrics, "_total_latency", 0.0)

    metrics.record_request()
    metrics.record_request()
    metrics.record_latency(0.2)
    metrics.record_latency(0.4)

    result = metrics.get_metrics()

    assert result["request_count"] == 2
    assert result["average_latency"] == 0.3


def test_negative_latency_is_rejected():
    try:
        metrics.record_latency(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("negative latency must be rejected")
