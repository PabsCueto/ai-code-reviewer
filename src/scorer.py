import re

def extract_score(pylint_output: str) -> float | None:
    match = re.search(r"rated at ([0-9.]+)/10", pylint_output)
    return float(match.group(1)) if match else None


def summarize_issues(pylint_output: str) -> dict:
    """
    Parses pylint output and counts issues by type.
    """
    summary = {
        "errors": 0,
        "warnings": 0,
        "conventions": 0,
        "refactors": 0,
    }

    for line in pylint_output.splitlines():
        if ": E" in line:
            summary["errors"] += 1
        elif ": W" in line:
            summary["warnings"] += 1
        elif ": C" in line:
            summary["conventions"] += 1
        elif ": R" in line:
            summary["refactors"] += 1

    return summary
