import os
import faiss
import pickle
import numpy as np
from app.rag.embeddings import embed_texts

BASE_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE_DIR, "faiss.index")
META_PATH = os.path.join(BASE_DIR, "meta.pkl")

EMBED_DIM = 384  # all-MiniLM-L6-v2


def ensure_dir():
    os.makedirs(BASE_DIR, exist_ok=True)


def reset_db():
    ensure_dir()
    index = faiss.IndexFlatL2(EMBED_DIM)
    texts = []
    save_db(index, texts)
    return index, texts


def load_db():
    ensure_dir()

    if os.path.exists(DB_PATH) and os.path.exists(META_PATH):
        index = faiss.read_index(DB_PATH)
        with open(META_PATH, "rb") as f:
            texts = pickle.load(f)

        # Safety check
        if index.ntotal != len(texts):
            print("⚠️ FAISS index mismatch detected. Resetting DB.")
            return reset_db()

        return index, texts

    return reset_db()


def save_db(index, texts):
    ensure_dir()
    faiss.write_index(index, DB_PATH)
    with open(META_PATH, "wb") as f:
        pickle.dump(texts, f)


def add_texts(new_texts):
    index, texts = load_db()

    vectors = embed_texts(new_texts)
    vectors = np.array(vectors).astype("float32")

    index.add(vectors)
    texts.extend(new_texts)

    save_db(index, texts)


def search(query, k=3):
    index, texts = load_db()

    if index.ntotal == 0:
        return []

    vector = embed_texts([query])
    vector = np.array(vector).astype("float32")

    D, I = index.search(vector, k)

    results = []
    for idx in I[0]:
        if 0 <= idx < len(texts):
            results.append(texts[idx])

    return results
