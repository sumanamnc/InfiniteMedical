# app/models/followup.py

from sqlalchemy import Column, Integer, String
from app.db.base import Base

class FollowUpTemplate(Base):
    __tablename__ = "followup_templates"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    condition = Column(String)
    days_after = Column(Integer)
    message = Column(String)