from fastapi import APIRouter
from pydantic import BaseModel
from services.insights import generate_insights

router = APIRouter()

class InsightsRequest(BaseModel):
    symptom_data: dict

@router.post("/insights")
def get_insights(request: InsightsRequest):
    insights = generate_insights(request.symptom_data)
    return {"insights": insights}