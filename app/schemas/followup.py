from pydantic import BaseModel

class FollowUpRequest(BaseModel):
    patient_id: int
    appointment_id: int

    model_config = {
        "json_schema_extra": {
            "example": {
                "patient_id": 1,
                "appointment_id": 101
            }
        }
    }
