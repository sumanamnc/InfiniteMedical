
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:123456@localhost:5432/infinitemedical"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
autocommit=False,
autoflush=False,
bind=engine
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# CREATE TABLE patient_health_data (
#     id SERIAL PRIMARY KEY,
#     patient_id INT,
#     record_date DATE,
#     weight FLOAT,
#     systolic INT,
#     diastolic INT,
#     glucose FLOAT
# );

# CREATE TABLE patient_health_data (
#     id SERIAL PRIMARY KEY,
#     patient_id INT,
#     record_date DATE,
#     weight FLOAT,
#     systolic INT,
#     diastolic INT,
#     glucose FLOAT
# );