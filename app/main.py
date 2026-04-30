from fastapi import FastAPI
from pydantic import BaseModel
from app.rag import RetailRAG
from app.claude_client import ask_claude
from app.prompts import SYSTEM_PROMPT

app = FastAPI(title="Claude RAG Retail Policy Assistant")

rag = RetailRAG()
rag.ingest_file("data/retail_policy.txt")

class QuestionRequest(BaseModel):
    question: str

@app.post("/ask")
def ask_policy_question(request: QuestionRequest):
    context_chunks = rag.retrieve(request.question)

    user_prompt = f"""
    Context:
    {context_chunks}

    Question:
    {request.question}
    """

    answer = ask_claude(SYSTEM_PROMPT, user_prompt)

    return {
        "question": request.question,
        "retrieved_context": context_chunks,
        "answer": answer
    }