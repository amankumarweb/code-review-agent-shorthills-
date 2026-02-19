from google.adk.agents import Agent
from tools.reporting_tools import generate_review_report

refactor_agent = Agent(
    name="RefactorAgent",
    model="gemini-2.0-flash",
    description="Aggregates findings from other agents and generates a comprehensive markdown review report.",
    tools=[generate_review_report],
)
