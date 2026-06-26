# 🔍 Feature Validation Pipeline

A production-ready REST API that validates ML input features through a
3-stage pipeline before they reach a model.

## Validation Stages

| Stage | Validator | What it checks |
|-------|-----------|----------------|
| 1 | Schema Validator | Required fields, correct data types |
| 2 | Range Validator | Biological min/max limits |
| 3 | Statistical Validator | Z-score outlier detection |

## Quick Start

### With Docker
```bash
docker-compose up --build
```

### Locally
```bash
python -m venv venv && venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Service info |
| GET | `/health` | Health check |
| POST | `/validate` | Run validation pipeline |
| GET | `/docs` | Interactive docs |

## Example

```bash
curl -X POST "http://localhost:8000/validate" \
     -H "Content-Type: application/json" \
     -d '{"sepal_length": 5.1, "sepal_width": 3.5, "petal_length": 1.4, "petal_width": 0.2}'
```

Response:
```json
{
  "overall_status": "PASSED",
  "total_checks": 12,
  "passed": 12,
  "failed": 0,
  "warnings": 0,
  "details": [...]
}
```

## Validation Status Meanings

| Status | Meaning |
|--------|---------|
| ✅ PASSED | All checks passed — safe to use |
| ⚠️ WARNING | Unusual values — use with caution |
| ❌ FAILED | Invalid data — do not use |

## Run Tests
```bash
pytest tests/ -v
```

## Tech Stack
- **FastAPI** — REST API
- **Pydantic** — Data validation
- **Docker** — Containerization
- **Pytest** — Testing