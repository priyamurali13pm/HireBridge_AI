from tools.skill_gap_tool import find_missing_skills
from tools.roadmap_tool import generate_roadmap

candidate_skills = [
    "Python",
    "SQL",
    "Pandas"
]

missing = find_missing_skills(
    candidate_skills,
    "Data Scientist"
)

roadmap = generate_roadmap(missing)

print("7-Day Roadmap")

for step in roadmap:
    print(step)