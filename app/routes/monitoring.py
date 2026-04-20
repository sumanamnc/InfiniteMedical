

from app.services.risk_service import generate_daily_risk


@router.get("/generate-risk")
def generate_risk():
    return generate_daily_risk()

# IN SQL

# CREATE TABLE risk_scores (
#     id SERIAL PRIMARY KEY,
#     patient_id INTEGER,
#     score FLOAT,
#     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
# );

# Score	Risk
# 0–30	Low
# 30–70	Medium
# 70–100	High