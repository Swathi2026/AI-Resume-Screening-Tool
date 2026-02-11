import streamlit as st
from scripts.pipeline import process_resume

st.title("AI Resume Screening Tool")

job_desc = st.text_area("Paste Job Description")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type="pdf")

if uploaded_file and job_desc:
    with open("temp.pdf", "wb") as f:
        f.write(uploaded_file.read())

    result = process_resume("temp.pdf", job_desc)

    st.subheader("Extracted Skills")
    st.write(result["skills"])

    st.subheader("Similarity Score")
    st.write(result["similarity"])

    st.subheader("Final Candidate Score")
    st.success(result["score"])
