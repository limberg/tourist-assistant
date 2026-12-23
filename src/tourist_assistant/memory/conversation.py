from typing import TypedDict


class Message(TypedDict):
    role: str
    content: str


class Conversation:
    """Gestiona el historial de una conversacion"""

    def __init__(self):
        self._messages: list[Message] = []

    def add_message(self, role: str, content: str) -> None:
        """Aniade un mesaje al historial."""
        self._messages.append({"role": role, "content": content})

    def add_user_message(self, content: str) -> None:
        """Aniade un mensage de usuario."""
        self.add_message(role="user", content=content)

    def add_assistant_message(self, content: str) -> None:
        """Aniade un mensaje del asistente."""
        self.add_message(role="assistant", content=content)

    def get_history(self) -> list[Message]:
        """Devuelve el historial de conversacion"""
        return self._messages.copy()
