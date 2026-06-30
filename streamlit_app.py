import streamlit as st

st.set_page_config(page_title="Second Brain AI", page_icon="🧠", layout="wide")

st.title("🧠 Second Brain AI")
st.write("Upload a document and ask questions from it.")

uploaded_file = st.file_uploader(
    "Upload PDF, PPTX, or TXT",
    type=["pdf", "pptx", "txt"]
)

if uploaded_file:
    st.success(f"Uploaded: {uploaded_file.name}")
    st.info("Now connect your existing parser/RAG logic here.")