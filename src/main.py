import sys
from analyzer import run_pylint
from scorer import extract_score, classify_issues
from ai_reviewer import generate_ai_feedback


def main():
    if len(sys.argv) < 2:
        print("Usage: python src/main.py <file_to_analyze>")
        sys.exit(1)

    file_path = sys.argv[1]
    print("Analyzing code...\n")

    pylint_output = run_pylint(file_path)
    score = extract_score(pylint_output)
    issues = classify_issues(pylint_output)

    print("📊 Code Evaluation Summary")
    print("-" * 30)
    print(f"Score: {score}/10\n")

    print("Issues detected:")
    for key, value in issues.items():
        print(f"- {key.capitalize()}: {value}")

    print("\n📝 Raw pylint output:\n")
    print(pylint_output)

    print("\n🤖 AI Code Review Feedback")
    print("-" * 30)

    ai_feedback = generate_ai_feedback(pylint_output, score)
    print(ai_feedback)


if __name__ == "__main__":
    main()
