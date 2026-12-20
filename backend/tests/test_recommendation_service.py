from services.recommendation_service import (
    generate_recommendations,
)


def test_no_attempts():
    analytics = {
        "total_attempts": 0,
    }

    result = generate_recommendations(analytics)

    assert len(result) == 1
    assert result[0]["action"] == "quizzes"


def test_insufficient_data():
    analytics = {
        "total_attempts": 1,
        "total_questions": 3,
        "overall_accuracy": 100,
        "weak_topics": [],
    }

    result = generate_recommendations(analytics)

    assert result[0]["title"] == "Build Your Learning Profile"


def test_low_accuracy():
    analytics = {
        "total_attempts": 5,
        "total_questions": 20,
        "overall_accuracy": 40,
        "weak_topics": [],
    }

    result = generate_recommendations(analytics)

    assert result[0]["priority"] == "high"
    assert result[0]["title"] == "Strengthen Your Fundamentals"


def test_medium_accuracy():
    analytics = {
        "total_attempts": 5,
        "total_questions": 20,
        "overall_accuracy": 70,
        "weak_topics": [],
    }

    result = generate_recommendations(analytics)

    assert result[0]["priority"] == "medium"
    assert result[0]["title"] == "Improve Your Understanding"


def test_high_accuracy():
    analytics = {
        "total_attempts": 5,
        "total_questions": 20,
        "overall_accuracy": 90,
        "weak_topics": [],
    }

    result = generate_recommendations(analytics)

    assert result[0]["priority"] == "low"
    assert result[0]["title"] == "Challenge Yourself"


def test_weak_topic():
    analytics = {
        "total_attempts": 5,
        "total_questions": 20,
        "overall_accuracy": 50,
        "weak_topics": [
            {
                "topic": "Computer Memory",
                "subject": "Computer Science",
                "accuracy": 40,
            }
        ],
    }

    result = generate_recommendations(analytics)

    assert result[0]["title"] == "Revise Computer Memory"
    assert result[0]["priority"] == "high"
    assert result[0]["action"] == "revision"
    assert len(result) == 2