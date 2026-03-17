import re


def detect_intent(user_input: str) -> str:
    """
    Detect the user's intent from their message and return a mode string.

    Returns one of: 'notes', 'questions', 'summary', 'explain', 'keypoints', 'qa'
    """
    text = user_input.lower().strip()

    # Notes intent
    if re.search(r"\b(make|create|generate|write|prepare|give)\b.*\b(note|notes)\b", text) or \
       re.search(r"\bnotes\b.*\b(from|of|for|on|about)\b", text):
        return "notes"

    # Questions intent
    if re.search(r"\b(generate|create|make|give|list|write|prepare)\b.*\b(question|questions|quiz|mcq|exam)\b", text) or \
       re.search(r"\bpossible question", text) or \
       re.search(r"\bquestion(s)? (from|of|for|on|about|based)", text):
        return "questions"

    # Summary intent
    if re.search(r"\b(summarize|summarise|summary|overview|brief|briefing|tldr|tl;dr)\b", text) or \
       re.search(r"\b(what is|tell me about|describe)\b.*(document|pdf|file|this)\b", text) or \
       re.search(r"\bdetail(ed)? (information|info|summary|overview)\b", text):
        return "summary"

    # Explain intent
    if re.search(r"\b(explain|elaborate|simplify|break down|what does .* mean|clarify)\b", text):
        return "explain"

    # Key points intent
    if re.search(r"\b(key point|key points|highlight|highlights|important point|main point|takeaway|takeaways|extract)\b", text):
        return "keypoints"

    # Default: standard Q&A
    return "qa"
