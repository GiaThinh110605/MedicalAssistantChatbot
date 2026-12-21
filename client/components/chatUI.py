from utils.api import ask_question
import streamlit as st

def render_ui():
    st.subheader("Chat with our Medical Assistant")
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    for message in st.session_state.messages:
        st.chat_message(message["role"]).markdown(message["content"])
    
    user_input = st.chat_input("Ask a question")
    if user_input:
        st.chat_message("user").markdown(user_input)
        st.session_state.messages.append({"role":"user", "content":user_input})

        response = ask_question(user_input)
        if response and response.status_code == 200:
            data = response.json()
            answer = data.get("answer") or data.get("response", "")
            sources = data.get("sources", [])
            st.chat_message("assistant").markdown(answer)
            st.session_state.messages.append({"role":"assistant", "content":answer})
        else:
            st.error("Failed to get response from assistant")