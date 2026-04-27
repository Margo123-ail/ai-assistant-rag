from fastapi import APIRouter, UploadFile, File, HTTPException
from backend.services.embedding_service import chunk_text, get_embeddings
from backend.db.chroma_client import add_documents
import PyPDF2
import io
import uuid

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    # Проверяем расширение
    if not (file.filename.endswith('.txt') or file.filename.endswith('.pdf')):
        raise HTTPException(400, "Only TXT or PDF files are allowed")
    
    # Читаем файл
    contents = await file.read()
    text = ""
    
    if file.filename.endswith('.txt'):
        text = contents.decode('utf-8')
    elif file.filename.endswith('.pdf'):
        pdf_reader = PyPDF2.PdfReader(io.BytesIO(contents))
        for page in pdf_reader.pages:
            text += page.extract_text() or ""
    
    if not text.strip():
        raise HTTPException(400, "Could not extract text from file")
    
    # Разбиваем на чанки
    chunks = chunk_text(text, chunk_size=500, overlap=50)
    if not chunks:
        raise HTTPException(400, "Text is too short")
    
    # Создаём эмбеддинги
    embeddings = get_embeddings(chunks)
    
    # Подготавливаем документы для Chroma
    documents = chunks
    metadatas = [{"source": file.filename, "chunk": i} for i in range(len(chunks))]
    ids = [str(uuid.uuid4()) for _ in range(len(chunks))]
    
    # Сохраняем
    add_documents(documents, metadatas, ids)
    
    return {"message": f"Uploaded {file.filename}, {len(chunks)} chunks indexed"}
