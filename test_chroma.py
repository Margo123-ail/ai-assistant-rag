from backend.services.embedding_service import chunk_text, get_embedding
from backend.db.chroma_client import add_documents, search
import uuid

# Тестовый текст для индексации
test_text = "Python — это высокоуровневый язык программирования. " * 20
chunks = chunk_text(test_text, chunk_size=200, overlap=30)

docs = []
metadatas = []
ids = []

for i, chunk in enumerate(chunks):
    docs.append(chunk)
    metadatas.append({"source": "test", "index": i})
    ids.append(f"test_{i}")

# Добавляем в базу Chroma
print("Добавляем чанки в Chroma...")
add_documents(documents=docs, metadatas=metadatas, ids=ids)
print("✅ Добавлено")

# Поиск
query = "какой язык программирования высокоуровневый?"
print(f"\nПоиск по запросу: '{query}'")
results = search(query, top_k=2)

print("\nРезультаты поиска:")
for i, doc in enumerate(results['documents'][0]):
    print(f"{i+1}. {doc[:150]}...")
