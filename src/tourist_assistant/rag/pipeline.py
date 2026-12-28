from enum import Enum
from pathlib import Path

from tourist_assistant.config.config import settings
from tourist_assistant.rag.chunker import Chunker
from tourist_assistant.rag.embeddings import EmbeddingService
from tourist_assistant.rag.loader import PDFLoader
from tourist_assistant.rag.retriever import Retriever
from tourist_assistant.rag.vector_store import VectorStore


class PipelineStatus(Enum):
    """Estado de inicialización del pipeline."""

    LOADED = "loaded"
    BUILT = "built"


class RAGPipeline:
    """Construye y carga la base de conocimiento."""

    def __init__(
        self,
        pdf_path: Path,
    ) -> None:
        self._loader = PDFLoader(pdf_path)
        self._chunker = Chunker()

        self._embedding_service = EmbeddingService()

        self._vector_store = VectorStore(self._embedding_service.model)

        self._index_path = settings.VECTOR_STORE_PATH

    def initialize(self) -> PipelineStatus:
        """Inicializa la base vectorial."""

        if self._vector_store.exists(self._index_path):
            print("Loading FAISS index...")

            self._vector_store.load(
                self._index_path,
            )

            return PipelineStatus.LOADED

        print("Building FAISS index...")

        documents = self._loader.load()

        chunks = self._chunker.split(documents)

        self._vector_store.build(chunks)

        self._vector_store.save(
            self._index_path,
        )

        return PipelineStatus.BUILT

    @property
    def vector_store(self) -> VectorStore:
        """Devuelve el VectorStore."""

        return self._vector_store

    @property
    def retriever(self) -> Retriever:
        """Devuelve el retriever asociado al índice FAISS."""

        return Retriever(self._vector_store.store)
