from app.db.session import SessionLocal
from app.models.patient import Patient
from app.models.risk_score import RiskScore
from app.services.anomaly_service import predict_anomaly


# ✅ Calculate risk score
def calculate_risk(heart_rate, systolic_bp, diastolic_bp):
    score = 0

    # Heart rate
    if heart_rate < 60 or heart_rate > 100:
        score += 30
    else:
        score += 10

    # Blood pressure
    if systolic_bp > 140 or diastolic_bp > 90:
        score += 30
    else:
        score += 10

    # ML anomaly
    result = predict_anomaly(heart_rate, systolic_bp, diastolic_bp)

    if result["prediction"] == "Anomaly":
        score += 40

    return min(score, 100)


# ✅ Generate daily risk for all patients
def generate_daily_risk():
    db = SessionLocal()

    try:
        patients = db.query(Patient).all()

        results = []

        for p in patients:
            if p.heart_rate and p.systolic_bp and p.diastolic_bp:

                score = calculate_risk(
                    p.heart_rate,
                    p.systolic_bp,
                    p.diastolic_bp
                )

                risk = RiskScore(
                    patient_id=p.id,
                    score=score
                )

                db.add(risk)

                results.append({
                    "patient_id": p.id,
                    "score": score
                })

        db.commit()
        return results

    finally:
        db.close()

