import os
import pandas as pd
from datetime import datetime

FILE_NAME = "progress.csv"


def save_progress(student_name, subject, readiness):

    new_data = pd.DataFrame([{
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "Student": student_name,
        "Subject": subject,
        "Readiness": readiness
    }])

    if os.path.exists(FILE_NAME):
        old = pd.read_csv(FILE_NAME)
        new_data = pd.concat([old, new_data], ignore_index=True)

    new_data.to_csv(FILE_NAME, index=False)


def load_progress(student_name):

    if not os.path.exists(FILE_NAME):
        return pd.DataFrame()

    df = pd.read_csv(FILE_NAME)

    return df[df["Student"] == student_name]