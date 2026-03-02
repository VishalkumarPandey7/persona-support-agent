def check_escalation(user_input):

    escalation_keywords = [
        "legal",
        "lawsuit",
        "refund",
        "complaint",
        "angry",
        "sue",
        "escalate"
    ]

    
    user_words = user_input.lower().split()

    for word in escalation_keywords:
        if word in user_words:
            return True

    return False


def generate_handoff(persona, user_input):

    return f"""
ESCALATION REQUIRED

Persona Detected: {persona}
Customer Issue: {user_input}

Reason: High-risk or sensitive request detected.
Please transfer this case to a human support agent with full context.
"""