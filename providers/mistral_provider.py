import base64
import requests

from config.settings import settings


class MistralProvider:

    def extract_text_from_pdf(self, pdf_path):

        with open(pdf_path, "rb") as f:
            pdf_bytes = f.read()

        b64 = base64.b64encode(pdf_bytes).decode("utf-8")

        url = "https://api.mistral.ai/v1/ocr"

        headers = {
            "Authorization": f"Bearer {settings.MISTRAL_API_KEY}",
            "Content-Type": "application/json"
        }

        data = {
            "model": "mistral-ocr-latest",
            "document": {
                "type": "document_url",
                "document_url": f"data:application/pdf;base64,{b64}"
            }
        }

        response = requests.post(
            url,
            headers=headers,
            json=data
        )

        result = response.json()

        text = ""

        for page in result["pages"]:
            text += page["markdown"] + "\n"

        return text