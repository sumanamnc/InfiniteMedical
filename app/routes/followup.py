from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.models.followup import FollowUp

router = APIRouter()


# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ✅ GET ALL FOLLOW-UPS
@router.get("/followups")
def get_all_followups(db: Session = Depends(get_db)):
    followups = db.query(FollowUp).all()

    return [
        {
            "id": f.id,
            "patient_id": f.patient_id,
            "appointment_id": f.appointment_id,
            "followup_date": f.followup_date,
            "status": f.status,
            "reminder_count": f.reminder_count,
            "message": f.message
        }
        for f in followups
    ]


# ✅ GET FOLLOW-UPS BY PATIENT
@router.get("/followups/patient/{patient_id}")
def get_patient_followups(patient_id: int, db: Session = Depends(get_db)):
    followups = db.query(FollowUp).filter(
        FollowUp.patient_id == patient_id
    ).all()

    return [
        {
            "id": f.id,
            "followup_date": f.followup_date,
            "status": f.status,
            "reminder_count": f.reminder_count,
            "message": f.message
        }
        for f in followups
    ]
