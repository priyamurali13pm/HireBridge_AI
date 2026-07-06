from tools.skill_gap_tool import find_missing_skills

candidate_skills = [
    "Python",
    "SQL",
    "Pandas"
]

missing = find_missing_skills(
    candidate_skills,
    "Data Scientist"
)

for skill, weight in missing.items():
    print(f"{skill} : {weight}")