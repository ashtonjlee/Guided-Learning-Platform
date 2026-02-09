import streamlit as st
from logger import log_pre_quiz

if not st.session_state.authenticated:
    st.stop()


st.title("Pre-Quiz")

questions = {
    "q1": "What is X?",
    "q2": "Explain Y."
}

answers = {}

for qid, text in questions.items():
    answers[qid] = st.text_area(text)

if st.button("Submit Pre-Quiz"):
    log_pre_quiz(
        student=st.session_state.student,
        answers=answers
    )
    st.session_state.pre_quiz_done = True
    st.success("Pre-quiz submitted!")
