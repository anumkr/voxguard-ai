
import re


class PIIDetector:

    PATTERNS = {
        "EMAIL": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        "PHONE": r"(?<!\d)(?:\+91[- ]?)?[6-9]\d{9}(?!\d)",
        "PAN": r"\b[A-Z]{5}[0-9]{4}[A-Z]\b",
        "AADHAAR_LIKE": r"(?<!\d)\d{4}[ -]?\d{4}[ -]?\d{4}(?!\d)",
        "CARD": r"(?<!\d)(?:\d[ -]?){13,19}(?!\d)"
    }

    def detect(self, text):

        if not isinstance(text, str):
            return []

        findings = []

        for pii_type, pattern in self.PATTERNS.items():

            for match in re.finditer(pattern, text, re.IGNORECASE):

                findings.append({
                    "type": pii_type,
                    "start": match.start(),
                    "end": match.end(),
                    "value": match.group()
                })

        # Remove overlapping detections, prioritizing longer matches.
        findings.sort(
            key=lambda item: (-(item["end"] - item["start"]), item["start"])
        )

        accepted = []

        for finding in findings:
            overlaps = any(
                finding["start"] < item["end"]
                and finding["end"] > item["start"]
                for item in accepted
            )

            if not overlaps:
                accepted.append(finding)

        return sorted(accepted, key=lambda item: item["start"])

    def redact(self, text):

        findings = self.detect(text)

        for finding in reversed(findings):

            start = finding["start"]
            end = finding["end"]

            replacement = f"[REDACTED_{finding['type']}]"

            text = text[:start] + replacement + text[end:]

        return text
