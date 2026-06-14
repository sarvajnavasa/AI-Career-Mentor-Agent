# ai_advisor.py

def generate_ai_advice(career, score, skill_gaps):

    if score >= 80:
        return f"""
You are highly prepared for a career as a {career}.

Focus on internships, advanced projects, networking,
and interview preparation.
"""

    elif score >= 50:
        return f"""
You are making good progress toward becoming a {career}.

Focus on improving:
{', '.join(skill_gaps)}

Build projects and complete certifications.
"""

    else:
        return f"""
You are at the beginning stage of becoming a {career}.

Start by learning:
{', '.join(skill_gaps)}

Create small projects and practice consistently.
"""