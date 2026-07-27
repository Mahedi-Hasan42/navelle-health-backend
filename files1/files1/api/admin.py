from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from core.database import get_db, ChatLog, SymptomLog
from collections import Counter

router = APIRouter()

@router.get("/admin/mennie-analytics")
def get_mennie_analytics(db: Session = Depends(get_db)):
    """Mennie™ AI Logic screen এর data (Confidence সহ)"""
    logs = db.query(ChatLog).all()
    
    # Most used questions
    all_messages = [log.user_message.lower() for log in logs]
    word_counts = Counter()
    keywords = ["hot flash", "sleep", "mood", "anxiety", "weight", "brain fog", "fatigue", "period"]
    for msg in all_messages:
        for kw in keywords:
            if kw in msg:
                word_counts[kw] += 1
    
    most_used = [{"question": k, "count": v} for k, v in word_counts.most_common(5)]

    # Recent queries with Confidence Level (ডিজাইনের pic-10 অনুযায়ী)
    recent = db.query(ChatLog).order_by(ChatLog.created_at.desc()).limit(10).all()
    recent_queries = [
        {
            "user_id": log.user_id,
            "question": log.user_message,
            "response_preview": log.ai_response[:100],
            "confidence": f"{log.confidence_score}%",
            "date": log.created_at
        }
        for log in recent
    ]
    
    return {
        "most_used_questions": most_used,
        "recent_queries": recent_queries,
        "total_conversations": len(logs)
    }

@router.get("/admin/symptom-distribution")
def get_symptom_distribution(db: Session = Depends(get_db)):
    logs = db.query(SymptomLog).all()
    distribution = {}
    for log in logs:
        if log.symptom_type not in distribution:
            distribution[log.symptom_type] = 0
        distribution[log.symptom_type] += 1
    return {
        "symptom_distribution": distribution,
        "total_logs": len(logs)
    }

@router.get("/admin/dashboard-stats")
def get_dashboard_stats(db: Session = Depends(get_db)):
    total_chats = db.query(ChatLog).count()
    total_symptoms = db.query(SymptomLog).count()
    unique_users = db.query(ChatLog.user_id).distinct().count()
    return {
        "total_conversations": total_chats,
        "total_symptom_logs": total_symptoms,
        "active_users": unique_users
    }