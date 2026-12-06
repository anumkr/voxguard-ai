# VoxGuard AI
### AI Voice Agent Safety & Invariant Verification

## Overview
VoxGuard AI is a prototype safety auditing system designed to inspect AI voice-agent conversations and identify potentially unsafe statements, sensitive information, and audit invariant violations.

## Key Features
- Detects unsubstantiated financial guarantees.
- Identifies potentially unsafe promises and requests for sensitive authentication information.
- Detects common PII patterns, including email addresses, Indian mobile numbers, and PAN-like identifiers.
- Redacts detected PII from violation evidence.
- Classifies policy violations by severity.
- Validates audit records using predefined invariants.
- Generates structured JSON audit reports.

## Technology Stack
- Python 3.13
- Regular Expressions
- Pytest
- JSON

## Project Structure
```text
voxguard-ai/
├── src/
│   ├── main.py
│   ├── policy_engine.py
│   ├── pii_detector.py
│   ├── invariant_checker.py
│   └── report_generator.py
├── tests/
├── data/
│   └── sample_calls.json
├── reports/
├── requirements.txt
├── README.md
└── SUBMISSION.md
