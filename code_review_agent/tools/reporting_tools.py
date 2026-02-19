import os
import json

def generate_review_report(data: dict) -> str:
    """
    Generates a markdown review report from the provided analysis data.

    Args:
        data (dict): A dictionary containing the results of the repository analysis,
                     static analysis, and security scan. Expected keys: 'complexity', 'lint', 'security'.

    Returns:
        str: The filename of the generated report.
    """
    report = "# Code Review Report\n\n"

    # Complexity Section
    report += "## Complexity Analysis\n"
    complexity_data = data.get("complexity", {})
    if isinstance(complexity_data, dict):
        for file_path, blocks in complexity_data.items():
            report += f"### {os.path.basename(file_path)}\n"
            if isinstance(blocks, list):
                for block in blocks:
                    if "error" in block:
                        report += f"- Error: {block['error']}\n"
                    else:
                        report += f"- **{block.get('name')}**: Complexity {block.get('complexity')}\n"
            else:
                 report += str(blocks) + "\n"
    else:
        report += str(complexity_data) + "\n"
    report += "\n"

    # Linter Section
    report += "## Linter Output\n"
    report += "```\n" + str(data.get("lint", "No lint data")) + "\n```\n\n"

    # Security Section
    report += "## Security Scan\n"
    report += "```\n" + str(data.get("security", "No security data")) + "\n```\n\n"

    # Vulnerability Research Section (Optional)
    if "vulnerability_research" in data:
         report += "## Vulnerability Research\n"
         report += str(data.get("vulnerability_research", "")) + "\n\n"

    filename = "review_report.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(report)
    
    return os.path.abspath(filename)
