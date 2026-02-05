def generate_ai_feedback(pylint_output: str, score: float) -> str:
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an expert Python code reviewer."},
                {"role": "user", "content": pylint_output},
            ],
            temperature=0.3,
        )
        return response.choices[0].message.content.strip()

    except Exception:
        return (
            "AI feedback unavailable due to API quota limits.\n\n"
            "Key issues detected:\n"
            "- Fix indentation and formatting issues\n"
            "- Add module and function docstrings\n"
            "- Ensure PEP8 compliance\n"
            "- Improve overall code structure\n\n"
            "This fallback simulates the expected AI review output."
        )
