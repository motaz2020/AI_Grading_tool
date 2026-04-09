import requests
import json

from config.settings import settings


class ExtractionService:

    def extract_answer(self, text):

        url = "https://api.mistral.ai/v1/chat/completions"

        headers = {
            "Authorization": f"Bearer {settings.MISTRAL_API_KEY}",
            "Content-Type": "application/json"
        }

        prompt = f"""
Extract:

1. Question
2. Student Answer

From this text:

{text}

Return JSON:

{{
"question":"",
"student_answer":""
}}
"""

        data = {
            "model": "mistral-small-latest",
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }

        response = requests.post(
            url,
            headers=headers,
            json=data
        )

        result = response.json()

        return result["choices"][0]["message"]["content"]