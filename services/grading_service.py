from providers.cohere_provider import CohereProvider


class GradingService:

    def __init__(self):

        self.provider = CohereProvider()


    def grade(self, question, answer):

        result = self.provider.grade(
            question,
            answer
        )

        return result