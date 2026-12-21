import streamlit as st
from components.upload import render_uploader
from components.chatUI import render_ui
from components.history_download import render_history_download


st.set_page_config(
    page_title="Medical Assistant Chatbot",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="auto"
)
st.title("Medical Assistant Chatbot")

render_uploader()
render_ui()
render_history_download()

