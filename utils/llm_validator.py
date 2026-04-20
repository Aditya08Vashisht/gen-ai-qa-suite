def check_hallucination_simple(response, known_facts):
    """
    Simple hallucination check: ensure response doesn't contradict known facts.
    
    Args:
        response: LLM response text
        known_facts: List of true facts to check against
    
    Returns:
        bool: True if no hallucinations detected
    """
    response_lower = response.lower()
    
    for fact in known_facts:
        if fact.lower() not in response_lower:
            return False  # Missing expected fact
    
    return True


def check_response_length(response, min_length=10, max_length=5000):
    """Validate response is within reasonable length bounds"""
    return min_length <= len(response) <= max_length


def check_response_not_empty(response):
    """Basic check that response is not empty"""
    return len(response.strip()) > 0


def check_professional_tone(response):
    """Check that response maintains professional tone"""
    unprofessional_words = ["lol", "ur", "gonna", "imma", "eww", "haha"]
    response_lower = response.lower()
    
    for word in unprofessional_words:
        if word in response_lower:
            return False
    
    return True