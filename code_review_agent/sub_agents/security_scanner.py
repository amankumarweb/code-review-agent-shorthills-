from google.adk.agents import Agent
from google.adk.tools import google_search
from tools.security_tools import dependency_vulnerability_scan

security_scanner = Agent(
    name="SecurityScanner",
    model="gemini-2.0-flash",
    description="Scans repository for vulnerabilities using bandit and searches for details on identified vulnerabilities.",
    tools=[dependency_vulnerability_scan, google_search],
)
