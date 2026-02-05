import sys
from analyzer import run_pylint
from scorer import extract_score, summarize_issues

def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <file.py>")
        sys.exit(1)

    file_path = sys.argv[1]

    print("🔍 Analyzing code...\n")
    pylint_output = run_pylint(file_path)

    score = extract_score(pylint_output)
    issues = summarize_issues(pylint_output)

    print("📊 Code Evaluation Summary")
    print("-" * 30)

    if score is not None:
        print(f"Score: {score}/10")
    else:
        print("Score: Not available")

    print("\nIssues detected:")
    for key, value in issues.items():
        print(f"- {key.capitalize()}: {value}")

    print("\n📝 Raw pylint output:\n")
    print(pylint_output)


if __name__ == "__main__":
    main()
