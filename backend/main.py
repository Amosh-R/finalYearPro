from fastapi import FastAPI
from pydantic import BaseModel
from rag_chain import ask_rag

app = FastAPI()

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask_question(q: Question):
    answer = ask_rag(q.question)
    return {"answer": answer}
