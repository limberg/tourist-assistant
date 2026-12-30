import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()


class Settings:
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")

    MODEL_NAME: str = "gpt-4.1-mini"

    EMBEDDING_MODEL = "text-embedding-3-small"

    VECTOR_STORE_PATH: Path = Path("storage/faiss")

    TEMPERATURE: float = 0.2

    TOP_P: float = 0.9

    MAX_OUTPUT_TOKENS: int = 500


settings = Settings()
