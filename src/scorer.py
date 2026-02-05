import re


def extract_score(pylint_output: str) -> float:
    match = re.search(r"rated at ([0-9.]+)/10", pylint_output)
    if match:
        return float(match.group(1))
    return 0.0


def classify_issues(pylint_output: str) -> dict:
    return {
        "errors": pylint_output.count(": E"),
        "warnings": pylint_output.count(": W"),
        "conventions": pylint_output.count(": C"),
        "refactors": pylint_output.count(": R"),
    }
