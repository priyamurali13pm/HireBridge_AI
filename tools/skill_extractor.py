SKILLS = [
    "Python",
    "SQL",
    "Pandas",
    "NumPy",
    "Machine Learning",
    "Statistics",
    "Scikit-learn",
    "Git",
    "TensorFlow",
    "PyTorch",
    "Power BI",
    "Excel"
]

# Identifies technical skills from extracted resume text
def extract_skills(text):
    """
    Extract skills from resume text.
    """

    found = []

    text = text.lower()

    for skill in SKILLS:
        if skill.lower() in text:
            found.append(skill)

    return found