
from app.services.faq_service import get_faq_answer
from app.services.ai_service import get_ai_response


def get_chatbot_response(question, history=None):

    faq_answer = get_faq_answer(question)

    if faq_answer:
        return faq_answer

    return get_ai_response(question, history)
