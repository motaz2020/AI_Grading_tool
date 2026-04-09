from providers.mistral_provider import MistralProvider


class OCRService:

    def __init__(self):
        self.provider = MistralProvider()


    def extract(self, pdf_path):

        text = self.provider.extract_text_from_pdf(
            pdf_path
        )

        return text