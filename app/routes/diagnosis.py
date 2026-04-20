from fastapi import APIRouter

router = APIRouter()

@router.post("/diagnose")
def diagnose(symptoms: list[str]):

    predictions = [
        {
            "condition": "Flu",
            "probability": 0.72,
            "matched_symptoms": ["fever", "cough"]
        },
        {
            "condition": "Cold",
            "probability": 0.18,
            "matched_symptoms": ["sneezing"]
        }
    ]

    return {
        "ranked_conditions": predictions,
        "disclaimer": "This is not a diagnosis. Please consult your doctor."
    }
