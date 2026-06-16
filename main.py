"""
main.py - ShopSense semantic product search API.

On startup it loads the product dataset, builds an in-memory vector index by
embedding each product (name + description) with a local sentence-transformers
model, and exposes a REST endpoint:

    GET /search/semantic?query=<text>&top_k=<n>

The query is embedded with the same model and compared to the product embeddings
with cosine similarity; the top-N most similar products are returned as JSON.
"""

import numpy as np
import pandas as pd
from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

DATA_FILE = "products.csv"
MODEL_NAME = "all-MiniLM-L6-v2"

app = FastAPI(title="ShopSense Semantic Search API")

# --- Build the in-memory vector index once, at startup ---
print("Loading products and embedding model (first run downloads the model)...")
products = pd.read_csv(DATA_FILE)
# Combine name + description so the search matches on both
corpus = (products["name"] + ". " + products["description"]).tolist()
model = SentenceTransformer(MODEL_NAME)
product_embeddings = model.encode(corpus, show_progress_bar=True)
print(f"Indexed {len(products)} products.")


def semantic_search(query: str, top_k: int):
    """Embed the query and return the top_k most similar products."""
    query_embedding = model.encode([query])
    scores = cosine_similarity(query_embedding, product_embeddings)[0]
    top_indices = np.argsort(scores)[::-1][:top_k]   # highest similarity first

    results = []
    for idx in top_indices:
        row = products.iloc[idx]
        results.append({
            "product_id": int(row["product_id"]),
            "name": row["name"],
            "description": row["description"],
            "category": row["category"],
            "price": float(row["price"]),
            "similarity": round(float(scores[idx]), 4),
        })
    return results


@app.get("/search/semantic")
def search_semantic(
    query: str = Query(..., description="Natural language search query"),
    top_k: int = Query(5, ge=1, le=20, description="How many results to return"),
):
    """Semantic search endpoint."""
    if not query.strip():
        return JSONResponse(status_code=400, content={"error": "query is required"})
    return {"query": query, "results": semantic_search(query, top_k)}


@app.get("/")
def root():
    """Simple usage hint."""
    return {"message": "Semantic search API. Try GET /search/semantic?query=cozy reading nook chair&top_k=5"}
