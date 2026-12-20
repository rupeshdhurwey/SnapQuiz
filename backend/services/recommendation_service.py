def generate_recommendations(analytics: dict) -> list[dict]:
    recommendations = []

    total_attempts = analytics.get("total_attempts", 0)
    accuracy = analytics.get("overall_accuracy", 0)
    weak_topics = analytics.get("weak_topics", [])

    # 1. No quiz attempts

    if total_attempts == 0:
        return [
            {
                "title": "Start Your Learning Journey",
                "description": (
                    "Complete your first quiz to receive "
                    "personalized study recommendations."
                ),
                "priority": "medium",
                "action": "quizzes",
            }
        ]

    # 2. Weak topic recommendations

    for topic in weak_topics[:3]:
        recommendations.append(
            {
                "title": f"Revise {topic['topic']}",
                "description": (
                    f"Your accuracy in {topic['topic']} "
                    f"({topic['subject']}) is "
                    f"{topic['accuracy']}%. "
                    "Review the concepts and practise "
                    "additional questions."
                ),
                "priority": "high",
                "action": "revision",
            }
        )

    # 3. Insufficient performance data

    if analytics.get("total_questions", 0) < 5:
        recommendations.append(
            {
                "title": "Build Your Learning Profile",
                "description": (
                    "Complete more quizzes to receive "
                    "more reliable recommendations."
                ),
                "priority": "medium",
                "action": "quizzes",
            }
        )

    # 4. Overall accuracy recommendations

    elif accuracy < 60:
        recommendations.append(
            {
                "title": "Strengthen Your Fundamentals",
                "description": (
                    "Review basic concepts and practise "
                    "easy-level questions before moving "
                    "to advanced topics."
                ),
                "priority": "high",
                "action": "quizzes",
            }
        )

    elif accuracy < 80:
        recommendations.append(
            {
                "title": "Improve Your Understanding",
                "description": (
                    "Review incorrect answers and "
                    "practise medium-level questions."
                ),
                "priority": "medium",
                "action": "quizzes",
            }
        )

    else:
        recommendations.append(
            {
                "title": "Challenge Yourself",
                "description": (
                    "Try harder questions to deepen "
                    "your understanding."
                ),
                "priority": "low",
                "action": "quizzes",
            }
        )

    return recommendations