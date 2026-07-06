# Generates a personalized learning roadmap based on missing skills
def generate_roadmap(missing_skills):
    """
    Generate a simple learning roadmap.
    """

    roadmap = []  #generate_roadmap(missing_skills)

    day = 1

    for skill in missing_skills.keys():
        roadmap.append(f"Day {day}: Learn {skill}")
        day += 1

    return roadmap