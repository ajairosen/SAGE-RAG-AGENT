from fastapi import FastAPI
from pydantic import BaseModel
from app.ingest import model, collection

app = FastAPI()

@app.get("/ping")
def ping():
    return {"status": "ok"}

class AskRequest(BaseModel):
    question: str
    
@app.post("/ask")
def ask(request: AskRequest):
    query_embedding = model.encode([request.question]).tolist()
    results = collection.query(query_embeddings=query_embedding, n_results=2)
    sources = [meta['source'] for meta in results['metadatas'][0]]
    return {
        'question': request.question,
        'retrieved_from': sources,
        'documents': results['documents'][0]
    }