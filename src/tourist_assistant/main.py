from tourist_assistant.assistant.tourist_assistant import TouristAssistant


def main() -> None:
    assistant = TouristAssistant()

    response = assistant.chat("Me llamo Julio")

    print(response)

    response = assistant.chat("¿Cómo me llamo?")

    print(response)


if __name__ == "__main__":
    main()
