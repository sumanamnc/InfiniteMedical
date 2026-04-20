from sqlalchemy import Column, Integer, String, Date, Time
from app.db.base import Base

class Appointment(Base):
    __tablename__ = "appointments"

    id = Column(Integer, primary_key=True, index=True)
    doctor_id = Column(Integer)
    patient_id = Column(Integer)
    patient_name = Column(String)
    appointment_date = Column(Date)
    appointment_time = Column(Time)
    status = Column(String)
    visit_duration = Column(Integer)
    followup_date = Column(Date)

    # ⭐ IMPORTANT
    patient_id = Column(Integer)