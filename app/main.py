
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from uuid import uuid4

from app.services.chatbot import get_chatbot_response
from app.services.memory_service import (
    get_history,
    add_message,
    clear_history
)

app = FastAPI(
    title="Cloud Counselage Internship Chatbot",
    version="1.0"
)

templates = Jinja2Templates(directory="app/templates")


class ChatRequest(BaseModel):
    message: str
    session_id: str | None = None


class ClearRequest(BaseModel):
    session_id: str


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"request": request}
    )


@app.post("/chat")
def chat(request: ChatRequest):

    session_id = request.session_id or str(uuid4())

    history = get_history(session_id)

    answer = get_chatbot_response(
        request.message,
        history
    )

    add_message(session_id, "user", request.message)
    add_message(session_id, "model", answer)

    return {
        "question": request.message,
        "answer": answer,
        "session_id": session_id
    }


@app.post("/clear-chat")
def clear_chat(request: ClearRequest):

    clear_history(request.session_id)

    return {"message": "Conversation cleared successfully"}

#python -m uvicorn app.main:app --reload