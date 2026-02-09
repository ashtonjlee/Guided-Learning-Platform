import streamlit as st
import numpy as np

if not st.session_state.progress["learning"]:
    st.warning("Please complete the learning module first.")
    st.stop()

st.set_page_config(page_title="Post-Learning Quiz", page_icon="📝")

st.markdown("# Post-Learning Quiz")
st.sidebar.header("Post-Learning Quiz")