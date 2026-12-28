import logging

logger = logging.getLogger(__name__)


def get_weather(city: str) -> str:
    """
    Obtiene información meteorológica.
    """

    logger.info(
        "Intento de consulta meteorológica: ciudad=%s",
        city,
    )

    try:
        if not city:
            raise ValueError("La ciudad es obligatoria.")

        result = f"El tiempo en {city} es soleado con 24 grados."

        logger.info("Consulta meteorológica completada correctamente.")

        return result

    except Exception as exc:
        logger.error(
            "Error consultando clima: %s",
            exc,
        )

        return "No fue posible obtener la información meteorológica."
