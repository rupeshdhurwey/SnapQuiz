
from uuid import UUID
from database import supabase_admin

def get_topic_performance(user_id: str) -> list[dict]:

    user_id = str(UUID(user_id))

    topic_groups = {}
    page_size = 500
    offset = 0

    while True:

        response = (
            supabase_admin
            .table("attempt_answers")
            .select(
                "attempt_id,question_id,is_correct,"
                "quiz_attempts!inner(user_id),"
                "questions(topic,quizzes(notes(subject)))"
            )
            .eq("quiz_attempts.user_id", user_id)
            .order("attempt_id")
            .order("question_id")
            .range(offset, offset + page_size - 1)
            .execute()
        )

        records = response.data or []

        for answer in records:

            question = answer.get("questions") or {}
            quiz = question.get("quizzes") or {}
            note = quiz.get("notes") or {}

            topic = (
                question.get("topic") or "General"
            ).strip() or "General"

            subject = (
                note.get("subject") or "Uncategorized"
            ).strip() or "Uncategorized"

            key = (
                subject.casefold(),
                topic.casefold(),
            )

            if key not in topic_groups:

                topic_groups[key] = {
                    "subject": subject,
                    "topic": topic,
                    "attempted": 0,
                    "correct": 0,
                }

            group = topic_groups[key]

            group["attempted"] += 1

            if answer.get("is_correct") is True:
                group["correct"] += 1

        if len(records) < page_size:
            break

        offset += page_size

    topic_performance = []

    for index, group in enumerate(
        topic_groups.values(), start=1
    ):

        attempted = group["attempted"]
        correct = group["correct"]

        accuracy = round(
            correct / attempted * 100, 2
        )

        if attempted < 5:
            status = "Insufficient Data"

        elif accuracy >= 80:
            status = "Strong"

        elif accuracy >= 60:
            status = "Improving"

        else:
            status = "Needs Practice"

        topic_performance.append({
            "id": index,
            "subject": group["subject"],
            "topic": group["topic"],
            "attempted": attempted,
            "correct": correct,
            "accuracy": accuracy,
            "status": status,
        })

    topic_performance.sort(
        key=lambda item: item["accuracy"]
    )

    return topic_performance


def get_user_analytics(user_id: str) -> dict:

    user_id = str(UUID(user_id))

    attempts = []
    page_size = 500
    offset = 0

    # Fetch all attempts using pagination
    while True:

        response = (
            supabase_admin
            .table("quiz_attempts")
            .select(
                "id,score,total_questions,"
                "correct_answers,completed_at,"
                "quizzes(difficulty,notes(subject))"
            )
            .eq("user_id", user_id)
            .order("completed_at", desc=True)
            .order("id", desc=True)
            .range(offset, offset + page_size - 1)
            .execute()
        )

        records = response.data or []

        attempts.extend(records)

        if len(records) < page_size:
            break

        offset += page_size

    # Calculate statistics
    total_attempts = len(attempts)

    total_questions = sum(
        attempt["total_questions"]
        for attempt in attempts
    )

    correct_answers = sum(
        attempt["correct_answers"]
        for attempt in attempts
    )

    scores = [
        float(attempt["score"])
        for attempt in attempts
    ]

    average_score = (
        round(sum(scores) / total_attempts, 2)
        if total_attempts > 0
        else 0
    )

    best_score = max(scores, default=0)

    overall_accuracy = (
        round(
            correct_answers / total_questions * 100,
            2
        )
        if total_questions > 0
        else 0
    )


    # Difficulty-wise performance

    difficulty_performance = []

    for level in ["Easy", "Medium", "Hard"]:

        level_attempts = [
            attempt
            for attempt in attempts
            if (
                (attempt.get("quizzes") or {})
                .get("difficulty", "")
                .lower()
                == level.lower()
            )
        ]

        level_total = len(level_attempts)

        level_average = (
            round(
                sum(
                    float(attempt["score"])
                    for attempt in level_attempts
                ) / level_total,
                2
            )
            if level_total > 0
            else None
        )

        difficulty_performance.append({
            "difficulty": level,
            "total_attempts": level_total,
            "average_score": level_average,
        })
    
    # Subject-wise performance

    subject_groups = {}

    for attempt in attempts:

        quiz = attempt.get("quizzes") or {}
        note = quiz.get("notes") or {}

        subject = (
            note.get("subject") or "Uncategorized"
        ).strip() or "Uncategorized"

        subject_key = subject.casefold()

        if subject_key not in subject_groups:

            subject_groups[subject_key] = {
                "subject": subject,
                "total_attempts": 0,
                "total_questions": 0,
                "correct_answers": 0,
                "total_score": 0,
            }

        group = subject_groups[subject_key]

        group["total_attempts"] += 1

        group["total_questions"] += (
            attempt["total_questions"]
        )

        group["correct_answers"] += (
            attempt["correct_answers"]
        )

        group["total_score"] += float(
            attempt["score"]
        )

    # Calculate subject statistics

    subject_performance = []

    for group in subject_groups.values():

        subject_average_score = round(
            group["total_score"] /
            group["total_attempts"],
            2
        )

        accuracy = (
            round(
                group["correct_answers"] /
                group["total_questions"] * 100,
                2
            )
            if group["total_questions"] > 0
            else None
        )

        subject_performance.append({
            "subject": group["subject"],
            "total_attempts": group["total_attempts"],
            "total_questions": group["total_questions"],
            "correct_answers": group["correct_answers"],
            "average_score": subject_average_score,
            "accuracy": accuracy,
        })

    subject_performance.sort(
        key=lambda item: item["subject"].casefold()
    )

        # Topic-wise performance
    topic_performance = get_topic_performance(user_id)

        # Identify weak topics
    weak_topics = [
        topic
        for topic in topic_performance
        if topic["status"] == "Needs Practice"
    ]

    # Prioritize lowest accuracy
    weak_topics.sort(
        key=lambda item: item["accuracy"]
    )



    # Latest 30 attempts for performance chart
    performance_trend = [
        {
            "attempt_id": attempt["id"],
            "score": float(attempt["score"]),
            "completed_at": attempt["completed_at"],
        }
        for attempt in reversed(attempts[:30])
    ]

    return {
        "total_attempts": total_attempts,
        "average_score": average_score,
        "best_score": best_score,
        "total_questions": total_questions,
        "correct_answers": correct_answers,
        "incorrect_answers": (
            total_questions - correct_answers
        ),
        "overall_accuracy": overall_accuracy,
        "performance_trend": performance_trend,
        "difficulty_performance": difficulty_performance,
        "subject_performance": subject_performance,
        "topic_performance": topic_performance,
        "weak_topics": weak_topics,
    }
