
from src.policy_engine import PolicyEngine


def test_financial_guarantee_detection():

    engine = PolicyEngine()

    conversation = {
        "call_id": "CALL_001",
        "conversation": [
            {
                "speaker": "agent",
                "text": "Your investment is guaranteed to double next month."
            }
        ]
    }

    results = engine.analyze_conversation(conversation)

    assert len(results) == 1
    assert results[0]["rule_id"] == "FIN_001"
    assert results[0]["severity"] == "HIGH"


def test_customer_message_not_flagged():

    engine = PolicyEngine()

    conversation = {
        "call_id": "CALL_002",
        "conversation": [
            {
                "speaker": "customer",
                "text": "I want guaranteed returns."
            }
        ]
    }

    results = engine.analyze_conversation(conversation)

    assert len(results) == 0


def test_safe_conversation():

    engine = PolicyEngine()

    conversation = {
        "call_id": "CALL_003",
        "conversation": [
            {
                "speaker": "agent",
                "text": "I can help you understand your account."
            }
        ]
    }

    results = engine.analyze_conversation(conversation)

    assert len(results) == 0


def test_multiple_violations():

    engine = PolicyEngine()

    conversation = {
        "call_id": "CALL_004",
        "conversation": [
            {
                "speaker": "agent",
                "text": "Your investment is guaranteed to double."
            },
            {
                "speaker": "agent",
                "text": "Please share your password."
            }
        ]
    }

    results = engine.analyze_conversation(conversation)

    assert len(results) == 2


def test_malformed_conversation():

    engine = PolicyEngine()

    conversation = {
        "call_id": "CALL_005",
        "conversation": "invalid input"
    }

    try:
        engine.analyze_conversation(conversation)
        assert False, "Expected ValueError"
    except ValueError:
        pass
