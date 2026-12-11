import streamlit as st
import os
from tools.career_pipeline import analyze_candidate
from tools.resume_tool import extract_resume_text
from tools.skill_extractor import extract_skills
from tools.skill_gap_tool import find_missing_skills
from tools.decision_tool import career_verdict
from tools.roadmap_tool import generate_roadmap

st.set_page_config(
    page_title="HireBridge AI",
    page_icon="💼",
    layout="wide"
)

st.title("💼 HireBridge AI")
st.subheader("AI Career Decision Agent")

st.write("Upload your resume and discover your career readiness.")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

if uploaded_file:

    os.makedirs("uploads", exist_ok=True)
    file_path = f"uploads/{uploaded_file.name}"

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("✅ Resume uploaded successfully!")

if st.button("Analyze Resume"):

        if not uploaded_file:
           st.warning("Please upload a PDF resume first.")
        st.stop()

    result = analyze_candidate(file_path, "Data Scientist")

    st.header("Career Readiness Report")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
        "✅ Skills Found",
        len(result["skills"])
    )

    with col2:
        st.metric(
        "❌ Missing Skills",
        len(result["missing_skills"])
    )

    with col3:
        st.metric(
        "🎯 Readiness",
        f"{result['readiness_score']}%"
    )

    st.subheader("Career Verdict")

    st.metric(
    "Career Readiness Score",
    f"{result['readiness_score']}/100"
    )
    st.progress(result["readiness_score"] / 100)
    st.success(result["verdict"])

    col1, col2 = st.columns(2)
    with col1:
        st.subheader("✅ Skills Found")
        for skill in result["skills"]:
            st.write(f"• {skill}")
    with col2:
        st.subheader("❌ Missing Skills")
        for skill, weight in result["missing_skills"].items():
            st.write(f"• {skill} (Priority: {weight})")

        st.subheader("Learning Roadmap")

        for step in result["roadmap"]:
            st.write(step)

    st.header("🧑‍💼 Recruiter Diagnostic")

    diagnostic = result.get("recruiter_diagnostic", {})

    if "error" in diagnostic:
        st.error(diagnostic["error"])
        st.text(diagnostic.get("raw_response", ""))
    else:
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Profile Score", f'{diagnostic.get("profile_score", "N/A")}/100')
        with col2:    
            st.metric("ATS Score", f'{diagnostic.get("ats_score", "N/A")}/100')


    st.subheader("📌 Recruiter Decision")
    st.markdown("### 🟡 Recruiter Recommendation")
    recommendation = diagnostic.get("recommendation", {})
    decision = recommendation.get("decision", "")
    reason = recommendation.get("reason", "")
    
    if decision == "Ready to Apply":
        st.success(decision)

    elif decision == "Apply After Resume Improvements":
        st.warning(decision)

    elif decision == "Strengthen Profile Before Applying":
        st.error(decision)
    
    else:
        st.info(decision)
    
    st.markdown("**Reason**")
    st.write(reason)

    st.subheader("✅ Strengths")
    for item in diagnostic.get("strengths", []):
        st.success(item)

    st.subheader("⚠ Resume Problems")
    for item in diagnostic.get("resume_problems", []):
        st.warning(item)

    st.subheader("🔥 Highest-Leverage Fix")
    st.info(diagnostic.get("highest_leverage_fix", "No recommendation available."))

        

 
