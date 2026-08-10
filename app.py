import streamlit as st
from agent import ResumeScreener

st.set_page_config(
    page_title="AI Resume Screener",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Screener")
st.write("Compare a Resume with a Job Description using AI.")

st.divider()

resume = st.text_area(
    "📄 Paste Resume",
    height=300,
    placeholder="Paste the candidate's resume here..."
)

jd = st.text_area(
    "💼 Paste Job Description",
    height=300,
    placeholder="Paste the job description here..."
)

if st.button("🔍 Analyze Resume", use_container_width=True):

    if not resume.strip() or not jd.strip():
        st.warning("Please enter both the Resume and Job Description.")
    else:
        with st.spinner("Analyzing..."):
            try:
                agent = ResumeScreener()
                result = agent.screen(resume, jd)

                st.success("Analysis Complete!")

                st.markdown("## 📊 Screening Report")
                st.markdown(result)

            except Exception as e:
                st.error(f"Error: {e}")