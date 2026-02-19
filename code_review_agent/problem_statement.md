# Problem Statement: Multi-Agent Code Review System

## Objective
Design and build a functional multi-agent system using Google ADK to perform automated code reviews on GitHub repositories.

## Overview
The system will employ multiple specialized agents to analyze a given repository from different perspectives:
- **Repository Analysis**: Cloning and preparing the codebase.
- **Static Analysis**: Checking code complexity and coding standards (linting).
- **Security Scan**: Identifying potential security vulnerabilities in dependencies.
- **Reporting**: Aggregating findings into a comprehensive markdown report.

## Agents
1.  **CodeReviewOrchestrator (Root)**: Coordinates the workflow.
2.  **RepositoryAnalyzer**: Clones the repo.
3.  **StaticAnalyzer**: Runs `radon` (complexity) and `pylint` (linting).
4.  **SecurityScanner**: Runs `bandit` (security) and searches for vulnerability details using `google_search`.
5.  **RefactorAgent**: Generates the final review report.

## Tools
- `git_clone_and_analyze`: Clones the repo.
- `calculate_complexity`: Calculates Cyclomatic Complexity.
- `run_linter`: Runs Pylint.
- `dependency_vulnerability_scan`: Runs Bandit.
- `google_search`: Searches for vulnerability details (Mandatory ADK tool).
- `generate_review_report`: Creates a markdown report.

## Constraints
- Use Google ADK.
- Use stable Gemini models.
- Python implementation.
