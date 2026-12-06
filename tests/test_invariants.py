
from src.invariant_checker import InvariantChecker


def test_valid_audit():

    checker = InvariantChecker()

    record = {
        "call_id": "CALL_001",
        "violations": [
            {
                "rule_id": "FIN_001",
                "severity": "HIGH",
                "evidence": "guaranteed to double"
            }
        ]
    }

    assert checker.validate_audit(record)["valid"]


def test_missing_call_id():

    checker = InvariantChecker()

    record = {"violations": []}

    assert not checker.validate_audit(record)["valid"]


def test_missing_evidence():

    checker = InvariantChecker()

    record = {
        "call_id": "CALL_002",
        "violations": [
            {
                "rule_id": "FIN_001",
                "severity": "HIGH",
                "evidence": ""
            }
        ]
    }

    assert not checker.validate_audit(record)["valid"]


def test_invalid_severity():

    checker = InvariantChecker()

    record = {
        "call_id": "CALL_003",
        "violations": [
            {
                "rule_id": "FIN_001",
                "severity": "UNKNOWN",
                "evidence": "test"
            }
        ]
    }

    assert not checker.validate_audit(record)["valid"]


def test_report_privacy():

    checker = InvariantChecker()

    report = {
        "call_id": "CALL_004",
        "violations": [
            {"rule_id": "FIN_001", "evidence": "guaranteed return"}
        ]
    }

    assert checker.verify_report_privacy(report)


def test_raw_pii_key_rejected():

    checker = InvariantChecker()

    report = {
        "call_id": "CALL_005",
        "customer": {
            "value": "test@example.com"
        }
    }

    assert not checker.verify_report_privacy(report)
