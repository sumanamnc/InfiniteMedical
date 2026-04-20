from app.services.access_control import check_access
from app.services.consent_service import check_consent
from app.services.patient_service import fetch_patient_features
from app.services.anonymization import anonymize


def run_prediction(patient_id: str, user_role: str):

    # ✅ Access control first
    check_access(user_role)

    # ✅ Consent check
    check_consent(patient_id)

    # Fetch data
    patient_data = fetch_patient_features(patient_id)

    # Anonymize
    safe_data = anonymize(patient_data)

    # Dummy prediction
    return [
        {"condition": "Diabetes Risk", "probability": 78}
    ]
