from fastapi import APIRouter
from datetime import datetime, timedelta
from app.core.scheduler import schedule_reminders

router = APIRouter()

@router.post("/create")
def create_appointment():

    appointment_time = datetime.now() + timedelta(minutes=3)

    schedule_reminders(
        appointment_id=1,
        patient_email="sumanamnc18@gmail.com",
        patient_phone="+919886575049",
        doctor_email="sumanamnc18@gmail.com",
        patient="Sumana",
        doctor="Rishita",
        appointment_time=appointment_time,
        timezone="Asia/Kolkata"
    )

    return {"message": "Appointment + reminders scheduled"}