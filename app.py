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

if "demographics_complete" not in st.session_state:
    st.session_state.demographics_complete = False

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

# ---------- Demographics Collection ----------

if not st.session_state.demographics_complete:

    st.subheader("Additional Information")

    with st.form("demographics_form"):

        age = st.number_input(
            "Age",
            min_value=10,
            max_value=100,
            step=1
        )

        education = st.selectbox(
            "Highest education background",
            [
                "High School",
                "Some College",
                "Associate's Degree",
                "Bachelor's Degree",
                "Master's Degree",
                "Doctorate",
                "Other"
            ]
        )

        accommodations = st.text_area(
            "Do you require any learning accommodations? (e.g., dyslexia, visual impairment, etc.)",
            placeholder="Optional"
        )

        submitted = st.form_submit_button("Save and Continue")

    if submitted:
        st.session_state.student["age"] = age
        st.session_state.student["education"] = education
        st.session_state.student["accommodations"] = accommodations

        st.session_state.demographics_complete = True
        st.success("Information saved.")
        st.rerun()

    st.stop()