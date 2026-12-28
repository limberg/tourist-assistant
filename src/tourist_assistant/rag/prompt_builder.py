from langchain_core.documents import Document

from tourist_assistant.memory.conversation import Message


class RAGPromptBuilder:
    """Construye mensajes RAG usando contexto recuperado."""

    def build(
        self,
        documents: list[Document],
    ) -> Message:
        """
        Construye un mensaje de sistema con el contexto recuperado.

        Args:
            documents:
                Fragmentos relevantes obtenidos por el Retriever.

        Returns:
            Mensaje de sistema para enviar al LLM.
        """

        context = "\n\n".join(document.page_content for document in documents)

        unique_sources = set()

        for doc in documents:
            source = doc.metadata.get(
                "source",
                "desconocida",
            )

            page = doc.metadata.get(
                "page",
                "?",
            )

            unique_sources.add(f"- {source} (página {page})")

        sources = "\n".join(unique_sources)

        return {
            "role": "system",
            "content": (
                "Eres un asistente turístico experto.\n\n"
                "Debes seguir estas reglas estrictamente:\n"
                "- Responde únicamente usando la información "
                "del contexto proporcionado.\n"
                "- Si utilizas información del contexto,"
                "incluye una sección:"
                "'Fuentes consultadas:'.\n"
                "- Si no tienes información suficiente,"
                "no incluyas fuentes.\n"
                "- Utiliza únicamente las fuentes proporcionadas "
                "en la sección FUENTES.\n"
                "- No inventes referencias.\n"
                "- No utilices conocimiento externo.\n"
                "- No hagas inferencias ni recomendaciones que "
                "no estén explícitamente en el contexto.\n"
                "- Si la respuesta no aparece en el contexto, "
                "responde: "
                "'No tengo información suficiente en los documentos.'\n\n"
                f"CONTEXTO:\n{context}\n\n"
                f"FUENTES:\n{sources}"
            ),
        }
