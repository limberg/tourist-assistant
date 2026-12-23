from tourist_assistant.llm.client import OpenAIClient
from tourist_assistant.memory.conversation import Conversation


class TouristAssistant:
    """Asistente turistico basado en LLM."""

    def __init__(self) -> None:
        self._client = OpenAIClient()
        self._conversation = Conversation()

    def chat(self, message: str) -> str:
        """Envia un mensaje y devuelve una respuesta."""

        self._conversation.add_user_message(message)

        response = self._client.chat(self._conversation.get_history())

        self._conversation.add_assistant_message(response)

        return response
