from tourist_assistant.llm.client import OpenAIClient
from tourist_assistant.memory.conversation import Message


class QueryRewriter:
    """Reformula preguntas usando el historial de conversación."""

    def __init__(
        self,
        client: OpenAIClient,
    ):
        self._client = client

    def rewrite(
        self,
        question: str,
        history: list[Message],
    ) -> str:
        """
        Convierte una pregunta dependiente del contexto
        en una pregunta independiente.
        """

        prompt = [
            {
                "role": "system",
                "content": (
                    "Reformula la pregunta del usuario para que "
                    "sea independiente del historial.\n"
                    "No respondas la pregunta.\n"
                    "Devuelve únicamente la nueva pregunta."
                ),
            },
            {
                "role": "user",
                "content": (f"HISTORIAL:\n{history}\n\nPREGUNTA:\n{question}"),
            },
        ]

        return self._client.chat(prompt)
