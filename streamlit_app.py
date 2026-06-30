import streamlit as st

st.set_page_config(
    page_title="Second Brain AI",
    page_icon="🧠",
    layout="wide"
)

st.title("🧠 Second Brain AI")
st.write("Welcome to Second Brain AI!")

uploaded_file = st.file_uploader(
    "Upload a document",
    type=["pdf", "docx", "txt", "pptx"]
)

if uploaded_file:
    st.success(f"Uploaded: {uploaded_file.name}")

question = st.text_input("Ask a question about the uploaded document")

if st.button("Ask"):
    st.info("Connect your existing backend logic here.")