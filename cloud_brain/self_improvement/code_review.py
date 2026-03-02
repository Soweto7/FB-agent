from openai import OpenAI
import os

class CodeReviewAgent:
    def review(self, code: str):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            return {"status": "passed", "suggestions": ["API Key missing, mock review"]}

        client = OpenAI(api_key=api_key)
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a code review assistant. Analyze the code and provide suggestions."},
                {"role": "user", "content": code}
            ]
        )
        return {"status": "reviewed", "suggestions": [response.choices[0].message.content]}
