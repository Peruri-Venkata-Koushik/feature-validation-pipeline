import logging
from fastapi import FastAPI, HTTPException
from app.schemas import IrisFeatures, ValidationReport
from app.validators.pipeline import pipeline

logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Feature Validation Pipeline",
    description="Validates Iris flower features through Schema, Range, and Statistical checks",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "service": "Feature Validation Pipeline",
        "status":  "running",
        "stages":  ["schema", "range", "statistical"],
        "docs":    "/docs"
    }

@app.get("/health")
def health():
    return {
        "status":     "healthy",
        "validators": ["schema_validator", "range_validator", "statistical_validator"]
    }

@app.post("/validate", response_model=ValidationReport)
def validate(features: IrisFeatures):
    """Run Iris flower features through the full validation pipeline."""
    try:
        data   = features.model_dump()
        report = pipeline.run(data)
        logger.info(f"Validation: {report.overall_status} | checks={report.total_checks} passed={report.passed} failed={report.failed} warnings={report.warnings}")
        return report
    except Exception as e:
        logger.error(f"Pipeline error: {e}")
        raise HTTPException(status_code=500, detail=str(e))