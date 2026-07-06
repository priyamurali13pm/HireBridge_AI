import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai

from agent.prompts import build_career_report_prompt


load_dotenv(dotenv_path=Path(__file__).parent.parent / ".env")

load_dotenv()
print("Current file:", Path(__file__).resolve())
print("Current working directory:", Path.cwd())
print(".env exists:", (Path(__file__).parent.parent / ".env").exists())
print("API Key:", os.getenv("GOOGLE_API_KEY"))

def generate_career_report(result, role):
    """
    Generate a professional career report using Gemini.
    """

    client = genai.Client(
        api_key=os.getenv("GOOGLE_API_KEY")
    )
    
    prompt = build_career_report_prompt(result, role)

    response = client.models.generate_content(
        model="gemini-flash-latest",
        contents=prompt
    )

    return response.candidates[0].content.parts[0].text