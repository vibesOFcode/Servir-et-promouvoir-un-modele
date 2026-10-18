from scripts import smoke_test


def test_smoke_test_checks_all_api_endpoints(monkeypatch):
    called_paths = []
    prediction = {
        "prediction": 1,
        "probability": 0.8,
        "model_name": "predictive-maintenance",
        "alias": "champion",
        "version": "1",
    }

    def fake_request(base_url, path, payload=None):
        called_paths.append(path)
        return 200, prediction if payload is not None else {}

    monkeypatch.setattr(smoke_test, "request", fake_request)
    monkeypatch.setattr("sys.argv", ["smoke_test.py"])

    assert smoke_test.main() == 0
    assert set(called_paths) == {
        "/health",
        "/model-info",
        "/metrics",
        "/predict",
        "/v1/health",
        "/v1/model-info",
        "/v1/metrics",
        "/v1/predict",
    }
