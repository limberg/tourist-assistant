from pathlib import Path

import streamlit as st

from tourist_assistant.assistant.tourist_assistant import TouristAssistant
from tourist_assistant.llm.client import OpenAIClient
from tourist_assistant.memory.conversation import Conversation
from tourist_assistant.rag.pipeline import RAGPipeline
from tourist_assistant.rag.prompt_builder import RAGPromptBuilder
from tourist_assistant.rag.query_rewriter import QueryRewriter

st.set_page_config(
    page_title="Tenerife Tourist Assistant",
    page_icon="🌴",
)


st.title("🌴 Tenerife Tourist Assistant")

st.write(
    """
    Pregunta sobre turismo en Tenerife.

    Ejemplos:
    - ¿Qué zona concentra más hoteles de lujo?
    - ¿Qué playa recomiendas?
    - ¿Qué actividades hay en el Teide?
    - ¿Qué tiempo hace en Tenerife?
    """
)


if "conversation" not in st.session_state:
    st.session_state.conversation = Conversation()


if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


question = st.chat_input("Escribe tu pregunta...")


if question:
    st.session_state.messages.append(
        {
            "role": "user",
            "content": question,
        }
    )

    with st.chat_message("user"):
        st.write(question)

    pipeline = RAGPipeline(pdf_path=Path("data/TENERIFE.pdf"))

    pipeline.initialize()

    client = OpenAIClient()

    prompt_builder = RAGPromptBuilder()

    query_rewriter = QueryRewriter(client)

    assistant = TouristAssistant(
        client=client,
        conversation=st.session_state.conversation,
        retriever=pipeline.retriever,
        prompt_builder=prompt_builder,
        query_rewriter=query_rewriter,
    )

    response = assistant.chat(question)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response,
        }
    )

    with st.chat_message("assistant"):
        st.write(response)
