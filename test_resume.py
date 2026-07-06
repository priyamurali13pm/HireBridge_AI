from tools.resume_tool import extract_resume_text

result = extract_resume_text("uploads/sample_resume.pdf")

print(result["status"])
print(result["pages"])
print(result["text"][:500])