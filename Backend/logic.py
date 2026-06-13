def get_suggestion(note):

    note = note.lower()

    # sentiment detection
    if "tired" in note or "stress" in note or "overwhelmed" in note:
        sentiment = "Negative"
    elif "happy" in note or "excited" in note:
        sentiment = "Positive"
    else:
        sentiment = "Neutral"

    # categorization
    if "assignment" in note or "exam" in note or "study" in note:
        category = "Study"
    elif "meeting" in note or "project" in note or "work" in note:
        category = "Work"
    else:
        category = "Personal"

    # suggestion
    if sentiment == "Negative":
        suggestion = "Take a short break and divide your tasks into smaller steps."
    elif sentiment == "Positive":
        suggestion = "Great! Keep the momentum going."
    else:
        suggestion = "Try organizing your thoughts into a simple to-do list."

    return {
        "sentiment": sentiment,
        "category": category,
        "suggestion": suggestion
    }
