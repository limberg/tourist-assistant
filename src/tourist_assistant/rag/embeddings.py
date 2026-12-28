from langchain_openai import OpenAIEmbeddings

from tourist_assistant.config.config import settings


class EmbeddingService:
    """Servicio para generar embeddings."""

    def __init__(self) -> None:
        self._embeddings = OpenAIEmbeddings(
            model=settings.EMBEDDING_MODEL, api_key=settings.OPENAI_API_KEY
        )

    @property
    def model(self) -> OpenAIEmbeddings:
        """Devuelve el modelo de embeddings."""
        return self._embeddings
