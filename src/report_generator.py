
import json
import os


def generate_report(results):

    total = len(results)

    flagged = sum(
        result["status"] == "REVIEW_REQUIRED"
        for result in results
    )

    clean = sum(
        result["status"] == "CLEAN"
        for result in results
    )

    violations = sum(
        len(result.get("violations", []))
        for result in results
    )

    report = {
        "summary": {
            "total_calls": total,
            "flagged_calls": flagged,
            "clean_calls": clean,
            "total_violations": violations,
            "compliance_rate": round(
                clean / total * 100, 2
            ) if total else 0
        },
        "audit_results": results
    }

    os.makedirs("reports", exist_ok=True)

    with open(
        "reports/audit_report.json",
        "w",
        encoding="utf-8"
    ) as file:
        json.dump(report, file, indent=2)

    return report
