from tourist_assistant.llm.client import OpenAIClient


def main() -> None:
    client = OpenAIClient()

    response = client.ask("Hola")

    print(response)


if __name__ == "__main__":
    main()
