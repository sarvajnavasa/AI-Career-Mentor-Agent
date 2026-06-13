from data import SKILL_ROADMAPS, LEARNING_RESOURCES, GITHUB_PROJECTS

def generate_personalized_roadmap(skill_gaps: list) -> dict:
    """Compiles step-by-step guides, learning targets, and starter repos."""
    timeline_steps = []
    resources_list = []
    project_ideas = {}
    
    for skill in skill_gaps:
        # Fetch month-by-month timeline text
        if skill in SKILL_ROADMAPS:
            timeline_steps.append(SKILL_ROADMAPS[skill])
            
        # Fetch course recommendations
        if skill in LEARNING_RESOURCES:
            resources_list.append({"skill": skill, "resource": LEARNING_RESOURCES[skill]})
            
        # Fetch target github starter ideas
        if skill in GITHUB_PROJECTS:
            project_ideas[skill] = GITHUB_PROJECTS[skill]
            
    return {
        "timeline": sorted(timeline_steps), # Sorts chronological order from month dict
        "resources": resources_list,
        "github_suggestions": project_ideas
    }
