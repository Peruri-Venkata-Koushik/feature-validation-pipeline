from pydantic import BaseModel
from typing import List
from enum import Enum

class ValidationStatus(str, Enum):
    PASSED  = "PASSED"
    FAILED  = "FAILED"
    WARNING = "WARNING"

class IrisFeatures(BaseModel):
    sepal_length: float
    sepal_width:  float
    petal_length: float
    petal_width:  float

class FieldValidationResult(BaseModel):
    field:   str
    status:  ValidationStatus
    value:   float
    message: str

class ValidationReport(BaseModel):
    overall_status: ValidationStatus
    total_checks:   int
    passed:         int
    failed:         int
    warnings:       int
    details:        List[FieldValidationResult]