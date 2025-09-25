from fastapi import FastAPI
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
import numpy as np
import json

app = FastAPI(title="ShankarAI RAG Service")

# Load embedding model
embedder = SentenceTransformer('all-MiniLM-L6-v2')

# Sample knowledge base (replace with your data)
knowledge_base = [
    {"content": "ShankarAI is an advanced chatbot platform created by Akarshak18.", "source": "about"},
    {"content": "For technical support, contact the development team.", "source": "support"},
    {"content": "The platform uses FastAPI, Docker, and modern AI technologies.", "source": "tech"},
    {"content": "API keys are required for authentication and rate limiting.", "source": "auth"},
]

# Embed knowledge base
knowledge_embeddings = embedder.encode([item["content"] for item in knowledge_base])

class QueryRequest(BaseModel):
    query: str
    top_k: int = 3

class QueryResponse(BaseModel):
    results: list
    query: str
    timestamp: str

@app.post("/rag/query")
async def rag_query(request: QueryRequest):
    """RAG query endpoint"""
    # Encode query
    query_embedding = embedder.encode([request.query])
    
    # Calculate similarities
    similarities = np.dot(query_embedding, knowledge_embeddings.T)[0]
    
    # Get top-k results
    top_indices = similarities.argsort()[-request.top_k:][::-1]
    results = []
    
    for idx in top_indices:
        if similarities[idx] > 0.3:  # similarity threshold
            results.append({
                "content": knowledge_base[idx]["content"],
                "source": knowledge_base[idx]["source"],
                "similarity": float(similarities[idx])
            })
    
    return QueryResponse(
        results=results,
        query=request.query,
        timestamp=np.datetime64('now').astype(str)
    )

@app.get("/rag/health")
async def health_check():
    return {"status": "healthy", "service": "rag"}