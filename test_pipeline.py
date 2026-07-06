from tools.career_pipeline import analyze_candidate

resume_path = "uploads/sample_resume.pdf"   # Use one of your resume files
role = "Data Scientist"

result = analyze_candidate(resume_path, role)

print(result)