from fastapi import FastAPI
from pydantic import BaseModel
from app.llm import ask as generate_answer

app = FastAPI()

@app.get("/ping")
def ping():
    return {"status": "ok"}

class AskRequest(BaseModel):
    question:str

@app.post("/ask")
def ask(request:AskRequest):
    answer = generate_answer(request.question)
    return {
        "question": request.question,
        "answer": answer
    }