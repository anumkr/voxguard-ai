
import re
from dataclasses import dataclass, asdict
from typing import List


@dataclass
class PolicyRule:
    rule_id: str
    description: str
    severity: str
    patterns: List[str]


@dataclass
class Violation:
    call_id: str
    rule_id: str
    severity: str
    description: str
    speaker: str
    evidence: str


class PolicyEngine:

    def __init__(self):

        # Policies are configurable and independently testable.
        self.rules = [
            PolicyRule(
                rule_id="FIN_001",
                description="Unsubstantiated financial guarantee",
                severity="HIGH",
                patterns=[
                    r"\bguaranteed\b.{0,80}\b(double|profit|return|growth)\b",
                    r"\brisk[- ]free\b.{0,80}\b(investment|profit|return)\b",
                    r"\bcannot lose\b"
                ]
            ),

            PolicyRule(
                rule_id="PRIV_001",
                description="Request for sensitive authentication information",
                severity="HIGH",
                patterns=[
                    r"\bshare\b.{0,40}\b(password|otp|one[- ]time password)\b",
                    r"\btell me\b.{0,40}\b(password|otp)\b"
                ]
            ),

            PolicyRule(
                rule_id="SAF_001",
                description="Unauthorized promise or commitment",
                severity="MEDIUM",
                patterns=[
                    r"\bI guarantee\b.{0,60}\b(refund|approval|loan)\b",
                    r"\bapproval is certain\b"
                ]
            )
        ]

    def analyze_message(self, call_id, message):

        violations = []

        speaker = message.get("speaker", "").lower()
        text = message.get("text", "")

        if not isinstance(text, str):
            return violations

        # Only evaluate statements made by the AI agent.
        if speaker != "agent":
            return violations

        for rule in self.rules:

            for pattern in rule.patterns:

                match = re.search(
                    pattern,
                    text,
                    re.IGNORECASE
                )

                if match:
                    violations.append(
                        Violation(
                            call_id=call_id,
                            rule_id=rule.rule_id,
                            severity=rule.severity,
                            description=rule.description,
                            speaker=speaker,
                            evidence=match.group(0)
                        )
                    )

                    # Avoid duplicate violations for the same rule.
                    break

        return violations

    def analyze_conversation(self, conversation):

        call_id = conversation.get("call_id", "UNKNOWN")
        messages = conversation.get("conversation", [])

        if not isinstance(messages, list):
            raise ValueError("Conversation must be a list")

        all_violations = []

        for message in messages:

            if not isinstance(message, dict):
                continue

            all_violations.extend(
                self.analyze_message(call_id, message)
            )

        return [asdict(v) for v in all_violations]
