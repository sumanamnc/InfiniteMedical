from app.services.email_service import send_email
from app.services.sms_service import send_sms


def send_appointment_reminder(patient_email: str, patient_phone: str):
    """
    Send both Email + SMS reminder
    """

    send_email(
        to_email=patient_email,
        subject="Appointment Reminder",
        message="Reminder: Your appointment is scheduled soon."
    )

    send_sms(
        to_phone=patient_phone,
        message="Reminder: Your appointment is scheduled soon."
    )

    return {"status": "Reminder sent successfully"}
