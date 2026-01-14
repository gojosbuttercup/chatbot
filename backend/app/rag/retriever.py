from app.rag.vector_db import search

def retrieve_context(query: str):
    results = search(query, k=3)
    return "\n".join(results)
