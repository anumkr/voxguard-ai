# VoxGuard AI – Technical Submission

## 1. Problem Understanding

AI voice agents interact with users in situations involving financial information, personal data, and important decisions. Unsafe statements, unauthorized promises, and accidental exposure of sensitive information can create significant risks.

VoxGuard AI addresses this challenge by providing a prototype safety auditing pipeline that analyzes AI agent conversation transcripts and identifies predefined policy violations and privacy risks.

## 2. Solution Architecture

The system follows a modular processing pipeline:

1. **Transcript Processing:** Reads conversation records from JSON input.
2. **Policy Engine:** Scans agent messages for predefined unsafe statements and policy violations.
3. **PII Detector:** Identifies common sensitive information using pattern-based detection.
4. **Redaction:** Masks sensitive information in violation evidence.
5. **Risk Classification:** Assigns severity levels to identified policy violations.
6. **Invariant Checker:** Validates audit records against predefined structural and severity requirements.
7. **Report Generator:** Produces a structured JSON report containing individual audit results and summary metrics.

## 3. Engineering Decisions

### Rule-Based Policy Detection
Regular expressions were selected for the initial implementation because they are lightweight, interpretable, and easy to test. The policy engine uses predefined rules to identify potentially unsafe statements.

### Modular Architecture
Separate modules were created for policy detection, PII identification, invariant verification, and report generation. This improves maintainability and makes individual components easier to test.

### Privacy-Aware Reporting
Detected PII is redacted from policy violation evidence before it is included in audit results. The report stores PII finding categories rather than the detected raw values.

### Invariant Validation
Audit records are checked for required fields, valid severity levels, and evidence availability. Additional privacy checks reject selected sensitive field names in report structures.

## 4. Testing and Validation

The project includes automated tests using Pytest.

**Test execution:**
`python -m pytest tests/ -v`

**Observed result:** 17 tests passed.

Testing covers:
- Financial guarantee detection.
- Ignoring customer messages during agent policy analysis.
- Detection of multiple policy violations.
- Email, phone, and PAN-like pattern detection.
- PII redaction.
- Missing audit fields and invalid severity levels.
- Basic report privacy checks.
- Malformed conversation handling.

## 5. Performance Evaluation

A separate benchmark script was created to measure repeated audit processing using a synthetic conversation.

The benchmark records:
- Number of iterations.
- Total execution time.
- Calls processed per second.
- Average processing latency.

These measurements are intended as preliminary local performance observations, not production voice-processing benchmarks.

## 6. Known Limitations

- Policy detection relies on predefined patterns and cannot understand every contextual or semantic violation.
- Regex-based PII detection is heuristic and may produce false positives or miss certain formats.
- The privacy invariant checker validates selected report structure and does not guarantee that every possible sensitive string is removed.
- The prototype does not process live audio or perform speech recognition.
- Testing uses a limited set of synthetic examples.
- The current implementation is not intended to provide certified regulatory compliance.

## 7. Future Improvements

- Add context-aware semantic policy detection.
- Expand PII detection and validation.
- Implement stronger privacy checks across all report values.
- Add real-time transcript monitoring.
- Introduce larger and more diverse evaluation datasets.
- Measure throughput and latency under realistic workloads.
- Integrate with speech-to-text and enterprise monitoring systems.

## 8. AI Assistance Audit Log

ChatGPT (GPT-6) was used as an AI-assisted development resource for brainstorming the architecture, generating initial code suggestions, explaining implementation concepts, and helping design test cases.

All generated suggestions were reviewed and executed during development. Testing and debugging were used to validate the implementation.

One important engineering limitation identified during development was that checking report field names alone does not guarantee that sensitive information is absent from all report values. The current privacy checker therefore remains a limited structural check rather than a complete privacy guarantee.

The final implementation should be evaluated against its actual code and test results.

## 9. Conclusion

VoxGuard AI demonstrates a modular prototype for identifying selected safety and privacy risks in AI voice-agent transcripts. It combines rule-based policy detection, PII detection and redaction, audit invariant validation, and structured report generation to provide an initial foundation for safer conversational AI systems.