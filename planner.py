def generate_study_plan(topic_results):
    """
    topic_results:
    [
        {
            "topic": "Calculus",
            "probability": 0.35,
            "status": "🔴 Weak"
        },
        ...
    ]
    """

    # Sort topics by mastery probability (lowest first)
    sorted_topics = sorted(
        topic_results,
        key=lambda x: x["probability"]
    )

    study_plan = []

    for topic in sorted_topics:

        p = topic["probability"]

        if p < 0.30:
            hours = 2

        elif p < 0.60:
            hours = 1.5

        else:
            hours = 1

        study_plan.append({
            "topic": topic["topic"],
            "probability": p,
            "status": topic["status"],
            "study_time": hours
        })

    return study_plan
def overall_readiness(topic_results):

    if len(topic_results) == 0:
        return 0

    total = sum(t["probability"] for t in topic_results)

    return (total / len(topic_results)) * 100

def generate_recommendation(readiness):

    if readiness >= 80:
        return "Excellent preparation. Focus on revision and mock tests."

    elif readiness >= 60:
        return "Good preparation. Strengthen weaker topics."

    elif readiness >= 40:
        return "Moderate preparation. Increase daily study time."

    else:
        return "Focus on fundamentals and prioritize weak topics."
def generate_daily_schedule(study_plan, daily_hours):

    total_priority = sum(item["study_time"] for item in study_plan)

    schedule = []

    for item in study_plan:

        allocated = round(
            (item["study_time"] / total_priority) * daily_hours,
            1
        )

        schedule.append({

            "topic": item["topic"],

            "allocated_hours": allocated

        })

    return schedule  