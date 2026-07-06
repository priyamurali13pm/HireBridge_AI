from google.adk.agents import Agent
from agent.tools import resume_tool

root_agent = Agent(
    name="hirebridge_agent",
    model="gemini-2.5-flash",
    description="AI Career Decision Agent",
    instruction="""
You are HireBridge AI.

Your responsibilities are:

1. Analyze the uploaded resume.
2. Identify the candidate's skills.
3. Compare them with the selected job role.
4. Explain missing skills.
5. Generate a career verdict.
6. Create a personalized learning roadmap.

Always explain your reasoning clearly and professionally.
""",
   tools=[resume_tool]
)