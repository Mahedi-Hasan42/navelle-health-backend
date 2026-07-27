from fastapi import APIRouter
from pydantic import BaseModel
from services.insights import generate_insights

router = APIRouter()


class InsightsRequest(BaseModel):
    user_id: str
    symptom_data: dict


@router.post("/insights")
def get_insights(request: InsightsRequest):
    insights = generate_insights(request.symptom_data)
    return {
        "user_id": request.user_id,
        "insights": insights
    }
