
from dataclasses import dataclass
from config import get_api_key, validate_provider


@dataclass
class ChatResult:
    provider: str
    text: str
    success: bool
    error: str = ""


class ChatProvider:

    def __init__(self, provider):
        validate_provider(provider)
        self.provider = provider.lower()

    def generate(self, message):
        if not message.strip():
            return ChatResult(
                self.provider, "", False, "Message cannot be empty"
            )

        try:
            api_key = get_api_key(self.provider)

            if self.provider == "openai":
                from openai import OpenAI

                client = OpenAI(api_key=api_key)
                response = client.responses.create(
                    model="gpt-4.1-mini",
                    input=message
                )
                text = response.output_text

            elif self.provider == "gemini":
                from google import genai

                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=message
                )
                text = response.text or ""

            return ChatResult(
                self.provider, text, True
            )

        except Exception as error:
            return ChatResult(
                self.provider, "", False, str(error)
            )
