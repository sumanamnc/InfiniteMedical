from sqlalchemy import Column, Integer, String
from app.db.base import Base

class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String)
    gender = Column(String)
    conditions = Column(String)