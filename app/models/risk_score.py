
from sqlalchemy import Column, Integer, Float, DateTime
from datetime import datetime
from app.db.base import Base


class RiskScore(Base):
    __tablename__ = "risk_scores"

    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer)
    score = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
