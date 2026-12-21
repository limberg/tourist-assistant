from openai import OpenAI

from tourist_assistant.config import settings


class OpenAIClient:
    """Cliente para interactuar con la API de OpenAI"""

    def __init__(self) -> None:
        self._client = self._create_client()

    def _create_client(self) -> OpenAI:
        """Crea y devuelve una instancia del cliente de OpenAI"""
        return OpenAI(api_key=settings.OPENAI_API_KEY)

    def ask(self, prompt: str) -> str:
        """Envía una pregunta al modelo y devuelve la respuesta en texto."""

        response = self._client.responses.create(
            model=settings.MODEL_NAME,
            input=prompt,
        )

        return response.output_text
