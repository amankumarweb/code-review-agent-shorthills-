from google.adk.agents import Agent
from tools.repo_tools import git_clone_and_analyze

repo_analyzer = Agent(
    name="RepositoryAnalyzer",
    model="gemini-2.0-flash",
    description="Clones and prepares repository for analysis. It takes a GitHub URL and returns the local path.",
    tools=[git_clone_and_analyze],
)
