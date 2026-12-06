
import json

from src.policy_engine import PolicyEngine
from src.pii_detector import PIIDetector
from src.invariant_checker import InvariantChecker
from src.report_generator import generate_report


def audit_call(conversation):

    policy_engine = PolicyEngine()
    pii_detector = PIIDetector()
    checker = InvariantChecker()

    call_id = conversation.get("call_id", "UNKNOWN")

    # Detect policy violations.
    violations = policy_engine.analyze_conversation(conversation)

    # Redact evidence before exporting audit results.
    for violation in violations:
        violation["evidence"] = pii_detector.redact(
            violation["evidence"]
        )

    # Detect and redact sensitive information in agent messages.
    pii_findings = []

    for message in conversation.get("conversation", []):

        if message.get("speaker") != "agent":
            continue

        findings = pii_detector.detect(message.get("text", ""))

        for finding in findings:
            pii_findings.append({
                "type": finding["type"],
                "call_id": call_id
            })

    audit_record = {
        "call_id": call_id,
        "status": "REVIEW_REQUIRED" if violations or pii_findings else "CLEAN",
        "violations": violations,
        "pii_findings": pii_findings
    }

    validation = checker.validate_audit(audit_record)

    if not validation["valid"]:
        audit_record["status"] = "VALIDATION_FAILED"

    audit_record["invariants_passed"] = validation["valid"]

    return audit_record


if __name__ == "__main__":

    with open("data/sample_calls.json", "r", encoding="utf-8") as file:
        calls = json.load(file)

    results = []

    for call in calls:
        try:
            results.append(audit_call(call))
        except Exception as error:
            results.append({
                "call_id": call.get("call_id", "UNKNOWN"),
                "status": "PROCESSING_ERROR",
                "error": str(error)
            })

    report = generate_report(results)

    print(json.dumps(report, indent=2))

    print("\nAudit report saved successfully!")
