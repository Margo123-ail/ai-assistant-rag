import chromadb
from chromadb.utils import embedding_functions
import os

CHROMA_PATH = os.getenv("CHROMA_PATH", "./chroma_db")

# Используем ту же модель, что и для эмбеддингов текста
def get_chroma_client():
    # Создаём клиент с постоянным хранилищем (данные не теряются)
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    return client

def get_or_create_collection(name: str = "knowledge_base"):
    client = get_chroma_client()
    # Используем ту же модель sentence-transformers, но Chroma умеет работать с эмбеддингами напрямую
    # Для поиска мы будем передавать уже готовые эмбеддинги, поэтому нам нужна функция-заглушка.
    # Chroma может сам создавать эмбеддинги, но мы будем использовать свои (чтобы не зависеть)
    collection = client.get_or_create_collection(
        name=name,
        embedding_function=embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
    )
    return collection

def add_documents(documents: list, metadatas: list, ids: list):
    collection = get_or_create_collection()
    collection.add(
        documents=documents,
        metadatas=metadatas,
        ids=ids
    )
    return True

def search(query: str, top_k: int = 4):
    collection = get_or_create_collection()
    results = collection.query(
        query_texts=[query],
        n_results=top_k
    )
    return results
