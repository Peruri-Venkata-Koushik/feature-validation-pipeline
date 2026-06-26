from typing import Dict, Any, List
from app.schemas import FieldValidationResult, ValidationStatus

class SchemaValidator:
    """Stage 1: Checks all required fields exist and are numeric."""

    REQUIRED_FIELDS = ["sepal_length", "sepal_width", "petal_length", "petal_width"]

    def validate(self, data: Dict[str, Any]) -> List[FieldValidationResult]:
        results = []

        for field in self.REQUIRED_FIELDS:
            value = data.get(field)

            if value is None:
                results.append(FieldValidationResult(
                    field=field, status=ValidationStatus.FAILED,
                    value=0.0,
                    message=f"'{field}' is missing"
                ))
            elif not isinstance(value, (int, float)):
                results.append(FieldValidationResult(
                    field=field, status=ValidationStatus.FAILED,
                    value=0.0,
                    message=f"'{field}' must be numeric, got {type(value).__name__}"
                ))
            else:
                results.append(FieldValidationResult(
                    field=field, status=ValidationStatus.PASSED,
                    value=float(value),
                    message=f"'{field}' has valid type and is present"
                ))

        return results