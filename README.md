# Tourist Assistant

Asistente turístico basado en modelos de lenguaje (LLM) que combina **RAG (Retrieval Augmented Generation)**, memoria conversacional y **Function Calling** para responder preguntas sobre destinos turísticos.

El sistema utiliza documentación turística en formato PDF como fuente de conocimiento, recupera información relevante mediante búsqueda vectorial y genera respuestas fundamentadas incluyendo las fuentes utilizadas.

---

## Funcionalidades

- 📄 Carga y procesamiento de documentos PDF.
- 🔎 Recuperación aumentada mediante RAG.
- 🧠 Indexación vectorial utilizando FAISS.
- 🤖 Generación de respuestas mediante OpenAI Responses API.
- 📚 Respuestas con fuentes documentales.
- 💬 Memoria conversacional multiturno.
- 🔧 Control de longitud del historial para evitar superar el límite de contexto.
- 🌦️ Function Calling con herramienta meteorológica `get_weather`.
- 📝 Logging de ejecución y llamadas a herramientas.
- ✅ Interfaz web interactiva con Streamlit.

---

## Arquitectura

El flujo principal de la aplicación:

```text
Usuario
    │
    ▼
TouristAssistant
    │
    ├──────────────┐
    │              │
    ▼              ▼
RAG          Function Calling
    │              │
    ▼              ▼
FAISS      get_weather()
    │
    ▼
OpenAI Client
    │
    ▼
Respuesta
```

---

## Estructura del proyecto

```text
tourist-assistant/
│
├── data/
│   └── TENERIFE.pdf                 # Documento utilizado por el sistema RAG
│
├── logs/
│   └── tourist_assistant.log        # Logs de la aplicación
│
├── notebooks/                       # Notebook principal de la entrega
│
├── src/
│   └── tourist_assistant/
│       ├── assistant/
│       │   └── tourist_assistant.py # Orquesta el flujo del asistente
│       │
│       ├── config/
│       │   ├── config.py            # Configuración de la aplicación
│       │   └── logging.py           # Configuración del sistema de logs
│       │
│       ├── llm/
│       │   └── client.py            # Cliente OpenAI y Function Calling
│       │
│       ├── memory/
│       │   └── conversation.py      # Memoria conversacional
│       │
│       ├── rag/
│       │   ├── loader.py            # Carga del PDF
│       │   ├── chunker.py           # División en fragmentos
│       │   ├── embeddings.py        # Generación de embeddings
│       │   ├── vector_store.py      # Gestión del índice FAISS
│       │   ├── retriever.py         # Recuperación de documentos
│       │   ├── query_rewriter.py    # Reformulación de preguntas
│       │   ├── prompt_builder.py    # Construcción del prompt RAG
│       │   └── pipeline.py          # Inicialización del sistema RAG
│       │
│       ├── tools/
│       │   ├── registry.py          # Registro de herramientas
│       │   ├── weather.py           # Herramienta get_weather
│       │   └── weather_schema.py    # Esquema de la herramienta
│       │
│       ├── main.py                  # Punto de entrada de la aplicación
│       └── __init__.py
│
├── storage/
│   └── faiss/
│       ├── index.faiss              # Índice vectorial
│       └── index.pkl                # Metadatos del índice
│
├── tests/
│   └── test_conversation.py         # Prueba del historial conversacional
│
├── pyproject.toml                   # Dependencias del proyecto
├── README.md                        # Documentación
└── .gitignore
```
---

## Requisitos

- Python >= 3.12
- uv
- API Key de OpenAI

---

## Instalación

Clonar el repositorio:

```bash
git clone git@github.com:limberg/tourist-assistant.git

cd tourist-assistant
```

Instalar dependencias:

```bash
uv sync
```

---

## Configuración

Crear un archivo `.env` en la raíz del proyecto:

```env
OPENAI_API_KEY=tu_api_key
MODEL_NAME=gpt-4.1-mini
```

