import cohere
from config.settings import settings


class CohereProvider:

    def __init__(self):

        self.client = cohere.Client(
            settings.COHERE_API_KEY
        )


    def grade(self, question, answer):

        prompt = f"""
You are an IGCSE examiner

Question:
{question}

Student Answer:
{answer}

Return JSON:

{{
 "score": ,
 "max_score": 5,
 "feedback": "",
 "missing_points": []
}}
"""

        response = self.client.chat(
            model="command-r-plus-08-2024",
            message=prompt
        )

        print("\n=========== COHERE RESPONSE ===========\n")
        print(response.text)

        return response.text