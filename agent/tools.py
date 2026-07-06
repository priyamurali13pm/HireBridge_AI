from google.adk.tools import FunctionTool

from tools.resume_tool import extract_resume_text

resume_tool = FunctionTool(
    func=extract_resume_text
)