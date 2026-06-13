import streamlit as st
# Added SALARY_DATA and JOB_ROLES to the imports
from data import CAREER_DATA, SALARY_DATA, JOB_ROLES
from resume_parser import extract_skills_from_text
from career_engine import calculate_gaps_and_score, generate_resume_feedback
from roadmap_generator import generate_personalized_roadmap

# Page Configuration
st.set_page_config(
    page_title="AI Career Mentor Agent",
    page_icon="🚀",
    layout="centered"
)

# 1. Sidebar Implementation
st.sidebar.title("🎓 AI Career Mentor")
st.sidebar.write("Your Personal Career Guidance System")
st.sidebar.markdown("---")
st.sidebar.info(
    "Use this system to parse resumes, identify technical skill gaps, "
    "and construct personalized training tracks."
)

# Title
st.title("🚀 AI Career Mentor Agent")
st.write(
    """
    Welcome to the AI Career Mentor Agent.
    
    Upload a resume or enter your skills manually to target your dream career.
    The engine will pinpoint skill gaps and provide a personalized roadmap.
    """
)

# 2. Resume Upload Implementation
st.subheader("📁 Step 1: Submit Profile")
uploaded_file = st.file_uploader(
    "Upload Your Resume",
    type=["txt"]
)

extracted_skills_str = ""
if uploaded_file is not None:
    try:
        # Read plain text file content
        file_content = uploaded_file.read().decode("utf-8")
        # 3. Skill Extraction Implementation
        detected_skills = extract_skills_from_text(file_content)
        
        if detected_skills:
            extracted_skills_str = ", ".join(detected_skills)
            st.success(f"Detected skills from resume: **{extracted_skills_str}**")
        else:
            st.warning("No known technical skills matched your resume vocabulary.")
    except Exception as e:
        st.error(f"Error processing text file: {e}")

# User Input (Pre-populated if a resume successfully extracted keywords)
user_input = st.text_input(
    "Verify/Modify your skills (comma separated):",
    value=extracted_skills_str,
    placeholder="Python, HTML, SQL"
)

career_choice = st.selectbox(
    "Select Your Career Goal:",
    list(CAREER_DATA.keys())
)

# Button Execution
if st.button("Generate Career Strategy"):
    # Clean input list
    user_skills = [
    skill.strip().title()
    for skill in user_input.split(",")
    if skill.strip()
]

    # Process metrics and structural gaps via core engine
    analysis = calculate_gaps_and_score(user_skills, career_choice)
    skill_gaps = analysis["skill_gaps"]
    required_skills = analysis["required_skills"]
    score = analysis["score"]

    st.success("Analysis Complete!")

    # Layout Metrics Summary
    st.subheader("🎯 Target Profile Analysis")
    col1, col2 = st.columns(2)
    with col1:
        st.write(f"**Target Role:** {career_choice}")
    with col2:
        st.write(f"**Identified Gaps:** {len(skill_gaps)} Required Skill(s)")

    # Display Progress Readiness Metrics
    st.subheader("📈 Career Readiness Score")
    st.progress(score)
    st.write(f"Your Match Rating: **{score}%**")
    if score >= 80:
    st.balloons()

    # Step 3: Career Level Prediction
    if score >= 80:
        level = "Job Ready 🚀"
    elif score >= 50:
        level = "Intermediate 📚"
    else:
        level = "Beginner 🌱"

    st.subheader("🎯 Career Readiness Level")
    st.success(level)

    # Layout Skill Comparison Side by Side
    st.markdown("---")
    c1, c2 = st.columns(2)
    with c1:
        st.write("##### ✅ Your Skills")
        if user_skills:
            for s in user_skills:
                st.write(f"- {s}")
        else:
            st.warning("No skills provided.")
    with c2:
        st.write("##### 📌 Track Requirements")
        for s in required_skills:
            color = "green" if s.lower() in [us.lower() for us in user_skills] else "red"
            st.markdown(f"- :{color}[{s}]")

    # Fetch Data Blocks
    roadmap_data = generate_personalized_roadmap(skill_gaps)
    feedback_data = generate_resume_feedback(skill_gaps)

    # 4. Roadmap and Feedback Displays
    st.markdown("---")
    st.subheader("🗓️ Step-by-Step Training Roadmap")
    if skill_gaps and roadmap_data["timeline"]:
        for step in roadmap_data["timeline"]:
            st.write(step)
    else:
        st.success("🎉 Horizon Clear! You possess all baseline required skills for this profile.")

    st.subheader("📚 Learning Resources & Courseware")
    if skill_gaps and roadmap_data["resources"]:
        for res in roadmap_data["resources"]:
            st.write(f"• **{res['skill']}:** {res['resource']}")
    else:
        st.write("No additional core courses required.")

    st.subheader("💻 Recommended GitHub Build Challenges")
    if skill_gaps and roadmap_data["github_suggestions"]:
        for skill, proj_list in roadmap_data["github_suggestions"].items():
            st.write(f"**To learn {skill}, build:**")
            for p in proj_list:
                st.write(f"  - [ ] {p}")
    else:
        st.write("• Create an advanced project showcasing system architecture or multi-tool integrations.")

    st.subheader("📝 Professional Resume Feedback")
    if feedback_data["status"] == "Action Required":
        st.error(f"**Status:** {feedback_data['status']}")
        st.write("**Missing Technical Identifiers:**")
        st.write(", ".join(feedback_data["missing"]))
        st.write("**Action Plan Items:**")
        for rec in feedback_data["recommendations"]:
            st.write(f"💡 {rec}")
    else:
        st.success(f"**Status:** {feedback_data['status']}")
        st.write(feedback_data["message"])

    st.markdown("---")
    st.subheader("💼 Career Track Benchmarks")
    
    st.write("**Recommended Professional Certifications:**")
    for cert in CAREER_DATA[career_choice]["certifications"]:
        st.write(f"🏆 {cert}")

    st.write("\n**Target Internship Roles:**")
    for internship in CAREER_DATA[career_choice]["internships"]:
        st.write(f"🏢 {internship}")

    # Step 2: Expected Salary Range Section
    st.subheader("💰 Expected Salary Range")
    st.info(SALARY_DATA[career_choice])

    # Step 4: Suitable Job Roles Section
    st.subheader("💼 Suitable Alternative Job Roles")
    for role in JOB_ROLES[career_choice]:
        st.write("✅", role)

# Footer
st.markdown("---")
st.caption("Built by V.Lakshmi Sarvajna using Python & Streamlit Modules")