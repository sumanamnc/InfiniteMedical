from fastapi import APIRouter, Query
from app.services.analytics_service import get_dashboard_metrics

router = APIRouter()

@router.get("/dashboard")
def dashboard_metrics(
    start_date: str = Query(None),
    end_date: str = Query(None),
    doctor: str = Query(None)
):
    return get_dashboard_metrics(start_date, end_date, doctor)