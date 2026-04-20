from fastapi import APIRouter
from app.services.recommendation_service import generate_recommendations

router = APIRouter()

@router.post("/")
def predict(symptoms: list[str]):

    predictions = [
        {
            "condition": "Flu",
            "probability": 0.72,
            "matched_symptoms": ["fever", "cough"]
        },
        {
            "condition": "Common Cold",
            "probability": 0.18,
            "matched_symptoms": ["sneezing", "runny nose"]
        },
        {
            "condition": "Allergy",
            "probability": 0.10,
            "matched_symptoms": ["itchy eyes"]
        }
    ]

    # Sort predictions
    predictions = sorted(predictions, key=lambda x: x["probability"], reverse=True)

    # Convert probabilities to percentage
    for item in predictions:
        item["probability"] = f"{round(item['probability'] * 100, 1)}%"
    # Top condition
    top_condition = predictions[0]["condition"]

    # Recommendations
    advice = generate_recommendations(top_condition, symptoms)


    # Final Response
    return {
        "ranked_conditions": predictions,
        "recommendations": advice,
        "DISCLAIMER": "THIS IS NOT A DIAGNOSIS. PLEASE CONSULT YOUR DOCTOR."
    }
