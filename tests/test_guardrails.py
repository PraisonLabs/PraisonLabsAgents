from praisonaiagents.guardrails import check_pii, check_length

def test_pii_detection():
    assert check_pii('Hello world') == True
    assert check_pii('SSN: 123-45-6789') == False

def test_length_guard():
    assert check_length('short') == True
    assert check_length('x' * 20000) == False
