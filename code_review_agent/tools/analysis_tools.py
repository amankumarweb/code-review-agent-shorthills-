import os
import subprocess
from radon.complexity import cc_visit

def calculate_complexity(repo_path: str) -> dict:
    """
    Calculates cyclomatic complexity for Python files in the given repository path.

    Args:
        repo_path (str): The local path to the repository to analyze.

    Returns:
        dict: A dictionary where keys are file paths and values are lists of dictionaries
              containing 'name' (function/method name) and 'complexity' (cyclomatic complexity score).
    """
    results = {}
    for root, _, files in os.walk(repo_path):
        for file in files:
            if file.endswith(".py"):
                file_path = os.path.join(root, file)
                with open(file_path, "r", encoding="utf-8") as f:
                    try:
                        code = f.read()
                        blocks = cc_visit(code)
                        results[file_path] = [
                            {"name": b.name, "complexity": b.complexity}
                            for b in blocks
                        ]
                    except Exception as e:
                        print(f"Error processing {file_path}: {e}")
                        results[file_path] = [{"error": str(e)}]
    return results


def run_linter(repo_path: str) -> str:
    """
    Runs pylint on the given repository path and returns the output.

    Args:
        repo_path (str): The local path to the repository to lint.

    Returns:
        str: The standard output from running pylint on the repository.
    """
    # Finding all python files to lint
    python_files = []
    for root, _, files in os.walk(repo_path):
        for file in files:
            if file.endswith(".py"):
                python_files.append(os.path.join(root, file))
    
    if not python_files:
        return "No Python files found to lint."

    # Using subprocess to run pylint
    # We run it on the directory or list of files
    try:
        result = subprocess.run(
            ["pylint"] + python_files,
            capture_output=True,
            text=True
        )
        return result.stdout
    except FileNotFoundError:
        return "Pylint not found. Please ensure it is installed."
