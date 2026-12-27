from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


class Chunker:
    """Divide documentos en fragmentos."""

    def __init__(
        self, chunk_size: int = 800, chunk_overlap: int = 150
    ) -> None:
        self._text_splitter = RecursiveCharacterTextSplitter(
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                "",
            ],
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            add_start_index=True,
        )

    def split(self, documents: list[Document]) -> list[Document]:
        """Divide una lista de documentos en chunks."""

        return self._text_splitter.split_documents(documents)
