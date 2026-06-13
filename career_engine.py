from data import CAREER_DATA

def calculate_gaps_and_score(user_skills: list, career_choice: str) -> dict:
    """Computes skill gaps and a percentage career readiness score."""
    required_skills = CAREER_DATA[career_choice]["skills"]
    
    # Track matching skills in case-insensitive format
    user_skills_lower = [s.lower() for s in user_skills]
    
    skill_gaps = [
        skill for skill in required_skills 
        if skill.lower() not in user_skills_lower
    ]
    
    total = len(required_skills)
    completed = total - len(skill_gaps)
    score = int((completed / total) * 100) if total > 0 else 0
    
    return {
        "required_skills": required_skills,
        "skill_gaps": skill_gaps,
        "score": score
    }

def generate_resume_feedback(skill_gaps: list) -> dict:
    """Generates structured optimization critiques based on detected gaps."""
    if not skill_gaps:
        return {
            "status": "Excellent",
            "message": "Your resume actively showcases all critical keywords for this target role!"
        }
        
    recommendations = [f"Incorporate concrete projects showcasing your skills in: {', '.join(skill_gaps)}."]
    recommendations.append(f"Add at least 2 explicit bullet points mapping metrics to these missing technical areas.")
    
    return {
        "status": "Action Required",
        "missing": skill_gaps,
        "recommendations": recommendations
    }