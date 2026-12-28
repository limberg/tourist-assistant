from tourist_assistant.llm.client import OpenAIClient
from tourist_assistant.memory.conversation import Conversation
from tourist_assistant.rag.prompt_builder import RAGPromptBuilder
from tourist_assistant.rag.query_rewriter import QueryRewriter
from tourist_assistant.rag.retriever import Retriever


class TouristAssistant:
    def __init__(
        self,
        client: OpenAIClient,
        conversation: Conversation,
        retriever: Retriever,
        prompt_builder: RAGPromptBuilder,
        query_rewriter: QueryRewriter,
    ):
        self._client = client
        self._conversation = conversation
        self._retriever = retriever
        self._prompt_builder = prompt_builder
        self._query_rewriter = query_rewriter

    def chat(self, message: str) -> str:
        """Envía un mensaje y devuelve una respuesta."""

        history = self._conversation.get_history()

        if history:
            standalone_question = self._query_rewriter.rewrite(
                message,
                history,
            )
        else:
            standalone_question = message

        self._conversation.add_user_message(message)

        history = self._conversation.get_history()

        if not self._needs_weather_tool(message):
            documents = self._retriever.retrieve(standalone_question)

            rag_message = self._prompt_builder.build(documents)

            history.insert(
                0,
                rag_message,
            )

        response = self._client.chat(history)

        self._conversation.add_assistant_message(response)

        return response

    def _needs_weather_tool(
        self,
        message: str,
    ) -> bool:
        """Comprueba si la pregunta requiere información meteorológica."""

        keywords = [
            "tiempo",
            "clima",
            "temperatura",
            "meteorología",
        ]

        message_lower = message.lower()

        return any(keyword in message_lower for keyword in keywords)
