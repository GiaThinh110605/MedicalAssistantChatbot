import streamlit as st

def render_history_download():
    if st.session_state.messages:
        chat_text = "\n\n".join(f"{m['role']}: {m['content']}" for m in st.session_state.messages)
        st.download_button(
            "Download Chat History",
            data=chat_text,
            file_name="Medical_assistant_chat_history.txt",
            mime="text/plain",
        )