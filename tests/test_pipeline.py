import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_valid_features_pass():
    """Standard Setosa values should pass all checks."""
    response = client.post("/validate", json={
        "sepal_length": 5.1, "sepal_width": 3.5,
        "petal_length": 1.4, "petal_width": 0.2
    })
    assert response.status_code == 200
    assert response.json()["overall_status"] == "PASSED"


def test_out_of_range_fails():
    """Sepal length of 15cm is impossible — should fail range check."""
    response = client.post("/validate", json={
        "sepal_length": 15.0, "sepal_width": 3.5,
        "petal_length": 1.4,  "petal_width": 0.2
    })
    assert response.status_code == 200
    assert response.json()["overall_status"] == "FAILED"


def test_negative_value_fails():
    """Negative measurements are biologically impossible."""
    response = client.post("/validate", json={
        "sepal_length": -2.0, "sepal_width": 3.5,
        "petal_length": 1.4,  "petal_width": 0.2
    })
    assert response.status_code == 200
    assert response.json()["overall_status"] == "FAILED"


def test_unusual_value_gives_warning():
    """Value in range but statistically unusual should give WARNING."""
    response = client.post("/validate", json={
        "sepal_length": 7.8, "sepal_width": 3.5,   # z-score=2.36 → WARNING
        "petal_length": 1.4, "petal_width": 0.2
    })
    assert response.status_code == 200
    assert response.json()["overall_status"] == "WARNING"


def test_missing_field_returns_422():
    """Missing required fields should return validation error."""
    response = client.post("/validate", json={
        "sepal_length": 5.1, "sepal_width": 3.5
        # petal fields missing
    })
    assert response.status_code == 422


def test_report_structure_is_correct():
    """Validate the full shape of the response."""
    response = client.post("/validate", json={
        "sepal_length": 5.1, "sepal_width": 3.5,
        "petal_length": 1.4, "petal_width": 0.2
    })
    data = response.json()
    assert "overall_status" in data
    assert "total_checks"   in data
    assert "passed"         in data
    assert "failed"         in data
    assert "warnings"       in data
    assert "details"        in data


def test_counts_add_up():
    """passed + failed + warnings should equal total_checks."""
    response = client.post("/validate", json={
        "sepal_length": 5.1, "sepal_width": 3.5,
        "petal_length": 1.4, "petal_width": 0.2
    })
    d = response.json()
    assert d["passed"] + d["failed"] + d["warnings"] == d["total_checks"]