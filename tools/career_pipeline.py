from agent.recruiter_diagnostic import generate_recruiter_diagnostic
from tools.resume_tool import extract_resume_text
from tools.skill_extractor import extract_skills
from tools.skill_gap_tool import find_missing_skills
from tools.decision_tool import career_verdict
from tools.roadmap_tool import generate_roadmap
from agent.report_generator import generate_career_report
from tools.readiness_score import calculate_readiness_score

#from tools.resource_tool import recommend_resources

def analyze_candidate(resume_path, role):
    """
    Complete HireBridge AI analysis pipeline.
    """
    resume_result = extract_resume_text(resume_path)
    resume_text = resume_result["text"]
    skills = extract_skills(resume_text)
    missing_skills = find_missing_skills(skills, role)
    total_missing_weight = sum(missing_skills.values())
    verdict = career_verdict(total_missing_weight)
    readiness_score = calculate_readiness_score(total_missing_weight)
    roadmap = generate_roadmap(missing_skills)
    recruiter_diagnostic = generate_recruiter_diagnostic(
     resume_text,
    role
    )

    
    return {
        "skills": skills,
        "missing_skills": missing_skills,
        "total_missing_weight": total_missing_weight,
        "readiness_score": readiness_score,
        "verdict": verdict,
        "roadmap": roadmap,
        "recruiter_diagnostic": recruiter_diagnostic,
        
    }