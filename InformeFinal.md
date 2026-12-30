# Tourist Assistant
## Asistente turístico basado en LLM con RAG, memoria conversacional y Function Calling

**Autor:** Julio Limberg Rivera Ricaldes  
**Proyecto:** Tourist Assistant  
**Fecha:** Diciembre 2026

---

# Índice

1. Introducción
2. Objetivos
3. Diseño de la solución
4. Arquitectura del sistema
5. Implementación
   - 5.1 Carga y procesamiento documental
   - 5.2 Chunking
   - 5.3 Embeddings
   - 5.4 Índice vectorial FAISS
   - 5.5 Recuperación aumentada (RAG)
   - 5.6 Generación de respuestas
   - 5.7 Memoria conversacional
   - 5.8 Function Calling
6. Evaluación del sistema
7. Evaluación y visualización
8. Experiencia de usuario
9. Análisis crítico
10. Limitaciones
11. Mejoras futuras
12. Conclusiones

---

# 1. Introducción

Los modelos de lenguaje actuales permiten generar respuestas naturales y mantener conversaciones con usuarios. Sin embargo, presentan limitaciones cuando necesitan responder utilizando información específica de un dominio concreto o cuando necesitan acceder a información externa.

Para solucionar este problema se ha desarrollado **Tourist Assistant**, un asistente turístico basado en un modelo de lenguaje con arquitectura RAG (*Retrieval Augmented Generation*).

El sistema utiliza documentación turística sobre Tenerife como fuente de conocimiento, permitiendo responder preguntas basadas en información recuperada desde documentos externos.

Además, el asistente incorpora:

- Memoria conversacional para mantener el contexto entre diferentes turnos.
- Function Calling para ejecutar herramientas externas.
- Logging para registrar la ejecución de herramientas.
- Arquitectura modular para facilitar la extensión del sistema.

---

# 2. Objetivos

## Objetivo principal

Desarrollar un asistente turístico capaz de responder preguntas utilizando información documental específica y herramientas externas mediante un modelo de lenguaje.

## Objetivos específicos

- Procesar documentos PDF como fuente de conocimiento.
- Dividir documentos en fragmentos manejables.
- Generar embeddings para representar semánticamente los textos.
- Crear un índice vectorial para realizar búsquedas eficientes.
- Implementar recuperación aumentada mediante RAG.
- Incorporar memoria conversacional.
- Implementar Function Calling mediante una herramienta meteorológica.
- Evaluar el comportamiento del sistema mediante diferentes escenarios.

---

# 3. Diseño de la solución

La solución sigue una arquitectura basada en componentes independientes:

```
Usuario
  |
  v
Tourist Assistant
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
Documento PDF
```

El asistente decide si una consulta necesita:

- Recuperación de información desde documentos.
- Uso de una herramienta externa.
- Memoria del contexto conversacional.

---

# 4. Arquitectura del sistema

El proyecto está organizado siguiendo una separación de responsabilidades:

```
src/
|
├── assistant/
|       └── tourist_assistant.py
|
├── llm/
|       └── client.py
|
├── memory/
|       └── conversation.py
|
├── rag/
|       ├── loader.py
|       ├── chunker.py
|       ├── embeddings.py
|       ├── vector_store.py
|       ├── pipeline.py
|       ├── retriever.py
|       ├── query_rewriter.py
|       └── prompt_builder.py
|
├── tools/
|       ├── weather.py
|       ├── weather_schema.py
|       └── registry.py
|
└── config/
|       └── settings.py
|       └── logging.py
```

## Componentes principales

### TouristAssistant

Coordina la interacción entre:

- Memoria conversacional.
- Recuperador documental.
- Constructor de prompts.
- Cliente LLM.
- Herramientas externas.

---

### OpenAI Client

Encapsula la comunicación con el modelo de lenguaje.

Sus responsabilidades son:

- Enviar mensajes.
- Gestionar respuestas.
- Ejecutar Function Calling cuando corresponde.

---

### Conversation

Gestiona el historial de mensajes entre usuario y asistente.

Permite mantener conversaciones multiturno.

---

### RAG Pipeline

Gestiona:

- Carga del documento.
- División en fragmentos.
- Generación de embeddings.
- Creación del índice vectorial.

---

# 5. Implementación

# 5.1 Carga y procesamiento documental

El sistema utiliza como fuente de conocimiento un documento PDF turístico sobre Tenerife.

Proceso:

```
PDF
 |
 v
Loader
 |
 v
Documentos
```

El documento se procesa para obtener unidades de texto que posteriormente serán utilizadas para la búsqueda semántica.

---

# 5.2 Chunking

El documento se divide en fragmentos más pequeños.

Esto permite:

- Mejor recuperación de información.
- Reducir el contexto enviado al modelo.
- Mejorar la precisión de las respuestas.

La estrategia utilizada consiste en dividir el documento en fragmentos manteniendo cierta cantidad de texto consecutivo para conservar el contexto entre frases relacionadas.

---

# 5.3 Embeddings

Cada fragmento de texto se transforma en un vector numérico mediante un modelo de embeddings.

Se utiliza:

```
text-embedding-3-small
```

Los embeddings permiten comparar similitud semántica entre:

- Pregunta del usuario.
- Fragmentos del documento.

La generación de embeddings está encapsulada mediante:

```python
EmbeddingService
```
---

## 5.3.1 Decisiones tomadas

La combinación de chunking y embeddings permite implementar un sistema RAG donde el modelo no depende únicamente de su conocimiento previo, sino que utiliza información específica del documento proporcionado.

El tamaño de los fragmentos representa un equilibrio entre:
- Fragmentos demasiado grandes:
  - Mayor contexto.
  - Menor precisión en la recuperación.
