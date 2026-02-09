import pandas as pd

GROUPS_PATH = "data/groups.csv"

def authenticate(first, last, student_id):
    df = pd.read_csv(GROUPS_PATH)

    row = df[df["student_id"] == int(student_id)]
    if row.empty:
        return None

    return int(row.iloc[0]["group"])
