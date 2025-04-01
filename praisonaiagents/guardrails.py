"""Agent guardrails for safe output generation."""

def check_pii(text: str) -> bool:
    """Check if output contains PII patterns."""
    import re
    patterns = [
        r'\b\d{3}-\d{2}-\d{4}\b',  # SSN
        r'\b\d{16}\b',  # credit card
    ]
    return not any(re.search(p, text) for p in patterns)

def check_length(text: str, max_length: int = 10000) -> bool:
    return len(text) <= max_length