- Fragmentos demasiado pequeños:
  - Menos contexto.
  - Riesgo de perder información relacionada.
La estrategia elegida permite recuperar información concreta manteniendo suficiente contexto para generar respuestas coherentes.

---

# 5.4 Índice vectorial FAISS

Los vectores generados se almacenan utilizando FAISS.

FAISS permite:

- Búsqueda eficiente por similitud.
- Persistencia del índice.
- Recuperación rápida de información.

El índice generado se almacena para evitar recalcular embeddings en cada ejecución.

---

# 5.5 Recuperación aumentada (RAG)

El flujo RAG es:

```
Pregunta usuario
        |
        v
Embedding pregunta
        |
        v
Búsqueda FAISS
        |
        v
Fragmentos relevantes
        |
        v
Prompt enriquecido
        |
        v
Modelo LLM
```

El modelo recibe información adicional obtenida del documento antes de generar la respuesta.

---

# 5.6 Generación de respuestas

El modelo genera respuestas utilizando:

- La pregunta del usuario.
- El contexto recuperado.
- Las instrucciones del sistema.

El sistema evita generar información no respaldada indicando cuando no dispone de información suficiente.

---

# 5.7 Memoria conversacional

El asistente mantiene un historial de conversación.

Ejemplo:

Usuario:

> ¿Qué zona de Tenerife concentra más hoteles de lujo?

Asistente:

> La zona es Costa Adeje.

Usuario:

> ¿Qué playa recomiendas allí?

El sistema interpreta "allí" utilizando el contexto anterior.

---

# 5.8 Function Calling

Se implementó una herramienta externa:

```
get_weather
```

Su función es obtener información meteorológica.

El flujo es:

```
Usuario
 |
 v
Modelo
 |
 v
Decisión de herramienta
 |
 v
get_weather()
 |
 v
Respuesta final
```

La ejecución queda registrada mediante logging.

---

# 6. Evaluación del sistema

Las pruebas realizadas evalúan diferentes capacidades.

## Prompt 1

Pregunta:

> ¿Qué tiempo hace en Tenerife?

Objetivo:

- Validar Function Calling.

Resultado:

```
En Tenerife hace un tiempo soleado con una temperatura de 24 grados.
```

Estado:

✅ Correcto

---

## Prompt 2

Pregunta:

> ¿Qué actividades pueden realizarse en el Teide?

Objetivo:

- Evaluar recuperación mediante RAG.

Resultado:

El sistema recupera información del documento turístico.

Estado:

✅ Correcto

---

## Prompt 3

Pregunta:

> ¿Cuál es la población de Tenerife?

Objetivo:

- Evaluar comportamiento cuando no existe información.

Resultado:

```
No tengo información suficiente en los documentos.
```

Estado:

✅ Correcto

---

# 7. Evaluación y visualización

## Métricas funcionales

| Prueba | Resultado |
|-|-|
| Function Calling | Correcto |
| Recuperación RAG | Correcto |
| Control de información inexistente | Correcto |

Resultado:

3/3 pruebas funcionales superadas.

---

## Análisis de resultados

Las pruebas muestran que el sistema diferencia correctamente entre:

- Consultas meteorológicas.
- Consultas basadas en documentos.
- Consultas fuera del dominio disponible.

---

# 8. Experiencia de usuario

El sistema incorpora:

## Citaciones

Las respuestas incluyen las fuentes utilizadas:

Ejemplo:

```
Fuentes consultadas:
- data/TENERIFE.pdf (página 15)
```

Esto permite al usuario conocer el origen de la información.

---

## Mensajes de error

Cuando la información no está disponible:

```
No tengo información suficiente en los documentos.
```

El sistema evita generar respuestas sin respaldo.

---

# 9. Análisis crítico

## Arquitectura modular

La separación de componentes permite:

- Sustituir modelos.
- Añadir nuevas herramientas.
- Mantener el código organizado.

---

## Ventajas del enfoque RAG

RAG reduce las alucinaciones del modelo al proporcionar información externa antes de generar respuestas.

---

## Limitación de memoria conversacional

Actualmente el sistema utiliza el historial disponible para mantener contexto.

En conversaciones largas o con cambios de tema sería recomendable incorporar una capa adicional que determine qué mensajes del historial son relevantes.

Una posible mejora sería añadir un clasificador de contexto que decida cuándo utilizar memoria anterior.

---

## Function Calling

La integración de herramientas permite ampliar las capacidades del modelo más allá del conocimiento documental.

Sin embargo, en sistemas más complejos sería recomendable incorporar un router de herramientas para gestionar múltiples funciones.

---

# 10. Limitaciones

Las principales limitaciones son:

- Dependencia de la documentación disponible.
- Un único documento como fuente de conocimiento.
- Herramienta meteorológica simulada.
- Evaluación funcional limitada.

---

# 11. Mejoras futuras

Posibles ampliaciones:

- Añadir más documentos turísticos.
- Incorporar APIs reales de meteorología.
- Añadir más herramientas.
- Implementar evaluación automática.
- Incorporar clasificación automática de intención.
- Mejorar gestión de memoria conversacional.
- Mejorar la interfaz web desarrollada con Streamlit, incorporando nuevas funcionalidades y una experiencia de usuario más completa.

---

# 12. Conclusiones

El proyecto demuestra la integración de técnicas actuales de Inteligencia Artificial Generativa:

- Retrieval Augmented Generation.
- Embeddings.
- Bases vectoriales.
- Memoria conversacional.
- Function Calling.

La combinación de estas tecnologías permite construir un asistente capaz de responder consultas específicas, mantener conversaciones naturales y ampliar sus capacidades mediante herramientas externas.

La arquitectura modular desarrollada facilita futuras ampliaciones y proporciona una base adecuada para sistemas conversacionales más avanzados.
