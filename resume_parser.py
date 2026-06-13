from data import KNOWN_SKILLS

def extract_skills_from_text(text: str) -> list:
    """Parses plain text to extract matching known skills."""
    if not text:
        return []
        
    detected_skills = []
    # Normalize text to lowercase for insensitive matching
    text_lower = text.lower()
    
    for skill in KNOWN_SKILLS:
        if skill.lower() in text_lower:
            detected_skills.append(skill)
            
    return sorted(list(set(detected_skills)))