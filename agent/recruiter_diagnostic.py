import os
import json
import time

from dotenv import load_dotenv
from google import genai

load_dotenv()


# Uses Gemini API to generate recruiter-style resume evaluation
def generate_recruiter_diagnostic(resume_text, role):
    """
    Generate recruiter-style resume diagnostic.
    """

    client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

    prompt = f"""
    You are a Senior Technical Recruiter.

    Target Role:
    {role}

    Resume:
    {resume_text[:6000]}

    Return ONLY valid JSON.
    Recommendation Rules

    For recommendation.decision choose ONLY ONE of these values:

    - Ready to Apply
    - Apply After Resume Improvements
    - Strengthen Profile Before Applying

    Never return:
    - Reject
    - No Interview
    - Maybe
    - Shortlist
    - Rejected

    If the resume has good technical skills but needs better resume writing,
    choose:

    Apply After Resume Improvements

    If the candidate has major skill gaps,
    choose:

    Strengthen Profile Before Applying

    If the candidate is ready for the target role,
    choose:

    Ready to Apply

    {{
    "profile_score": 0,
    "ats_score": 0,
    "strengths": [],
    "resume_problems": [],
    "highest_leverage_fix": "",
    "recommendation": {{
         "decision": "",
         "reason": ""
        }}
    }}
    """

    response = None
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
                config={"response_mime_type": "application/json"},
            )
            break
        except Exception:
            time.sleep(3 * (attempt + 1))

    if response is None:
        return {
            "error": "Gemini is busy right now. Please try again in a minute.",
            "raw_response": ""
        }

    response_text = (response.text or "").strip()

    # Remove markdown fences if present
    response_text = response_text.replace("```json", "").replace("```", "").strip()

    try:
        diagnostic = json.loads(response_text)
        return diagnostic

    except json.JSONDecodeError:
        return {
            "error": "Invalid JSON returned by Gemini",
            "raw_response": response_text
        }
