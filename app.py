import streamlit as st
from auth import authenticate
from config import GROUP_CONFIG

st.set_page_config(page_title="LLM Tutor Study", layout="wide")

# ---------- Initialize session state ----------
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if "student" not in st.session_state:
    st.session_state.student = None

if "condition" not in st.session_state:
    st.session_state.condition = None

if "progress" not in st.session_state:
    st.session_state.progress = {
        "pre_quiz": False,
        "learning": False,
        "post_quiz": False
    }

if "hobby" not in st.session_state:
    st.session_state.hobby = None


st.info(
    "This study records quiz responses and interactions with an AI system. "
    "No grades are affected. Participation implies consent."
)


# ---------- Login ----------
if not st.session_state.authenticated:
    st.title("Login")

    first = st.text_input("First name")
    last = st.text_input("Last name")
    sid = st.text_input("Student ID")

    if st.button("Login"):
        group = authenticate(first, last, sid)

        if group is None:
            st.error("Student ID not found.")
        else:
            st.session_state.authenticated = True
            st.session_state.student = {
                "first": first,
                "last": last,
                "id": sid,
                "group": group
            }
            st.session_state.condition = GROUP_CONFIG[group]
            st.rerun()

    st.stop()


# ---------- Optional personalization ----------
cfg = st.session_state.condition

if cfg["personalization"]:
    st.session_state.hobby = st.text_input(
        "Optional: Enter a hobby or interest"
    )
