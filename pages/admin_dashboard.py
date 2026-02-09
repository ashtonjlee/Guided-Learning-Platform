import streamlit as st
import pandas as pd

if not st.session_state.authenticated:
    st.stop()

st.title("Admin Dashboard")

if st.text_input("Admin password", type="password") != "secret":
    st.stop()

pre = pd.read_csv("data/logs/pre_quiz.csv")
post = pd.read_csv("data/logs/post_quiz.csv")

st.metric("Pre-Quiz Completed", pre["id"].nunique())
st.metric("Post-Quiz Completed", post["id"].nunique())

st.download_button(
    "Download All Logs",
    data=open("data/logs/interactions.csv").read(),
    file_name="interactions.csv"
)
