def test_chatbot_response():
    from app.services.chatbot import get_chatbot_response

    answer = get_chatbot_response(
        "what is internship duration"
    )

    assert answer is not None
    assert len(answer) > 0