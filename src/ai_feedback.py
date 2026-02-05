import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_ai_feedback(pylint_output: str, score: float | None) -> str:
    prompt = f"""
You are a senior software engineer performing a code review.

The following is the static analysis output of a Python file.

Pylint score: {score}/10

Pylint output:
{pylint_output}

Provide:
1. A brief overall assessment
2. Key problems found
3. Concrete recommendations to improve the code
4. Coding best practices relevant to this case

Keep the tone professional and constructive.
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are a senior Python code reviewer."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.3,
    )

    return response.choices[0].message.content.strip()
