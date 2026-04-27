from sentence_transformers import SentenceTransformer
from typing import List
import re

_model = None

def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer('all-MiniLM-L6-v2')
    return _model

def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    text = re.sub(r'\n+', '\n', text)
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        chunk = ' '.join(words[start:start + chunk_size])
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks

def get_embeddings(texts: List[str]) -> List[List[float]]:
    model = get_model()
    return model.encode(texts).tolist()

def get_embedding(text: str) -> List[float]:
    return get_embeddings([text])[0]
