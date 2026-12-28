from pathlib import Path

from tourist_assistant.assistant.tourist_assistant import TouristAssistant
from tourist_assistant.config.logging import setup_logging
from tourist_assistant.llm.client import OpenAIClient
from tourist_assistant.memory.conversation import Conversation
from tourist_assistant.rag.pipeline import RAGPipeline
from tourist_assistant.rag.prompt_builder import RAGPromptBuilder
from tourist_assistant.rag.query_rewriter import QueryRewriter


def main() -> None:

    setup_logging()
    # 1. Inicializamos el RAG
    pipeline = RAGPipeline(pdf_path=Path("data/TENERIFE.pdf"))

    pipeline.initialize()

    # 2. Crear Retriever
    retriever = pipeline.retriever

    # 3. Crear servicios del asistente
    client = OpenAIClient()

    conversation = Conversation()

    prompt_builder = RAGPromptBuilder()

    question_rewriter = QueryRewriter(client)

    # 4. Crear TouristAssistant
    assistant = TouristAssistant(
        client=client,
        conversation=conversation,
        retriever=retriever,
        prompt_builder=prompt_builder,
        query_rewriter=question_rewriter,
    )

    response = assistant.chat(
        "¿Qué zona de Tenerife concentra más hoteles de lujo?"
    )

    print("\nRESPUESTA:")
    print(response)

    response = assistant.chat("Y qué playas hay por esa zona")

    print(response)

    response = assistant.chat("¿Qué tiempo hace en Tenerife?")

    print(response)

    for i in range(15):
        response = assistant.chat(f"Pregunta de prueba número {i}")

        print(f"Pregunta {i}: {response}")


if __name__ == "__main__":
    main()
