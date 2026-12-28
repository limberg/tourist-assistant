import json

from openai import OpenAI

from tourist_assistant.config.config import settings
from tourist_assistant.memory.conversation import Message
from tourist_assistant.tools.registry import TOOLS
from tourist_assistant.tools.weather_schema import weather_tool


class OpenAIClient:
    """Cliente para interactuar con la API de OpenAI"""

    def __init__(self) -> None:
        """
        Inicializa el cliente de OpenAI.

        Args:
            client:
                Cliente de OpenAI. Si no se proporciona,
                se crea una instancia utilizando la configuración
                definida en la aplicación.
        """
        self._client = self._create_client()

    def _create_client(self) -> OpenAI:
        """Crea y devuelve una instancia del cliente de OpenAI"""
        return OpenAI(api_key=settings.OPENAI_API_KEY)

    def ask(self, prompt: str) -> str:
        """Envía una pregunta al modelo y devuelve la respuesta en texto."""

        response = self._client.responses.create(
            model=settings.MODEL_NAME,
            input=prompt,
            temperature=settings.TEMPERATURE,
            top_p=settings.TOP_P,
            max_output_tokens=settings.MAX_OUTPUT_TOKENS,
        )

        return response.output_text

    def chat(self, history: list[Message]) -> str:
        """
        Envía una conversación al modelo y devuelve su respuesta.

        Args:
            history:
                Historial de la conversación compuesto por mensajes
                de usuario, asistente y sistema.

        Returns:
            Texto generado por el modelo.
        """

        response = self._client.responses.create(
            model=settings.MODEL_NAME,
            input=history,
            tools=[
                weather_tool,
            ],
        )

        if any(item.type == "function_call" for item in response.output):
            return self._handle_tool_call(
                response=response,
                history=history,
            )

        return response.output_text

    def _handle_tool_call(
        self,
        response,
        history: list[Message],
    ) -> str:
        """
        Ejecuta las funciones solicitadas por el modelo y obtiene
        la respuesta final.

        Args:
            response:
                Respuesta inicial del modelo que contiene una o más
                llamadas a funciones.

            history:
                Historial de la conversación.

        Returns:
            Respuesta final generada por el modelo.
        """

        input_messages = history.copy()

        input_messages.extend(response.output)

        for item in response.output:
            if item.type != "function_call":
                continue

            function_name = item.name

            try:
                arguments = json.loads(item.arguments)
            except json.JSONDecodeError as exc:
                raise ValueError(
                    "Argumentos inválidos para la herramienta."
                ) from exc

            function = TOOLS[function_name]

            if function is None:
                raise ValueError(f"Herramienta desconocida: {function_name}")

            result = function(**arguments)

            input_messages.append(
                {
                    "type": "function_call_output",
                    "call_id": item.call_id,
                    "output": result,
                }
            )

        final_response = self._client.responses.create(
            model=settings.MODEL_NAME,
            input=input_messages,
            tools=[
                weather_tool,
            ],
        )

        return final_response.output_text
