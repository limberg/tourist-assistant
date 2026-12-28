weather_tool = {
    "type": "function",
    "name": "get_weather",
    "description": ("Obtiene información meteorológica de una ciudad."),
    "parameters": {
        "type": "object",
        "properties": {
            "city": {
                "type": "string",
                "description": ("Ciudad donde consultar el tiempo."),
            },
        },
        "required": ["city"],
    },
}
