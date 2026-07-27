from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from services.mennie_chat import chat_with_mennie
from core.database import get_db, ChatLog
import random

router = APIRouter()

class ChatRequest(BaseModel):
    user_id: str
    message: str
    chat_history: list = []
    symptom_context: dict = None

class ChatResponse(BaseModel):
    reply: str
    user_id: str

@router.post("/chat", response_model=ChatResponse)
def send_message(request: ChatRequest, db: Session = Depends(get_db)):
    # Mennie থেকে reply নেওয়া
    reply = chat_with_mennie(
        user_message=request.message,
        chat_history=request.chat_history,
        symptom_context=request.symptom_context
    )
    
    # ডামি কনফিডেন্স স্কোর (ডিজাইন অনুযায়ী ৮৫-৯৯%)
    mock_confidence = round(random.uniform(85.0, 99.0), 2)

    # Database এ save করা
    log = ChatLog(
        user_id=request.user_id,
        user_message=request.message,
        ai_response=reply,
        confidence_score=mock_confidence
    )
    db.add(log)
    db.commit()
    
    return ChatResponse(reply=reply, user_id=request.user_id)

@router.get("/chat/history/{user_id}")
def get_chat_history(user_id: str, db: Session = Depends(get_db)):
    logs = db.query(ChatLog).filter(ChatLog.user_id == user_id).all()
    return [
        {
            "user_message": log.user_message,
            "ai_response": log.ai_response,
            "confidence": f"{log.confidence_score}%",
            "created_at": log.created_at
        }
        for log in logs
    ]