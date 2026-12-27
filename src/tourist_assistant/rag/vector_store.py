from pathlib import Path

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings


class VectorStore:
    """Gestiona el indice vectorial mediante FAISS."""

    def __init__(self, embeddings: OpenAIEmbeddings) -> None:
        self._embeddings = embeddings
        self._vector_store: FAISS | None = None

    def build(self, documents: list[Document]) -> None:
        """Construye el indice vectorial."""

        self._vector_store = FAISS.from_documents(
            documents=documents, embedding=self._embeddings
        )

    def save(self, path: Path) -> None:
        """Guarda el indice FAISS"""

        if self._vector_store is None:
            raise ValueError("No existe un indice para guardar.")

        path.mkdir(
            parents=True,
            exist_ok=True,
        )

        self._vector_store.save_local(str(path))

    def load(self, path: Path) -> None:
        """Carga un  indice FAISS"""

        self._vector_store = FAISS.load_local(
            folder_path=str(path),
            embeddings=self._embeddings,
            allow_dangerous_deserialization=True,
        )

    @staticmethod
    def exists(path: Path) -> bool:
        """Comprueba si exoste un indice."""

        return (path / "index.faiss").exists()

    @property
    def store(self) -> FAISS:
        """Devuelve el indice FAISS."""

        if self._vector_store is None:
            raise ValueError("El indice FAISS todavia no ha sido contraido.")

        return self._vector_store
