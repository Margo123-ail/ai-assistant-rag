from backend.services.rag_service import get_relevant_context, build_prompt

# 1. Получаем контекст по вопросу
query = "какой язык программирования высокоуровневый?"
context = get_relevant_context(query, top_k=2)
print("=== Контекст из БД ===")
print(context)

# 2. Формируем промпт с пустой историей
prompt = build_prompt(
    question=query,
    context=context,
    history=[]
)
print("\n=== Итоговый промпт ===")
print(prompt)
