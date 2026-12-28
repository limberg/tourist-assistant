from tourist_assistant.llm.client import OpenAIClient
from tourist_assistant.memory.conversation import Conversation
from tourist_assistant.rag.prompt_builder import RAGPromptBuilder
from tourist_assistant.rag.retriever import Retriever


class TouristAssistant:
    def __init__(
        self,
        client: OpenAIClient,
        conversation: Conversation,
        retriever: Retriever,
        prompt_builder: RAGPromptBuilder,
    ):
        self._client = client
        self._conversation = conversation
        self._retriever = retriever
        self._prompt_builder = prompt_builder

    def chat(self, message: str) -> str:
        """Envia un mensaje y devuelve una respuesta."""

        self._conversation.add_user_message(message)

        documents = self._retriever.retrieve(message)

        rag_message = self._prompt_builder.build(documents)

        history = self._conversation.get_history()

        history.insert(0, rag_message)

        response = self._client.chat(history)

        self._conversation.add_assistant_message(response)

        return response
