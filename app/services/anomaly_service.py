import numpy as np
from app.models.anomaly_model import AnomalyModel
from app.db.session import SessionLocal
from app.models.patient import Patient
from app.models.anomaly_log import AnomalyLog

model = AnomalyModel()


# ✅ Get training data from DB
def get_training_data():
    db = SessionLocal()
    try:
        patients = db.query(Patient).all()

        data = []
        for p in patients:
            if (
                p.heart_rate is not None and
                p.systolic_bp is not None and
                p.diastolic_bp is not None
            ):
                data.append([
                    p.heart_rate,
                    p.systolic_bp,
                    p.diastolic_bp
                ])

        return np.array(data)

    finally:
        db.close()


# ✅ Train model
def train_model():
    data = get_training_data()

    if data is None or len(data) == 0:
        return "No patient data available!"

    model.train(data)
    return f"Model trained with {len(data)} records"


# ✅ Save prediction to DB
def save_result(heart_rate, systolic_bp, diastolic_bp, result):
    db = SessionLocal()
    try:
        log = AnomalyLog(
            heart_rate=heart_rate,
            systolic_bp=systolic_bp,
            diastolic_bp=diastolic_bp,
            result=result
        )
        db.add(log)
        db.commit()
    finally:
        db.close()


# ✅ Predict anomaly
def predict_anomaly(heart_rate, systolic_bp, diastolic_bp):
    try:
        model.load()
    except:
        train_model()

    input_data = np.array([[heart_rate, systolic_bp, diastolic_bp]])

    result = model.predict(input_data)
    prediction = result[0]

    # Save result
    save_result(heart_rate, systolic_bp, diastolic_bp, prediction)

    return {
        "input": {
            "heart_rate": heart_rate,
            "systolic_bp": systolic_bp,
            "diastolic_bp": diastolic_bp
        },
        "prediction": prediction
    }
