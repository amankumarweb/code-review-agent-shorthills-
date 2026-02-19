from google.adk.agents import Agent
from sub_agents.repo_analyzer import repo_analyzer
from sub_agents.static_analyzer import static_analyzer
from sub_agents.security_scanner import security_scanner
from sub_agents.refactor_agent import refactor_agent

root_agent = Agent(
    name="CodeReviewOrchestrator",
    model="gemini-2.0-flash",
    description="Coordinates repository analysis and iterative review. It takes a GitHub User request (often a URL) and runs the full analysis pipeline.",
    sub_agents=[
        repo_analyzer,
        static_analyzer,
        security_scanner,
        refactor_agent
    ],
    instruction="""
    You are a Code Review Orchestrator.
    1.  Receive a GitHub repository URL from the user.
    2.  Delegate to RepositoryAnalyzer to clone the repo.
    3.  Delegate to StaticAnalyzer to analyze the local repo path.
    4.  Delegate to SecurityScanner to scan the local repo path.
    5.  Collect all findings (complexity, lint, security) and pass them to RefactorAgent to generate a report.
    6.  Return the path of the generated report to the user.
    """
)
