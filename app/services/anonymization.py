def anonymize(patient_data: dict):

    # Remove identifiers if present
    patient_data.pop("patient_id", None)
    patient_data.pop("name", None)

    return patient_data
