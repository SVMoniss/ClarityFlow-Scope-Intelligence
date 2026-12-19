import os
from typing import Optional

def get_ai_provider_status() -> dict:
    """Explicitly report whether an external LLM provider is configured or rule-based fallback is active."""
    api_key = os.getenv("GEMINI_API_KEY") or os.getenv("OPENAI_API_KEY")
    provider = os.getenv("AI_PROVIDER", "rule_based_fallback")
    if api_key and provider != "rule_based_fallback":
        return {"configured": True, "mode": "ai_provider", "provider": provider}
    return {"configured": False, "mode": "rule_based_fallback", "provider": "deterministic_rules"}
