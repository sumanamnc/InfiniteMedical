from fastapi import APIRouter

router = APIRouter()

@router.get("/health/trends")
def get_health_trends():
    return {
        "weight": [
            {"date": "2024-01-01", "value": 70},
            {"date": "2024-02-01", "value": 72}
        ],
        "bp": [
            {"date": "2024-01-01", "systolic": 120, "diastolic": 80}
        ],
        "glucose": [
            {"date": "2024-01-01", "value": 95}
        ]
    }

