import streamlit as st
import re
from collections import Counter
from data import CAREER_DATA, SALARY_DATA, JOB_ROLES
from resume_parser import extract_skills_from_text
from career_engine import calculate_gaps_and_score, generate_resume_feedback
from roadmap_generator import generate_personalized_roadmap
from pdf_parser import extract_text_from_pdf
from ai_advisor import generate_ai_advice
from ai_chatbot import get_ai_response

# Page Configuration
st.set_page_config(
    page_title="AI Career Mentor Agent",
    page_icon="🚀",
    layout="centered"
)

# Sidebar
st.sidebar.title("🎓 AI Career Mentor")
st.sidebar.write("Your Personal Career Guidance System")
st.sidebar.markdown("---")
st.sidebar.info(
    "Upload a resume, analyze skills, identify gaps, "
    "and receive a personalized career roadmap."
)

# Title
st.title("🚀 AI Career Mentor Agent")

st.write("""
Welcome to the AI Career Mentor Agent.

Upload a resume or enter your skills manually to target your dream career.
The engine will identify skill gaps and provide a personalized roadmap.
""")
JOB_DATABASE = {
    "Data Analyst": ["sql", "python", "pandas", "excel", "data science"],
    "Data Scientist": ["python", "machine learning", "deep learning", "pandas", "numpy"],
    "Web Developer": ["html", "css", "javascript", "react"],
    "Backend Developer": ["python", "flask", "django", "sql", "api"],
    "AI Engineer": ["python", "machine learning", "deep learning", "tensorflow"],
    "Software Engineer": ["python", "java", "c++", "git", "dsa"]
}
# =========================
# 📁 RESUME UPLOAD SECTION
# =========================
st.subheader("📁 Step 1: Submit Profile")

uploaded_file = st.file_uploader(
    "Upload Your Resume",
    type=["txt", "pdf"]
)

extracted_skills_str = ""
file_content = ""

# -------------------------
# Helper function (MUST be outside UI in full file)
# -------------------------
def analyze_resume_text(text):

    text = text.lower()

    skills_db = [
        "python", "java", "c++", "sql", "machine learning",
        "deep learning", "data science", "html", "css",
        "javascript", "react", "streamlit", "flask",
        "git", "github", "pandas", "numpy"
    ]

    found_skills = []
    missing_skills = []

    for skill in skills_db:
        if skill in text:
            found_skills.append(skill)
        else:
            missing_skills.append(skill)

    score = int((len(found_skills) / len(skills_db)) * 100)

    return score, found_skills[:5], missing_skills[:5]


# =========================
# MAIN LOGIC
# =========================
if uploaded_file is not None:

    try:

        # -------------------------
        # Extract Resume Text
        # -------------------------
        if uploaded_file.name.endswith(".pdf"):
            file_content = extract_text_from_pdf(uploaded_file)
        else:
            file_content = uploaded_file.read().decode("utf-8")

        # -------------------------
        # Skill Extraction
        # -------------------------
        detected_skills = extract_skills_from_text(file_content)

        if detected_skills:
            extracted_skills_str = ", ".join(detected_skills)
            st.success(f"Detected Skills: {extracted_skills_str}")
        else:
            st.warning("No known skills found in resume.")

        # =========================
        # 💼 JOB MATCHING
        # =========================
        if st.button("💼 Find Matching Jobs"):

            job_results = match_jobs(file_content)

            st.subheader("💼 Best Job Matches")

            for job in job_results[:5]:

                st.write(f"### {job['job']}")
                st.progress(job["score"] / 100)
                st.write(f"Match Score: {job['score']}%")

                if job["matched_skills"]:
                    st.write("✔ Matched Skills:")
                    for skill in job["matched_skills"]:
                        st.write("-", skill)
                else:
                    st.write("No matching skills found.")

                st.write("---")

        # =========================
        # 📊 RESUME SCORE ANALYSIS
        # =========================
        if st.button("📊 Analyze Resume Score"):

            score, strengths, weaknesses = analyze_resume_text(file_content)

            st.subheader("📊 Resume Score")
            st.metric(label="Score", value=f"{score}/100")

            st.subheader("💪 Strengths")
            if strengths:
                for s in strengths:
                    st.write("✔", s)
            else:
                st.write("No strong skills detected.")

            st.subheader("⚠ Skill Gaps")
            if weaknesses:
                for w in weaknesses:
                    st.write("✖", w)
            else:
                st.write("No major gaps detected.")

    except Exception as e:
        st.error(f"Error processing file: {e}")

    # ---------------------------
    # NEW: Job Matching System
    # ---------------------------

