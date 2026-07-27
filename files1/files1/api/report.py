from fastapi import APIRouter
from pydantic import BaseModel
from services.health_report import generate_health_report
from services.goal_suggester import suggest_goals

router = APIRouter()


class ReportRequest(BaseModel):
    user_id: str
    symptom_data: dict


@router.post("/report")
def get_health_report(request: ReportRequest):
    report = generate_health_report(request.symptom_data)
    return {
        "user_id": request.user_id,
        "report": report
    }


@router.post("/goals")
def get_goal_suggestions(request: ReportRequest):
    goals = suggest_goals(request.symptom_data)
    return {
        "user_id": request.user_id,
        "goals": goals
    }
