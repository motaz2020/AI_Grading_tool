from dotenv import load_dotenv
import os

load_dotenv()


class Settings:

    MISTRAL_API_KEY = os.getenv("MISTRAL_API_KEY")
    COHERE_API_KEY = os.getenv("COHERE_API_KEY")


settings = Settings()