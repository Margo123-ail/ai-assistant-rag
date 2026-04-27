from backend.services.embedding_service import chunk_text, get_embedding, get_model

print("Загрузка модели (первый раз долго)...")
model = get_model()
print("✅ Модель загружена")

sample = "Привет. Это тест. " * 30
chunks = chunk_text(sample, chunk_size=200, overlap=30)
print(f"📄 Разбито на {len(chunks)} чанков")

if chunks:
    emb = get_embedding(chunks[0])
    print(f"📏 Размер эмбеддинга: {len(emb)} (должно быть 384)")
    print(f"🔢 Первые 5 значений: {emb[:5]}")
