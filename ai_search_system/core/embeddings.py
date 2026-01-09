import numpy as np
from sentence_transformers import SentenceTransformer

_model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_text(text):
    return _model.encode([text])[0].astype("float32").tobytes()

def cosine(a, b):
    a = np.frombuffer(a, dtype="float32")
    b = np.frombuffer(b, dtype="float32")
    return np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))
