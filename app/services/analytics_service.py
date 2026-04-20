from sqlalchemy.orm import Session
from app.models.patient import Patient
from app.database import SessionLocal

def get_dashboard_metrics(start_date=None, end_date=None, doctor=None):

    db: Session = SessionLocal()

    query = db.query(Patient)

    if start_date:
        query = query.filter(Patient.visit_date >= start_date)

    if end_date:
        query = query.filter(Patient.visit_date <= end_date)

    if doctor:
        query = query.filter(Patient.doctor == doctor)

    patients = query.all()

    return {
        "total_patients": len(patients),
        "data": patients
    }