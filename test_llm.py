import asyncio
from backend.services.llm_service import query_llm

async def test():
    prompt = "Привет! Как дела? Ответь кратко, одно предложение."
    print(f"Запрос к Ollama: {prompt}")
    answer = await query_llm(prompt)
    print(f"Ответ модели:\n{answer}")

asyncio.run(test())
