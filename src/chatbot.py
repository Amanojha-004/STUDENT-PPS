def simple_chatbot(question, score):

    if "study" in question.lower():
        return "Study consistently 2-3 hours daily."

    if score < 50:
        return "Focus on basics and revise daily."

    return "Keep practicing and stay consistent!"