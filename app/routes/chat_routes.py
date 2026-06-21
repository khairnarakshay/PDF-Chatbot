from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.rag_chain import get_answer

router = APIRouter()

class QuestionRequest(BaseModel):
    question: str
    session_id: str
    collection_name: str

@router.post("/ask")
async def ask_question(data: QuestionRequest):

    try:

        answer = get_answer(data.question,data.session_id, data.collection_name)

        return {
            "status": "200",
            "answer": answer
        }

    except Exception as e:

        print("ASK ERROR:", e)

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )