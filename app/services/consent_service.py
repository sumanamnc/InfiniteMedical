from app.db.postgres import get_db_connection

def check_consent(patient_id: str):

    conn = get_db_connection()
    cursor = conn.cursor()

    query = """
    SELECT consent_given
    FROM patient_consent
    WHERE patient_id = %s
    """

    cursor.execute(query, (patient_id,))
    result = cursor.fetchone()

    cursor.close()
    conn.close()

    if not result or result[0] is False:
        raise PermissionError("Consent not given for this patient ❌")

    return True
