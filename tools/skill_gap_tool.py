import json

def load_role_skills():
    """
    Load role skills from the knowledge base.
    """

    with open("knowledge/role_skills.json", "r") as file:
        data = json.load(file)

    return data

def get_role_skills(role):
    """
    Return the skills required for a given role.
    """

    data = load_role_skills()

    return data[role]["skills"]

# Compare candidate skills with required role skills
def find_missing_skills(candidate_skills, role):
    """
    Compare candidate skills with role skills and return importance.
    """
    
    # Load the required skills for the selected job role
    role_skills = get_role_skills(role)

    missing = {}
    
    # Identify missing skills and assign their priority
    for skill, weight in role_skills.items():
        if skill not in candidate_skills:
            missing[skill] = weight

    return missing