import streamlit as st
from utils.api import upload_pdfs

def render_uploader():
    st.sidebar.header("Upload Medical documents (.pdf)")
    uploaded_files = st.sidebar.file_uploader("Choose PDFs", type="pdf", accept_multiple_files=True)
    if st.sidebar.button("Upload & Process") and uploaded_files:
        response = upload_pdfs(uploaded_files)
        if response.status_code == 200:
            st.sidebar.success(f"Processed {len(uploaded_files)} documents")
        else:
            st.sidebar.error("Failed to upload or process documents.")