try:

    if st.button("💼 Find Matching Jobs"):

        job_results = match_jobs(file_content)

        st.subheader("💼 Best Job Matches")

        for job in job_results[:5]:  # top 5 jobs

            st.write(f"### {job['job']}")
            st.progress(job["score"] / 100)
            st.write(f"Match Score: {job['score']}%")

            if job["matched_skills"]:
                st.write("Matched Skills:")
                for s in job["matched_skills"]:
                    st.write("✔", s)
            else:
                st.write("No strong skill match found.")

            st.write("---")

    # ---------------------------
    # NEW: Resume Score Analyzer (SEPARATE BUTTON)
    # ---------------------------

    if st.button("📊 Analyze Resume Score"):

        score, strengths, weaknesses = analyze_resume_text(file_content)

        st.subheader("📊 Resume Score")
        st.metric(label="Score", value=f"{score}/100")

        st.subheader("💪 Strengths")
        if strengths:
            for s in strengths:
                st.write("✔", s)
        else:
            st.write("No strong matching skills found.")

        st.subheader("⚠ Weaknesses / Missing Skills")
        if weaknesses:
            for w in weaknesses:
                st.write("✖", w[:30])
        else:
            st.write("No major gaps detected.")

        st.subheader("💡 Recommendation")

        if score < 40:
            st.write("Focus on Python, SQL, and basic programming fundamentals.")
        elif score < 70:
            st.write("Improve Data Structures, ML basics, and project experience.")
        else:
            st.write("Great profile! Focus on advanced projects + internships.")

except Exception as e:
    st.error(f"Error processing file: {e}")
# Skills Input
user_input = st.text_input(
    "Verify / Modify Skills:",
    value=extracted_skills_str,
    placeholder="Python, SQL, HTML"
)

# Career Selection
career_choice = st.selectbox(
    "Select Your Career Goal:",
    list(CAREER_DATA.keys())
)

# Main Analysis Button
if st.button("Generate Career Strategy"):

    user_skills = [
        skill.strip()
        for skill in user_input.split(",")
        if skill.strip()
    ]

    analysis = calculate_gaps_and_score(
        user_skills,
        career_choice
    )

    skill_gaps = analysis["skill_gaps"]
    required_skills = analysis["required_skills"]
    score = analysis["score"]

    st.success("Analysis Complete!")

    # Target Analysis
    st.subheader("🎯 Target Profile Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.write(f"**Target Role:** {career_choice}")

    with col2:
        st.write(
            f"**Identified Gaps:** {len(skill_gaps)}"
        )

    # Score
    st.subheader("📈 Career Readiness Score")

    st.progress(score)

    st.write(
        f"Your Match Rating: **{score}%**"
    )

    # AI Advisor
    st.subheader("🤖 AI Career Advisor")

    advice = generate_ai_advice(
        career_choice,
        score,
        skill_gaps
    )

    st.info(advice)

    if score >= 80:
        st.balloons()

    # Career Level
    if score >= 80:
        level = "Job Ready 🚀"

    elif score >= 50:
        level = "Intermediate 📚"

    else:
        level = "Beginner 🌱"

    st.subheader("🎯 Career Readiness Level")
    st.success(level)

    # Skills Comparison
    st.markdown("---")

    c1, c2 = st.columns(2)

    with c1:
        st.write("### ✅ Your Skills")

        if user_skills:
            for skill in user_skills:
                st.write(f"- {skill}")

    with c2:
        st.write("### 📌 Required Skills")

        for skill in required_skills:

            if skill.lower() in [
                s.lower() for s in user_skills
            ]:
                st.markdown(f"- :green[{skill}]")

            else:
                st.markdown(f"- :red[{skill}]")

    # Roadmap
    roadmap_data = generate_personalized_roadmap(
        skill_gaps
    )

    st.markdown("---")
    st.subheader("🗓️ Career Roadmap")

    if roadmap_data["timeline"]:

        for step in roadmap_data["timeline"]:
            st.write(step)

    # Resources
    st.subheader("📚 Learning Resources")

    for resource in roadmap_data["resources"]:

        st.write(
            f"• {resource['skill']} → {resource['resource']}"
        )

    # GitHub Projects
    st.subheader("💻 GitHub Project Suggestions")

    for skill, projects in roadmap_data[
        "github_suggestions"
    ].items():

        st.write(f"### {skill}")

        for project in projects:
            st.write(f"- {project}")

    # Resume Feedback
    feedback = generate_resume_feedback(
        skill_gaps
    )

    st.subheader("📝 Resume Feedback")

    if feedback["status"] == "Action Required":

        st.error(
            f"Status: {feedback['status']}"
        )

        st.write(
            "Missing Skills:",
            ", ".join(feedback["missing"])
        )

        for item in feedback[
            "recommendations"
        ]:
            st.write(f"💡 {item}")

    else:

        st.success(
            feedback["message"]
        )

    # Certifications
    st.subheader(
        "🏆 Recommended Certifications"
    )

    for cert in CAREER_DATA[
        career_choice
    ]["certifications"]:

        st.write(f"• {cert}")

    # Internships
    st.subheader(
        "🏢 Internship Suggestions"
    )

    for internship in CAREER_DATA[
        career_choice
    ]["internships"]:

        st.write(f"• {internship}")

    # Salary
    st.subheader(
        "💰 Expected Salary Range"
    )

    st.info(
        SALARY_DATA[career_choice]
    )

    # Alternative Roles
    st.subheader(
        "💼 Alternative Job Roles"
    )

    for role in JOB_ROLES[
        career_choice
    ]:
        st.write(f"✅ {role}")

# Chatbot Section
st.subheader("💬 AI Career Chatbot")

question = st.text_input("Ask any career question:")

if question:

    with st.spinner("AI is thinking..."):

        answer = get_ai_response(question, career_choice)

    st.success(answer)
st.caption(
    "Built by V. Lakshmi Sarvajna using Python & Streamlit"
)