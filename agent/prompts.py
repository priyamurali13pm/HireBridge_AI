def build_career_report_prompt(result, role):
    """
    Build the prompt for Gemini to generate a professional career report.
    """

    return f"""
You are an expert AI Career Coach.

Analyze the following candidate.

Target Role:
{role}

Detected Skills:
{result['skills']}

Missing Skills:
{result['missing_skills']}

Career Verdict:
{result['verdict']}

Learning Roadmap:
{result['roadmap']}

Generate a professional report with the following sections:

1. Career Readiness Summary
2. Candidate Strengths
3. Skill Gaps
4. Why the missing skills matter
5. Personalized learning recommendations
6. Final career advice

Write in a professional, encouraging tone.
"""