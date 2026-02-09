import streamlit as st
from llm import build_system_prompt, call_llm
from logger import log_interaction

# ---------- Access control ----------
if not st.session_state.get("authenticated", False):
    st.stop()

if not st.session_state.progress["pre_quiz"]:
    st.warning("Please complete the pre-quiz before continuing.")
    st.stop()


st.title("Learning Module")

cfg = st.session_state.condition
system_prompt = build_system_prompt(cfg, st.session_state.hobby)

if "chat" not in st.session_state:
    st.session_state.chat = []

user_input = st.chat_input("Ask a question")

if user_input:
    response = call_llm(
        llm=cfg["llm"],
        system_prompt=system_prompt,
        messages=st.session_state.chat,
        user_input=user_input
    )

    st.session_state.chat.append(
        {"user": user_input, "assistant": response}
    )

    log_interaction(
        student=st.session_state.student,
        user=user_input,
        assistant=response
    )

    # mark learning as started
    st.session_state.progress["learning"] = True


for msg in st.session_state.chat:
    st.chat_message("user").write(msg["user"])
    st.chat_message("assistant").write(msg["assistant"])


# ---------- Image generation ----------
if cfg["image_access"]:
    if st.button("Generate Image"):
        st.info("Image generation placeholder")
