from pathlib import Path

from tourist_assistant.pipeline import PipelineStatus, RAGPipeline
from tourist_assistant.retriever import Retriever


def main() -> None:
    pipeline = RAGPipeline(pdf_path=Path("data") / "TENERIFE.pdf")

    status = pipeline.initialize()

    if status == PipelineStatus.BUILT:
        print("Nuevo índice FAISS creado.")

    elif status == PipelineStatus.LOADED:
        print("Índice FAISS cargado.")

    retriever = Retriever(pipeline.vector_store.store)

    documents = retriever.retrieve(
        "¿Dime como llegar a San Cristobal de la Laguna?"
    )

    for doc in documents:
        print("----------------")
        print(doc.page_content[:300])
        print(doc.metadata)

    # results = pipeline.vector_store.store.similarity_search_with_score(
    #     "¿Donde comer en El Sauzal?",
    #     k=3,
    # )

    # for doc, score in results:
    #     print("SCORE:", score)
    #     print(doc.page_content[:200])
    #     print(doc.metadata)


if __name__ == "__main__":
    main()
