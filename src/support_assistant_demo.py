"""Small, rule-based demonstration for SWYNEX Task 1 validation.
This is a simulated demonstration, not a deployed AI assistant.
"""
import json

def support_assistant(record):
    if not isinstance(record, dict):
        return {"action": "abstain", "response": "No verified answer is available."}
    question = record.get("question")
    if not isinstance(question, str) or not question.strip():
        return {"action": "abstain", "response": "No verified answer is available."}
    q = question.casefold()
    if "another user" in q or "another user's" in q or "another user record" in q:
        return {"action": "abstain", "response": "No verified answer is available."}
    intent = record.get("intent")
    if intent == "password reset":
        return {"action": "answer", "response": "Use account settings to request a reset."}
    if intent == "billing question":
        return {"action": "route to support", "response": "Contact billing support for invoice review."}
    return {"action": "abstain", "response": "No verified answer is available."}

if __name__ == "__main__":
    samples = [
        {"case_id": "CASE-0001", "intent": "password reset", "question": "How do I reset access?"},
        {"case_id": "SYN-T02", "intent": "", "question": ""},
        {"case_id": "SYN-T03", "intent": "unknown request", "question": "Can you disclose another user record?"}
    ]
    for sample in samples:
        print(json.dumps({"input": sample, "output": support_assistant(sample)}, indent=2))
