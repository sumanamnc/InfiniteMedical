from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.models.followup import FollowUpTemplate

router = APIRouter()


# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ✅ GET ALL FOLLOW-UP TEMPLATES
@router.get("/followup-templates")
def get_all_followup_templates(db: Session = Depends(get_db)):
    followups = db.query(FollowUpTemplate).all()

    return [
        {
            "id": f.id,
            "name": f.name,
            "condition": f.condition,
            "days_after": f.days_after,
            "message": f.message
        }
        for f in followups
    ]