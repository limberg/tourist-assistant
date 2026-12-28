from tourist_assistant.memory.conversation import Conversation


def test_history_is_trimmed():

    conversation = Conversation()

    for i in range(15):
        conversation.add_user_message(f"Mensaje {i}")

    history = conversation.get_history()

    assert len(history) == 10
