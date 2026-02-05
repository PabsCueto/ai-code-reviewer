import subprocess
import sys

def run_pylint(file_path: str) -> str:
    """Runs pylint using the current Python interpreter."""
    result = subprocess.run(
        [sys.executable, "-m", "pylint", file_path],
        capture_output=True,
        text=True
    )
    return result.stdout
