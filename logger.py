import os
import pandas as pd
from datetime import datetime
import streamlit as st


# ---------- Utility: Ensure directory exists ----------
def ensure_directory(path):
    directory = os.path.dirname(path)
    if not os.path.exists(directory):
        os.makedirs(directory)


# ---------- Utility: Standardized timestamp ----------
def get_timestamp():
    return datetime.now().isoformat()


# ---------- Utility: Enrich row with condition metadata ----------
def enrich_with_condition(student):
    cfg = st.session_state.get("condition", {})

    return {
        **student,
        "llm": cfg.get("llm"),
        "personality": cfg.get("personality"),
        "image_access": cfg.get("image_access"),
        "personalization": cfg.get("personalization"),
        "hobby": st.session_state.get("hobby"),
    }


# ---------- Core CSV appender ----------
def append_row(path, row):
    ensure_directory(path)

    df = pd.DataFrame([row])

    file_exists = os.path.isfile(path)

    df.to_csv(
        path,
        mode="a",
        header=not file_exists,
        index=False
    )


# ---------- Pre Quiz Logger ----------
def log_pre_quiz(student, answers):
    row = {
        **enrich_with_condition(student),
        "timestamp": get_timestamp(),
        "event": "pre_quiz",
        **answers
    }

    append_row("data/logs/pre_quiz.csv", row)


# ---------- Post Quiz Logger ----------
def log_post_quiz(student, answers):
    row = {
        **enrich_with_condition(student),
        "timestamp": get_timestamp(),
        "event": "post_quiz",
        **answers
    }

    append_row("data/logs/post_quiz.csv", row)


# ---------- Interaction Logger ----------
def log_interaction(student, user, assistant):
    row = {
        **enrich_with_condition(student),
        "timestamp": get_timestamp(),
        "event": "interaction",
        "user_message": user,
        "assistant_response": assistant
    }

    append_row("data/logs/interactions.csv", row)