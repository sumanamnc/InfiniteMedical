
from fastapi import APIRouter
from app.db.session import SessionLocal
from app.models.followup_template import FollowUpTemplate

router = APIRouter()

@router.post("/followup/template")
def create_template(name: str, condition: str, days_after: int, message: str):
    db = SessionLocal()

    template = FollowUpTemplate(
        name=name,
        condition=condition,
        days_after=days_after,
        message=message
    )

    db.add(template)
    db.commit()

    return {"message": "Template created"}

