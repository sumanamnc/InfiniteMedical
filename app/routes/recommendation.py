from fastapi import APIRouter
from app.services.recommendation_service import generate_recommendations

router = APIRouter()


@router.post("/generate")

def get_recommendations(data: dict):

    condition = data.get("condition")
    symptoms = data.get("symptoms")
    
    result = generate_recommendations(condition, symptoms)

    return result