# VoxGuard AI
### AI Voice Agent Safety & Invariant Verification

## 1. Overview

VoxGuard AI is a Python-based prototype designed to audit AI voice-agent conversations for potentially unsafe statements, sensitive information, and violations of predefined safety rules.

The system analyzes conversation transcripts, identifies policy violations, detects personally identifiable information (PII), redacts sensitive evidence, and generates structured audit reports.

## 2. Key Features

- **Policy Violation Detection:** Identifies potentially unsafe financial guarantees, unauthorized promises, and requests for sensitive authentication information.
- **PII Detection:** Detects common sensitive information such as email addresses, Indian mobile numbers, PAN-like identifiers, and other predefined patterns.
- **PII Redaction:** Masks detected sensitive information in violation evidence.
- **Risk Classification:** Assigns severity levels to detected policy violations.
- **Invariant Verification:** Validates audit records against predefined structural and severity requirements.
- **Audit Report Generation:** Generates structured JSON reports containing audit results and summary metrics.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.13 | Core implementation |
| Regular Expressions | Policy and PII detection |
| JSON | Conversation input and audit output |
| Pytest | Automated testing |

## 4. Project Structure

```text
voxguard-ai/
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── policy_engine.py
│   ├── pii_detector.py
│   ├── risk_classifier.py
│   ├── invariant_checker.py
│   └── report_generator.py
│
├── tests/
│   ├── __init__.py
│   ├── test_policy_engine.py
│   ├── test_pii_detection.py
│   ├── test_invariants.py
│   ├── test_edge_cases.py
│   └── benchmark.py
│
├── data/
│   └── sample_calls.json
│
├── reports/
│
├── requirements.txt
├── README.md
└── SUBMISSION.md
```

## 5. Setup and Installation

Clone the repository:

```bash
git clone <your-repository-url>
cd voxguard-ai
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it using Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## 6. Running the Project

Run the main application from the project root directory:

```bash
python -m src.main
```

The application reads sample conversations from:

`data/sample_calls.json`

It processes the conversations and generates a JSON audit report at:

`reports/audit_report.json`

The report includes call status, detected policy violations, PII findings, invariant validation results, and summary metrics.

## 7. Running Tests

Execute the automated test suite:

```bash
python -m pytest tests/ -v
```

**Test Results:** 17 automated tests passed during development.

The tests cover:
- Policy violation detection
- PII detection and redaction
- Audit invariant validation
- Handling of malformed input and edge cases

## 8. Limitations

- Policy detection currently relies on predefined text patterns and rules.
- PII detection uses regular expressions and may produce false positives or miss certain formats.
- The prototype analyzes text transcripts and does not process live audio.
- Invariant verification currently focuses on selected structural and severity checks.
- The system is a prototype and is not a certified regulatory compliance solution.

## 9. Future Enhancements

- Semantic policy detection using language models.
- Expanded PII detection and validation.
- Real-time voice-agent conversation monitoring.
- More comprehensive invariant and privacy verification.
- Larger benchmark datasets and performance evaluation.
- Integration with speech-to-text systems and enterprise audit pipelines.

## 10. Conclusion

VoxGuard AI demonstrates a modular approach to auditing AI voice-agent conversations. By combining rule-based policy detection, PII identification, redaction, risk classification, and invariant verification, the prototype provides a foundation for building safer and more accountable conversational AI systems.
