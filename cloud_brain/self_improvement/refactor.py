from openai import OpenAI
import os

class AutoRefactor:
    def refactor(self, code: str):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            return code

        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a refactoring assistant. Improve the code for clarity and efficiency."},
                {"role": "user", "content": code}
            ]
        )
        return response.choices[0].message.content
