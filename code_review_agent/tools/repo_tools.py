import os
import shutil
from git import Repo

def git_clone_and_analyze(repo_url: str) -> str:
    """
    Clones a GitHub repository and returns the local path to the cloned repository.

    Args:
        repo_url (str): The URL of the GitHub repository to clone.

    Returns:
        str: The absolute path to the local directory where the repository was cloned.
    """
    repo_name = repo_url.split("/")[-1].replace(".git", "")
    clone_path = os.path.abspath(os.path.join("workspace", repo_name))

    if os.path.exists(clone_path):
        shutil.rmtree(clone_path)

    Repo.clone_from(repo_url, clone_path)
    return clone_path
