import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

def review_code(code: str) -> str:
    prompt = f"""
You are an expert software engineer.
Review the following code and provide suggestions, bugs, and improvements:

{code}
"""

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content