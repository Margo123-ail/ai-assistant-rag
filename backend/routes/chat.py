from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from backend.services.rag_service import get_relevant_context, build_prompt
from backend.services.llm_service import query_llm
from backend.db.sqlite_crud import add_message, create_session, get_messages, update_session_title
import asyncio

router = APIRouter()

class ChatRequest(BaseModel):
    session_id: int
    message: str

class ChatResponse(BaseModel):
    response: str
    session_id: int

@router.post("/chat")
async def chat(request: ChatRequest):
    # Получаем историю (последние 10 сообщений для контекста)
    history = get_messages(request.session_id, limit=10)
    # Ищем контекст в векторной БД
    context = get_relevant_context(request.message, top_k=4)
    # Формируем промпт
    prompt = build_prompt(request.message, context, history)
    # Сохраняем вопрос пользователя в БД
    add_message(request.session_id, "user", request.message)
    # Отправляем запрос к LLM
    answer = await query_llm(prompt)
    # Сохраняем ответ ассистента
    add_message(request.session_id, "assistant", answer)
    # Если это первое сообщение в сессии, обновляем заголовок
    if len(history) == 0:
        title = request.message[:30] + "..." if len(request.message) > 30 else request.message
        update_session_title(request.session_id, title)
    return ChatResponse(response=answer, session_id=request.session_id)

@router.post("/sessions/new")
async def new_session():
    session_id = create_session()
    return {"session_id": session_id}
