# ===============================
# AI Exam Strategy Optimizer
# ===============================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import heapq
import joblib


from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# For reproducibility
np.random.seed(42)

# --------------------------------
# STEP 1: Create synthetic dataset
# --------------------------------

topics = [
    "Algebra", "Calculus", "Probability",
    "Motion", "Electricity", "Optics",
    "Organic", "Inorganic", "Physical"
]

rows = []

for student_id in range(1, 151):  # 150 students
    for topic in topics:          # one row per topic
        hours_studied = np.random.randint(1, 10)
        quiz_score = np.random.randint(35, 100)
        days_since_revision = np.random.randint(1, 15)
        confidence = np.random.randint(1, 11)
        difficulty = np.random.randint(1, 6)

        mastery_score = (
            0.35 * quiz_score +
            6.0 * hours_studied +
            3.0 * confidence -
            2.5 * days_since_revision -
            4.0 * difficulty +
            np.random.normal(0, 8)
        )

        mastered = 1 if mastery_score >= 55 else 0

        rows.append([
            student_id, topic, hours_studied, quiz_score,
            days_since_revision, confidence, difficulty, mastered
        ])

df = pd.DataFrame(rows, columns=[
    "student_id", "topic", "hours_studied", "quiz_score",
    "days_since_revision", "confidence", "difficulty", "mastered"
])

df.to_csv("data/student_dataset.csv", index=False)
print("Dataset saved successfully!")

print("First 5 rows:")
print(df.head())

print("\nDataset shape:", df.shape)
print("\nMastery distribution:")
print(df["mastered"].value_counts())

print("\nSummary statistics:")
print(df.describe())

# --------------------------------
# STEP 2: Visualize class distribution
# --------------------------------

mastery_counts = df["mastered"].value_counts().sort_index()

plt.figure(figsize=(6, 4))
plt.bar(["Not Mastered", "Mastered"], mastery_counts.values, color=["tomato", "seagreen"])
plt.title("Class Distribution")
plt.ylabel("Count")
plt.show()

# --------------------------------
# STEP 3: Encode categorical column
# --------------------------------

df_encoded = pd.get_dummies(df, columns=["topic"], drop_first=True)

X = df_encoded.drop(columns=["student_id", "mastered"])
y = df_encoded["mastered"]

print(X.columns)
# --------------------------------
# STEP 4: Train-test split
# --------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# --------------------------------
# STEP 5: Train ML model
# --------------------------------

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
joblib.dump(model, "models/random_forest.pkl")
print("Model saved successfully!")

# --------------------------------
# STEP 6: Evaluate model
# --------------------------------

y_pred = model.predict(X_test)

print("\nModel Accuracy:", accuracy_score(y_test, y_pred))
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# --------------------------------
# STEP 7: Create one student profile
# --------------------------------

student_profile = pd.DataFrame({
    "topic": topics,
    "hours_studied": [3, 2, 4, 5, 2, 1, 3, 4, 2],
    "quiz_score": [55, 48, 62, 70, 45, 40, 58, 66, 50],
    "days_since_revision": [5, 8, 4, 3, 9, 10, 6, 5, 7],
    "confidence": [5, 4, 6, 7, 3, 2, 5, 6, 4],
    "difficulty": [3, 5, 4, 2, 5, 4, 3, 2, 4]
})

student_profile["student_id"] = 999

print("\nStudent profile:")
print(student_profile)

# --------------------------------
# STEP 8: Encode student profile
# --------------------------------

student_encoded = pd.get_dummies(student_profile, columns=["topic"])
student_encoded = student_encoded.reindex(columns=X.columns, fill_value=0)

# --------------------------------
# STEP 9: Predict mastery probability and risk
# --------------------------------

prob_mastered = model.predict_proba(student_encoded)[:, 1]
student_profile["prob_mastered"] = prob_mastered
student_profile["risk_score"] = 1 - student_profile["prob_mastered"]

risk_df = student_profile.sort_values("risk_score", ascending=False)

print("\nPredicted risk by topic:")
print(risk_df[["topic", "prob_mastered", "risk_score", "confidence", "difficulty"]])

# --------------------------------
# STEP 10: Plot risk scores
# --------------------------------

plt.figure(figsize=(10, 5))
plt.bar(risk_df["topic"], risk_df["risk_score"], color="orange")
plt.title("Predicted Risk by Topic")
plt.ylabel("Risk Score")
plt.xticks(rotation=45)
plt.show()

# --------------------------------
# STEP 11: Build revision planner
# --------------------------------

def build_revision_plan(topic_df, total_hours=10):
    pq = []

    # Put all topics into priority queue
    for _, row in topic_df.iterrows():
        gain = row["risk_score"] * row["difficulty"] * 10
        cost = max(1, 6 - row["confidence"])
        efficiency = gain / cost

        # Push negative efficiency because heapq is min-heap
        heapq.heappush(
            pq,
            (-efficiency, row["topic"], gain, cost, row["risk_score"])
        )

    selected = []
    used_hours = 0
    total_gain = 0

    # Pick best topics until time is full
    while pq and used_hours < total_hours:
        neg_eff, topic, gain, cost, risk = heapq.heappop(pq)

        if used_hours + cost <= total_hours:
            selected.append({
                "topic": topic,
                "hours_allocated": cost,
                "expected_gain": round(gain, 2),
                "risk_score": round(risk, 3),
                "efficiency": round(-neg_eff, 2)
            })
            used_hours += cost
            total_gain += gain

    return pd.DataFrame(selected), used_hours, total_gain

# --------------------------------
# STEP 12: Generate final revision plan
# --------------------------------

plan_df, used_hours, total_gain = build_revision_plan(risk_df, total_hours=10)

print("\nFinal Revision Plan:")
print(plan_df)

print("\nUsed Hours:", used_hours)
print("Expected Total Gain:", round(total_gain, 2))

# --------------------------------
# STEP 13: Plot selected topics
# --------------------------------

plt.figure(figsize=(10, 5))
plt.bar(plan_df["topic"], plan_df["expected_gain"], color="royalblue")
plt.title("Chosen Revision Topics and Expected Gain")
plt.ylabel("Expected Gain")
plt.xticks(rotation=45)
plt.show()