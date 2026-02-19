import subprocess
import shutil

def dependency_vulnerability_scan(repo_path: str) -> str:
    """
    Runs bandit security scan on the given repository path.

    Args:
        repo_path (str): The local path to the repository to scan.

    Returns:
        str: The standard output from running bandit on the repository.
    """
    if not shutil.which("bandit"):
        return "Bandit not found. Please ensure it is installed."

    try:
        result = subprocess.run(
            ["bandit", "-r", repo_path, "-f", "txt"], # Recursive scan, text format
            capture_output=True,
            text=True
        )
        # bandit returns exit code 1 if issues are found, so we check stderr too if needed
        # but capture_output=True captures both stdout and stderr
        return result.stdout + "\n" + result.stderr
    except Exception as e:
        return f"Error running bandit: {str(e)}"
