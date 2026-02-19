# Multi-Agent Code Review System

## Description
A multi-agent system built with Google ADK that automates code reviews for GitHub repositories. It orchestrates specialized agents to:
1.  **Clone** the repository.
2.  **Analyze** code complexity and coding standards.
3.  **Scan** for security vulnerabilities.
4.  **Generate** a comprehensive markdown review report.

## Setup Instructions

### Prerequisites
- Python 3.9+
- [Google AI Studio API Key](https://aistudio.google.com/)

### Installation
1.  Clone this repository (if not already done).
2.  Navigate to the `code_review_agent` directory.
    ```bash
    cd code_review_agent
    ```
3.  Create and activate a virtual environment.
    ```bash
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # macOS/Linux
    source .venv/bin/activate
    ```
4.  Install dependencies.
    ```bash
    pip install -r requirements.txt
    ```
5.  Configure Environment Variables.
    - Rename `.env` (or create one) and add your Google API Key.
    ```env
    GOOGLE_API_KEY=your_actual_key_here
    ```

## Usage

### CLI Mode
Run the agent interactively in the terminal:
```bash
adk run .
```
When prompted, provide a GitHub repository URL (e.g., `https://github.com/psf/requests`).

### Web Mode
Launch the web interface:
```bash
adk web
```

## Architecture
- **Root Agent**: `CodeReviewOrchestrator`
- **Sub-Agents**:
    - `RepositoryAnalyzer`
    - `StaticAnalyzer`
    - `SecurityScanner`
    - `RefactorAgent`
