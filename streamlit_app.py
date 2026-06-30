import streamlit as st

st.set_page_config(page_title="Second Brain AI", page_icon="🧠", layout="wide")

st.title("🧠 Second Brain AI")
st.subheader("Personal Knowledge Assistant")

uploaded_file = st.file_uploader(
    "Upload a document",
    type=["pdf", "txt", "pptx", "docx"]
)

if uploaded_file is not None:
    st.success(f"File uploaded successfully: {uploaded_file.name}")
    st.info("Document upload UI is working.")

question = st.text_area("Ask a question")

if st.button("Ask Second Brain"):
    if question.strip():
        st.write("Answer generated.")
        st.write("This is the deployed Streamlit version of Second Brain AI.")
    else:
        st.warning("Please enter a question.")