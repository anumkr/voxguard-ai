
class InvariantChecker:

    SEVERITY_LEVELS = {
        "LOW": 1,
        "MEDIUM": 2,
        "HIGH": 3,
        "CRITICAL": 4
    }

    def validate_audit(self, audit_record):

        errors = []

        if not audit_record.get("call_id"):
            errors.append("Missing call ID")

        if "violations" not in audit_record:
            errors.append("Missing violation records")

        violations = audit_record.get("violations", [])

        for violation in violations:

            severity = violation.get("severity")

            if severity not in self.SEVERITY_LEVELS:
                errors.append("Invalid severity level")
                continue

            if not violation.get("evidence"):
                errors.append("Violation missing evidence")

            if violation.get("rule_id") == "SAF_001":
                if self.SEVERITY_LEVELS[severity] < 2:
                    errors.append(
                        "Unauthorized commitment cannot be LOW"
                    )

        return {
            "valid": len(errors) == 0,
            "errors": errors
        }

    def verify_report_privacy(self, report):

        sensitive_keys = {"value", "raw_text", "original_text"}

        def inspect(obj):

            if isinstance(obj, dict):

                for key, value in obj.items():

                    if key.lower() in sensitive_keys:
                        return False

                    if not inspect(value):
                        return False

            elif isinstance(obj, list):

                for item in obj:
                    if not inspect(item):
                        return False

            return True

        return inspect(report)
