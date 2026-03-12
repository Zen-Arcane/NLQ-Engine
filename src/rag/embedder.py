# Author : ZenArcane 
# Symmetric embedding model is used here since query is short and document also is not long.

from sentence_transformers import SentenceTransformer

_model = None

def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer("all-MiniLM-L6-v2")
    return _model

def embed_documents(documents):
    model = get_model()
    return model.encode(documents)

def embed_query(query):
    model = get_model()
    return model.encode([query])

