from typing import Dict, Any, List
from app.validators.schema_validator     import SchemaValidator
from app.validators.range_validator      import RangeValidator
from app.validators.statistical_validator import StatisticalValidator
from app.schemas import ValidationReport, ValidationStatus, FieldValidationResult

class ValidationPipeline:
    """Chains all 3 validators into a single pipeline."""

    def __init__(self):
        self.schema_validator      = SchemaValidator()
        self.range_validator       = RangeValidator()
        self.statistical_validator = StatisticalValidator()

    def run(self, data: Dict[str, Any]) -> ValidationReport:
        all_results: List[FieldValidationResult] = []

        # Stage 1 — Schema
        schema_results = self.schema_validator.validate(data)
        all_results.extend(schema_results)

        # Only continue if schema is valid
        schema_passed = all(r.status == ValidationStatus.PASSED for r in schema_results)

        if schema_passed:
            # Stage 2 — Range
            all_results.extend(self.range_validator.validate(data))
            # Stage 3 — Statistical
            all_results.extend(self.statistical_validator.validate(data))

        # Count results
        passed   = sum(1 for r in all_results if r.status == ValidationStatus.PASSED)
        failed   = sum(1 for r in all_results if r.status == ValidationStatus.FAILED)
        warnings = sum(1 for r in all_results if r.status == ValidationStatus.WARNING)

        # Overall status
        if failed > 0:
            overall = ValidationStatus.FAILED
        elif warnings > 0:
            overall = ValidationStatus.WARNING
        else:
            overall = ValidationStatus.PASSED

        return ValidationReport(
            overall_status=overall,
            total_checks=len(all_results),
            passed=passed,
            failed=failed,
            warnings=warnings,
            details=all_results
        )

pipeline = ValidationPipeline()