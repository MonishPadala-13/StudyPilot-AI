import joblib
import pandas as pd

# Load trained model
model = joblib.load("models/random_forest.pkl")


def create_input_dataframe(
    hours,
    quiz,
    revision,
    confidence,
    difficulty,
    topic
):
    """
    Create input in the exact format expected by the model.
    """

    data = {
        "hours_studied": hours,
        "quiz_score": quiz,
        "days_since_revision": revision,
        "confidence": confidence,
        "difficulty": difficulty,

        "topic_Calculus": 0,
        "topic_Electricity": 0,
        "topic_Inorganic": 0,
        "topic_Motion": 0,
        "topic_Optics": 0,
        "topic_Organic": 0,
        "topic_Physical": 0,
        "topic_Probability": 0,
    }

    # Algebra is the base category (all zeros)

    if topic != "Algebra":
        data[f"topic_{topic}"] = 1

    return pd.DataFrame([data])


def predict_topic(
    hours,
    quiz,
    revision,
    confidence,
    difficulty,
    topic
):

    X = create_input_dataframe(
        hours,
        quiz,
        revision,
        confidence,
        difficulty,
        topic
    )

    prediction = model.predict(X)[0]

    probability = model.predict_proba(X)[0][1]

    return prediction, probability

