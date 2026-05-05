from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.db.deps import get_db

router = APIRouter(prefix="/analytics", tags=["Analytics"])


@router.get("/hospital-metrics")
def get_metrics(
    start_date: str = Query(None),
    end_date: str = Query(None),
    doctor: str = Query(None),
    db: Session = Depends(get_db)
):

    query = """
        SELECT appointment_date, status
        FROM appointments
        WHERE 1=1
    """

    params = {}

    if start_date:
        query += " AND appointment_date >= :start_date"
        params["start_date"] = start_date

    if end_date:
        query += " AND appointment_date <= :end_date"
        params["end_date"] = end_date

    # ⚠️ COMMENT doctor filter for now (until confirmed)
    # if doctor:
    #     query += " AND doctor_name = :doctor"
    #     params["doctor"] = doctor

    result = db.execute(text(query), params).fetchall()

    total = len(result)

    cancellations = sum(
        1 for r in result if getattr(r, "status", "") == "Cancelled"
    )

    cancellation_rate = (cancellations / total) * 100 if total else 0

    monthly = {}

    for row in result:
        if not row.appointment_date:
            continue

        month = row.appointment_date.strftime("%b-%y")
        monthly[month] = monthly.get(month, 0) + 1

    return {
        "cancellation_rate": round(cancellation_rate, 2),
        "average_followup_days": 0,   # safe default
        "monthly_new_patients": monthly
    }