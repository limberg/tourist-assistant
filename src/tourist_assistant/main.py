from pathlib import Path

from tourist_assistant.assistant.tourist_assistant import TouristAssistant
from tourist_assistant.llm.client import OpenAIClient
from tourist_assistant.memory.conversation import Conversation
from tourist_assistant.rag.pipeline import RAGPipeline
from tourist_assistant.rag.prompt_builder import RAGPromptBuilder


def main() -> None:

    # 1. Inicializamos el RAG
    pipeline = RAGPipeline(pdf_path=Path("data/TENERIFE.pdf"))

    pipeline.initialize()

    # 2. Crear Retriever
    retriever = pipeline.retriever

    # 3. Crear servicios del asistente
    client = OpenAIClient()

    conversation = Conversation()

    prompt_builder = RAGPromptBuilder()

    # 4. Crear TouristAssistant
    assistant = TouristAssistant(
        client=client,
        conversation=conversation,
        retriever=retriever,
        prompt_builder=prompt_builder,
    )

    response = assistant.chat(
        "¿Qué zona de Tenerife concentra más hoteles de lujo?"
    )

    print("\nRESPUESTA:")
    print(response)

    response = assistant.chat("¿Qué playas hay en Costa Adeje?")

    print(response)


if __name__ == "__main__":
    main()
