from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document


class PDFLoader:
    """Carga documentos PDF."""

    def __init__(self, pdf_path: str | Path) -> None:
        self._pdf_path = Path(pdf_path)

    def load(self) -> list[Document]:
        """Carga un documento y devuelve sus documentos."""

        loader = PyPDFLoader(str(self._pdf_path))

        return loader.load()
