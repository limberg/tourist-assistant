from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document


class Retriever:
    """Recupera documentos relevantes."""

    def __init__(
        self, vector_store: FAISS, k: int = 1, search_type: str = "similarity"
    ) -> None:
        """
        Inicializa el recuperador de documentos.

        Args:
            vector_store:
                Índice vectorial FAISS sobre el que se realizarán las búsquedas.

            k:
                Número máximo de documentos (chunks) que se devolverán para
                cada consulta.

            search_type:
                Estrategia de recuperación utilizada por LangChain.

                Valores más habituales:

                - "similarity":
                    Devuelve los k documentos más similares a la consulta.

                - "mmr":
                    (Maximal Marginal Relevance)
                    Devuelve documentos relevantes intentando reducir la
                    redundancia entre ellos.

                - "similarity_score_threshold":
                    Devuelve únicamente documentos cuya similitud supere un
                    determinado umbral (requiere configurar score_threshold).
        """

        # Configura el comportamiento del Retriever.
        #
        # search_type define el algoritmo de recuperación que utilizará LangChain.
        #
        # search_kwargs contiene los parámetros específicos de dicho algoritmo.
        # En este proyecto únicamente limitamos el número máximo de documentos
        # recuperados (k).
        #
        # Ejemplos:
        #
        # similarity:
        #     {"k": 3}
        #
        # mmr:
        #     {
        #         "k": 5,
        #         "fetch_k": 20,
        #         "lambda_mult": 0.5,
        #     }
        #
        # similarity_score_threshold:
        #     {
        #         "score_threshold": 0.8,
        #         "k": 5,
        #     }
        self._retriever = vector_store.as_retriever(
            search_type=search_type,
            search_kwargs={
                "k": k,
            },
        )

    def retrieve(
        self,
        query: str,
    ) -> list[Document]:
        """
        Recupera los documentos más relevantes para una consulta.

        Args:
            query:
                Pregunta o texto introducido por el usuario.

        Returns:
            Lista de documentos ordenados por relevancia.
        """

        return self._retriever.invoke(query)
