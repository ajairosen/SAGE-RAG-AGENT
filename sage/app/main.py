from fastapi import FastAPI
from pydantic import BaseModel
from app.graph import rag_graph

app = FastAPI()

@app.get("/ping")
def ping():
    return {"status": "ok"}

class AskRequest(BaseModel):
    question : str
    
@app.post("/ask")
def ask(request: AskRequest):
    result = rag_graph.invoke({'question':request.question})
    
    return {
        'question':request.question,
        'answer':result['answer'],
        'retrieved_from':result['sources']
    }