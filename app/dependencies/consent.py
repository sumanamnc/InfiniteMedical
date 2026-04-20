from fastapi import HTTPException


def check_consent(patient_id: int, user_id: int, category: str):
    """
    Replace with DB JOIN later.
    """

    # TEMP: allow only if category = LAB_REPORTS
    if category != "LAB_REPORTS":
        raise HTTPException(status_code=403, detail="Consent missing")

    return True
