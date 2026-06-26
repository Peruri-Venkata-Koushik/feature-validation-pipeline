from typing import Dict, List
from app.schemas import FieldValidationResult, ValidationStatus

class StatisticalValidator:
    """Stage 3: Checks values using Z-score outlier detection."""

    # Mean and std calculated from the real Iris dataset
    STATS = {
        "sepal_length": {"mean": 5.843, "std": 0.828},
        "sepal_width":  {"mean": 3.057, "std": 0.436},
        "petal_length": {"mean": 3.758, "std": 1.765},
        "petal_width":  {"mean": 1.199, "std": 0.762},
    }

    FAIL_THRESHOLD    = 3.0   # z-score above this = outlier (FAILED)
    WARNING_THRESHOLD = 2.0   # z-score above this = unusual (WARNING)

    def validate(self, data: Dict[str, float]) -> List[FieldValidationResult]:
        results = []

        for field, stats in self.STATS.items():
            value = data.get(field)
            if value is None:
                continue

            z_score = abs((value - stats["mean"]) / stats["std"])

            if z_score > self.FAIL_THRESHOLD:
                results.append(FieldValidationResult(
                    field=field, status=ValidationStatus.FAILED,
                    value=value,
                    message=f"'{field}'={value} is a statistical outlier (z-score={z_score:.2f})"
                ))
            elif z_score > self.WARNING_THRESHOLD:
                results.append(FieldValidationResult(
                    field=field, status=ValidationStatus.WARNING,
                    value=value,
                    message=f"'{field}'={value} is statistically unusual (z-score={z_score:.2f})"
                ))
            else:
                results.append(FieldValidationResult(
                    field=field, status=ValidationStatus.PASSED,
                    value=value,
                    message=f"'{field}'={value} is statistically normal (z-score={z_score:.2f})"
                ))

        return results