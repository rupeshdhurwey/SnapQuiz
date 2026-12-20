import json
from uuid import uuid4

from database import supabase_admin
from services.analytics_service import get_user_analytics


def test_topic_analytics():

    response = (
        supabase_admin
        .table("quiz_attempts")
        .select("user_id")
        .limit(1)
        .execute()
    )

    if not response.data:
        raise AssertionError("No quiz attempts found")

    user_id = response.data[0]["user_id"]

    analytics = get_user_analytics(user_id)

    topics = analytics["topic_performance"]

    print("\nTopic-wise Analytics:\n")

    print(json.dumps(
        topics,
        indent=4,
        ensure_ascii=False
    ))

    assert len(topics) > 0

    for topic in topics:

        attempted = topic["attempted"]
        correct = topic["correct"]
        accuracy = topic["accuracy"]

        assert attempted > 0
        assert 0 <= correct <= attempted
        assert 0 <= accuracy <= 100

        expected_accuracy = round(
            correct / attempted * 100, 2
        )

        assert accuracy == expected_accuracy

        if attempted < 5:
            expected_status = "Insufficient Data"

        elif accuracy >= 80:
            expected_status = "Strong"

        elif accuracy >= 60:
            expected_status = "Improving"

        else:
            expected_status = "Needs Practice"

        assert topic["status"] == expected_status

    assert sum(
        topic["attempted"] for topic in topics
    ) == analytics["total_questions"]

    assert sum(
        topic["correct"] for topic in topics
    ) == analytics["correct_answers"]

    # Test user without quiz attempts
    empty_analytics = get_user_analytics(str(uuid4()))

    assert empty_analytics["topic_performance"] == []

    print("\nAll topic analytics tests passed!")


if __name__ == "__main__":
    test_topic_analytics()