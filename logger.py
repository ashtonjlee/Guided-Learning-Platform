import pandas as pd
from datetime import datetime

def append_row(path, row):
    df = pd.DataFrame([row])
    df.to_csv(path, mode="a", header=not pd.io.common.file_exists(path), index=False)

def log_pre_quiz(student, answers):
    append_row(
        "data/logs/pre_quiz.csv",
        {
            **student,
            "timestamp": datetime.now(),
            **answers
        }
    )

def log_interaction(student, user, assistant):
    append_row(
        "data/logs/interactions.csv",
        {
            **student,
            "timestamp": datetime.now(),
            "user": user,
            "assistant": assistant
        }
    )
