import logging
from pathlib import Path


def setup_logging() -> None:
    """Configura el sistema de logging."""

    log_dir = Path("logs")
    log_dir.mkdir(
        exist_ok=True,
    )

    logging.basicConfig(
        level=logging.INFO,
        format=("%(asctime)s | %(levelname)s | %(name)s | %(message)s"),
        handlers=[
            logging.FileHandler(
                log_dir / "tourist_assistant.log",
                encoding="utf-8",
            ),
            logging.StreamHandler(),
        ],
    )
