from tools.skill_gap_tool import find_missing_skills
from tools.decision_tool import career_verdict

candidate_skills = [
    "Python",
    "SQL",
    "Pandas"
]

missing = find_missing_skills(candidate_skills, "Data Scientist")

total_missing_weight = sum(missing.values())

print("Missing Skills:")
for skill, weight in missing.items():
    print(f"{skill} : {weight}")

print("\nTotal Missing Weight:", total_missing_weight)

verdict = career_verdict(total_missing_weight)

print("\nCareer Verdict:", verdict)