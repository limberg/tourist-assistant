import logging
from typing import TypedDict

logger = logging.getLogger(__name__)


class Message(TypedDict):
    role: str
    content: str


class Conversation:
    """Gestiona el historial de mensajes de una conversación."""

    MAX_MESSAGES = 10

    def __init__(self):
        self._messages: list[Message] = []

    def add_message(self, role: str, content: str) -> None:
        """Aniade un mesaje al historial."""
        self._messages.append({"role": role, "content": content})
        self._trim_history()

    def add_user_message(self, content: str) -> None:
        """Aniade un mensage de usuario."""
        self.add_message(role="user", content=content)

    def add_assistant_message(self, content: str) -> None:
        """Aniade un mensaje del asistente."""
        self.add_message(role="assistant", content=content)

    def get_history(self) -> list[Message]:
        """Devuelve el historial de conversacion"""
        return self._messages.copy()

    def _trim_history(self) -> None:
        """
        Mantiene únicamente los últimos mensajes
        para evitar superar el límite de contexto.
        """

        if len(self._messages) > self.MAX_MESSAGES:
            removed = len(self._messages) - self.MAX_MESSAGES

            logger.info(
                "Historial reducido. Mensajes eliminados: %s",
                removed,
            )

            self._messages = self._messages[-self.MAX_MESSAGES :]
