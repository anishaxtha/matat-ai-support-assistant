
from fastapi import FastAPI
from pydantic import BaseModel

from retrieval import search_documents
from generator import generate_answer

app = FastAPI(title="Tavor Trail Gear AI Assistant")


class QuestionRequest(BaseModel):
    question: str


@app.post("/ask")
def ask_question(request: QuestionRequest):

    question = request.question

    retrieved_chunks = search_documents(question)

   
    context = "\n\n".join(
        f"Source: {chunk['document']}\n{chunk['content']}"
        for chunk in retrieved_chunks
    )

    
    answer = generate_answer(question, context)

    
    unknown_phrases = [
        "i do not know",
        "not available in the provided context",
        "information is not available"
    ]

    answerable = not any(
        phrase in answer.lower()
        for phrase in unknown_phrases
    )

    return {
        "answer": answer,
        "answerable": answerable,
        "sources": retrieved_chunks[:5] if answerable else []
    }
