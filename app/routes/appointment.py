from fastapi import APIRouter
from app.services.followup_service import create_followup_from_template
from app.db.session import SessionLocal
from app.models.patient_db import Patient  # your DB model
from app.models.appointment import Appointment

router = APIRouter()

@router.put("/complete/{appointment_id}")
def complete_appointment(appointment_id: int):
    db = SessionLocal()

    try:
        appointment = db.query(Appointment).filter(
            Appointment.id == appointment_id
        ).first()

        if not appointment:
            return {"error": "Appointment not found"}

        patient = db.query(Patient).filter(
            Patient.id == appointment.patient_id
        ).first()

        if not patient:
            return {"error": "Patient not found"}

        # mark completed
        appointment.status = "Completed"
        db.commit()

        # 🔥 trigger follow-up
        create_followup_from_template(patient, appointment_id)

        return {"message": "Appointment completed & follow-up created"}

    finally:
        db.close()

