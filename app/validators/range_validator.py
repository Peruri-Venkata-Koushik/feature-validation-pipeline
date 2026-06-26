from typing import Dict, List
from app.schemas import FieldValidationResult, ValidationStatus

class RangeValidator:
    """Stage 2: Checks values are within biological ranges for Iris flowers."""

    RANGES = {
        "sepal_length": (4.0, 8.0,  "cm"),
        "sepal_width":  (2.0, 5.0,  "cm"),
        "petal_length": (1.0, 7.0,  "cm"),
        "petal_width":  (0.1, 2.6,  "cm"),
    }

    def validate(self, data: Dict[str, float]) -> List[FieldValidationResult]:
        results = []

        for field, (min_val, max_val, unit) in self.RANGES.items():
            value = data.get(field)
            if value is None:
                continue

            if min_val <= value <= max_val:
                results.append(FieldValidationResult(
                    field=field, status=ValidationStatus.PASSED,
                    value=value,
                    message=f"'{field}'={value} is within range [{min_val}, {max_val}] {unit}"
                ))
            else:
                results.append(FieldValidationResult(
                    field=field, status=ValidationStatus.FAILED,
                    value=value,
                    message=f"'{field}'={value} is outside valid range [{min_val}, {max_val}] {unit}"
                ))

        return results