from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.db.deps import get_db

router = APIRouter()

# -----------------------------
# Risk Score Progression
# -----------------------------
@router.get("/patient/{patient_id}/risk-scores")
def get_risk_scores(patient_id: int, db: Session = Depends(get_db)):

    query = text("""
        SELECT record_date, risk_score
        FROM patient_risk_scores
        WHERE patient_id = :patient_id
        ORDER BY record_date
    """)

    result = db.execute(query, {"patient_id": patient_id}).fetchall()

    data = []
    for row in result:
        data.append({
            "date": row.record_date.strftime("%Y-%m-%d"),
            "score": row.risk_score
        })

    return data


# -----------------------------
# Appointment Timeline
# -----------------------------
@router.get("/patient/{patient_id}/appointments")
def get_appointments(patient_id: int, db: Session = Depends(get_db)):

    query = text("""
        SELECT appointment_date, status, notes
        FROM patient_appointments
        WHERE patient_id = :patient_id
        ORDER BY appointment_date
    """)

    result = db.execute(query, {"patient_id": patient_id}).fetchall()

    appointments = []
    for row in result:
        appointments.append({
            "date": row.appointment_date.strftime("%Y-%m-%d"),
            "status": row.status,
            "notes": row.notes
        })

    return appointments
