from app.rag.vector_db import add_texts

def ingest_document(text: str):
    chunks = []

    chunk_size = 500
    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i+chunk_size])

    add_texts(chunks)
