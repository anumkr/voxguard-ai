
from src.pii_detector import PIIDetector


def test_email_detection():
    detector = PIIDetector()
    results = detector.detect("Contact me at test@example.com")

    assert any(item["type"] == "EMAIL" for item in results)


def test_phone_detection():
    detector = PIIDetector()
    results = detector.detect("Call me at 9876543210")

    assert any(item["type"] == "PHONE" for item in results)


def test_pan_detection():
    detector = PIIDetector()
    results = detector.detect("PAN: ABCDE1234F")

    assert any(item["type"] == "PAN" for item in results)


def test_redaction():
    detector = PIIDetector()

    text = "Email: test@example.com"
    redacted = detector.redact(text)

    assert "test@example.com" not in redacted
    assert "[REDACTED_EMAIL]" in redacted


def test_clean_text():
    detector = PIIDetector()

    results = detector.detect("Hello, how can I help you?")
    assert len(results) == 0

def test_redaction_removes_multiple_pii():

    detector = PIIDetector()

    text = "Contact test@example.com or 9876543210"

    result = detector.redact(text)

    assert "test@example.com" not in result
    assert "9876543210" not in result