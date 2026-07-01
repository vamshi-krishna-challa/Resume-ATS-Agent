import streamlit as st
from src.jd_parser import extract_jd_keywords
from src.ats_scorer import ats_keyword_score
from src.resume_tailor import generate_tailoring_suggestions

st.title("Resume ATS Agent")
st.write("Compare your resume with a job description and receive truthful ATS-alignment suggestions.")

resume_text = st.text_area("Paste resume text")
jd_text = st.text_area("Paste job description")

if st.button("Analyze Resume"):
    keywords = extract_jd_keywords(jd_text)
    result = ats_keyword_score(resume_text, keywords)
    st.subheader("ATS Keyword Alignment")
    st.json(result)
    st.subheader("Tailoring Suggestions")
    st.write(generate_tailoring_suggestions(result["missing"]))
