from fastapi import FastAPI
from pydantic import BaseModel
from app.llm import ask as generate_answer
from app.ingest import model, collection

app = FastAPI()

@app.get("/ping")
def ping():
    return {"status": "ok"}

class AskRequest(BaseModel):
    question : str
    
@app.post("/ask")
def ask(request: AskRequest):
    query_embedding = model.encode([request.question]).tolist()
    results = collection.query(query_embeddings=query_embedding, n_results=2)
    sources = [meta["source"] for meta in results['metadatas'][0]]
    context = "\n\n".join(results['documents'][0])
    
    prompt = f"""Answer the question using only teh context below.
                If the answer isn't in the context say i don't know.
                
                context: {context}
                
                Question : {request.question}"""
    answer = generate_answer(prompt=prompt)
    
    return {
        'question':request.question,
        'answer':answer,
        'retrieved_from':sources
    }