---

## Ejecución

Ejecutar la aplicación:

```bash
uv run python -m tourist_assistant.main
```

---

## Interfaz de usuario

El proyecto incluye una interfaz conversacional desarrollada con **Streamlit** que permite interactuar con el asistente turístico mediante un chat.

La interfaz permite:

- Realizar preguntas sobre Tenerife.
- Mantener una conversación multiturno.
- Consultar información recuperada desde documentos mediante RAG.
- Utilizar herramientas externas mediante Function Calling.
- Visualizar respuestas de forma más amigable que desde consola.

### Ejemplos de consultas

Al iniciar la aplicación se muestran ejemplos de preguntas que puede realizar el usuario:

- ¿Qué zona de Tenerife concentra más hoteles de lujo?
- ¿Qué playa recomiendas?
- ¿Qué actividades pueden realizarse en el Teide?
- ¿Qué tiempo hace en Tenerife?

### Ejecución

Desde la raíz del proyecto:

```bash
uv run streamlit run app/streamlit_app.py
```

La aplicación estará disponible en:

```
http://localhost:8501
```

### Funcionamiento

La interfaz actúa como capa de presentación y utiliza el mismo `TouristAssistant` implementado en el núcleo del proyecto.

El flujo de ejecución es:

```
Usuario
   |
   v
Streamlit UI
   |
   v
TouristAssistant
   |
   +----------------+
   |                |
   v                v
RAG Pipeline    Function Calling
   |                |
   v                v
FAISS          get_weather
   |
   v
Respuesta generada por el LLM
```

La lógica de recuperación documental, memoria conversacional y herramientas externas permanece desacoplada de la interfaz gráfica.

## Ejemplos de uso

### Consulta RAG

Pregunta:

```text
¿Qué zona de Tenerife concentra más hoteles de lujo?
```

Respuesta:

```text
La zona de Tenerife que concentra más hoteles de lujo es Costa Adeje.

Fuentes consultadas:
- data\TENERIFE.pdf (página 15)
```

---

### Conversación multiturno

Primera pregunta:

```text
¿Qué zona tiene hoteles de lujo?
```

Pregunta de seguimiento:

```text
¿Qué playa recomiendas allí?
```

El sistema mantiene el contexto de la conversación para responder utilizando la información previa.

---

### Function Calling

Pregunta:

```text
¿Qué tiempo hace en Tenerife?
```

El modelo utiliza la herramienta:

```text
get_weather(city="Tenerife")
```

La llamada queda registrada mediante logging y el resultado se incorpora en la respuesta final.

---

## Configuración del modelo

Parámetros utilizados:

| Parámetro | Valor |
|---|---|
| Modelo | gpt-4.1-mini |
| Temperature | 0.2 |
| Top-p | 0.9 |
| Máximo tokens de salida | 500 |

Se utiliza una temperatura baja para favorecer respuestas consistentes y reducir alucinaciones.

---

## Tests

Ejecutar:

```bash
uv run pytest
```

Ejemplo de resultado:

```text
tests/test_conversation.py PASSED
```

El test valida que el historial conversacional mantiene un tamaño máximo y elimina mensajes antiguos cuando se supera el límite establecido.

---

## Limitaciones

- La calidad de las respuestas depende de la documentación disponible.
- El sistema no puede responder correctamente si la información no aparece en los documentos.
- La herramienta meteorológica utilizada actualmente es una simulación.
- La memoria conversacional utiliza una ventana limitada de mensajes.

---

## Mejoras futuras

Posibles ampliaciones:

- Añadir más documentos turísticos.
- Incorporar nuevas herramientas mediante Function Calling.
- Implementar evaluación automática de respuestas.
- Añadir un sistema de agentes para coordinar múltiples herramientas.

---

## Tecnologías utilizadas

- Python
- uv
- OpenAI API
- LangChain
- FAISS
- Pydantic
- Pytest
