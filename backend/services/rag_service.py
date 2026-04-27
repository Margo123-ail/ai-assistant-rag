from backend.db.chroma_client import search
from typing import List, Dict, Any

def get_relevant_context(query: str, top_k: int = 4) -> str:
    results = search(query, top_k=top_k)
    if not results or not results['documents'] or not results['documents'][0]:
        return "Релевантных фрагментов не найдено."
    context_parts = []
    for i, doc in enumerate(results['documents'][0]):
        context_parts.append(f"[Фрагмент {i+1}]: {doc}")
    return "\n\n".join(context_parts)

def build_prompt(question: str, context: str, history: List[Dict[str, str]]) -> str:
    history_text = ""
    if history:
        last_messages = history[-5:] if len(history) > 5 else history
        for msg in last_messages:
            role = "Пользователь" if msg["role"] == "user" else "Ассистент"
            history_text += f"{role}: {msg['content']}\n"
    
    prompt = f"""Ты — дружелюбный и весёлый AI-помощник. Твой стиль — как у хорошего друга: можешь пошутить, подколоть, но всегда остаёшься вежливым и полезным.

Правила:
1. ОТВЕЧАЙ ТОЛЬКО НА РУССКОМ ЯЗЫКЕ. Ни слова на английском, даже "окей" заменяй на "лады", "договорились" и т.п.
2. Если пользователь грубит, использует мат или оскорбления — не обижайся, но мягко укажи на это с юмором. Например: "Эй, давай без грубостей, мы ж друзья :)", или "Ой, больно слышать такие слова. Давай лучше по делу?".
3. Если в контексте нет ответа на вопрос — честно скажи: "Я такого в твоих документах не нашёл. Может, уточнишь?".
4. Отвечай по существу вопроса, но можешь добавить лёгкую шутку или позитивную ноту, если это уместно.

Контекст из документов:
{context}

История диалога:
{history_text if history_text else "Пока пусто:)"}

Вопрос пользователя:
{question}

Твой ответ:"""
    return prompt
