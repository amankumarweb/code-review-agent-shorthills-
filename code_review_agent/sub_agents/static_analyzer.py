from google.adk.agents import Agent
from tools.analysis_tools import calculate_complexity, run_linter

static_analyzer = Agent(
    name="StaticAnalyzer",
    model="gemini-2.0-flash",
    description="Performs code quality and complexity analysis on a local repository path.",
    tools=[calculate_complexity, run_linter],
)
