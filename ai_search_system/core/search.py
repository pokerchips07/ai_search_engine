from core.storage import fetch_chunks
from core.embeddings import embed_text, cosine
from core.stewardship import allow_answer

def search(query, filename_only=False):
    q_emb = embed_text(query)
    results = []

    for _, source, fname, content, emb in fetch_chunks():
        if filename_only and query.lower() not in fname.lower():
            continue
        score = cosine(q_emb, emb) if emb else 0
        if allow_answer(score):
            results.append({
                "source": source,
                "filename": fname,
                "confidence": round(score,3),
                "snippet": content[:300]
            })

    return sorted(results, key=lambda x: x["confidence"], reverse=True)
