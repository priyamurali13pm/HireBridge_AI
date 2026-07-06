from tools.resume_tool import extract_resume_text
from tools.skill_gap_tool import find_missing_skills
from tools.decision_tool import career_verdict
from tools.roadmap_tool import generate_roadmap
from tools.skill_extractor import extract_skills

# Read Resume
resume = extract_resume_text("uploads/sample_resume.pdf")

print("=" * 50)
print("HIREBRIDGE AI")
print("=" * 50)

# Temporary candidate skills
candidate_skills = extract_skills(resume["text"])

# Skill Gap Analysis
missing = find_missing_skills(candidate_skills, "Data Scientist")

print("\nMissing Skills:")
for skill, weight in missing.items():
    print(f"- {skill} ({weight})")

# Career Verdict
total_weight = sum(missing.values())
verdict = career_verdict(total_weight)

print("\nCareer Verdict:")
print(verdict)

# Roadmap
roadmap = generate_roadmap(missing)

print("\nLearning Roadmap:")
for step in roadmap:
    print(step)