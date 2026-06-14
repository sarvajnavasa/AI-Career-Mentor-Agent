import streamlit as st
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

# Resume Upload
st.subheader("📁 Step 1: Submit Profile")

uploaded_file = st.file_uploader(
    "Upload Your Resume",
    type=["txt", "pdf"]
)

extracted_skills_str = ""

if uploaded_file is not None:

    try:

        if uploaded_file.name.endswith(".pdf"):
            file_content = extract_text_from_pdf(uploaded_file)

        else:
            file_content = uploaded_file.read().decode("utf-8")

        detected_skills = extract_skills_from_text(file_content)

        if detected_skills:
            extracted_skills_str = ", ".join(detected_skills)

            st.success(
                f"Detected Skills: {extracted_skills_str}"
            )

        else:
            st.warning(
                "No known skills found in resume."
            )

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

question = st.text_input(
    "Ask any career question:"
)

if question:

    with st.spinner("AI is thinking..."):

        answer = get_ai_response(
            question,
            career_choice
        )

    st.success(answer)
st.caption(
    "Built by V. Lakshmi Sarvajna using Python & Streamlit"
)