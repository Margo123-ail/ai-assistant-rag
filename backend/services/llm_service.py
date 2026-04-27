import httpx
import logging
from backend.config import OLLAMA_URL, OLLAMA_MODEL

logger = logging.getLogger(__name__)

async def query_llm(prompt: str, timeout: int = 60) -> str:
    url = f"{OLLAMA_URL}/api/generate"
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }
    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            response = await client.post(url, json=payload)
            response.raise_for_status()
            data = response.json()
            return data["response"].strip()
    except httpx.TimeoutException:
        logger.error("Таймаут при запросе к Ollama")
        return "Извините, модель не ответила вовремя. Попробуйте позже."
    except Exception as e:
        logger.error(f"Ошибка запроса к Ollama: {e}")
        return "Произошла ошибка при обращении к LLM."
