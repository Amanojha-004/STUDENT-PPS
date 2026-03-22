def detect_weakness(hours, attendance, prev_score):

    issues = []

    if hours < 3:
        issues.append("Low study hours")

    if attendance < 60:
        issues.append("Low attendance")

    if prev_score < 50:
        issues.append("Weak fundamentals")

    return issues


def get_study_advice(score):

    if score < 50:
        return """
⚠️ You are at risk!
- Study daily (2–3 hrs)
- Revise basics
- Solve previous year questions
"""

    elif score < 75:
        return """
🙂 Average performance
- Focus on weak topics
- Increase practice
- Take mock tests
"""

    else:
        return """
🎉 Excellent!
- Maintain consistency
- Practice advanced problems
- Help others learn
"""