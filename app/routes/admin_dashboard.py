

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.db.database import get_db

router = APIRouter()


@router.get("/admin/clinic-dashboard")
def clinic_dashboard(db: Session = Depends(get_db)):

    # -------------------------------------------------
    # Total Patients
    # -------------------------------------------------

    total_patients_query = text("""
        SELECT COUNT(*) FROM patients
    """)

    total_patients = db.execute(total_patients_query).scalar()


    # -------------------------------------------------
    # Appointment Volume Over Time
    # -------------------------------------------------

    appointment_volume_query = text("""
        SELECT DATE_TRUNC('month', appointment_date) AS month,
               COUNT(*) AS total
        FROM appointments
        GROUP BY month
        ORDER BY month
    """)

    appointment_result = db.execute(appointment_volume_query).fetchall()

    months = []
    appointment_counts = []

    for row in appointment_result:
        months.append(row.month.strftime("%b"))
        appointment_counts.append(row.total)


    # -------------------------------------------------
    # Revenue Metrics (optional billing table)
    # -------------------------------------------------

    revenue_query = text("""
        SELECT COALESCE(SUM(amount),0) FROM billing
    """)

    try:
        revenue = db.execute(revenue_query).scalar()
    except:
        revenue = 0


    # -------------------------------------------------
    # Staff Performance
    # -------------------------------------------------

    staff_query = text("""
        SELECT doctor_id, COUNT(*) AS total_visits
        FROM appointments
        GROUP BY doctor_id
        ORDER BY total_visits DESC
    """)

    staff_result = db.execute(staff_query).fetchall()

    staff = []

    for row in staff_result:
        staff.append({
            "doctor": f"Doctor {row.doctor_id}",
            "visits": row.total_visits
        })


    # -------------------------------------------------
    # Patient Demographics
    # -------------------------------------------------

    demographic_query = text("""
        SELECT gender, COUNT(*) AS total
        FROM patients
        GROUP BY gender
    """)

    demographic_result = db.execute(demographic_query).fetchall()

    demographics = []

    for row in demographic_result:
        demographics.append({
            "gender": row.gender,
            "count": row.total
        })


    # -------------------------------------------------
    # Final Response
    # -------------------------------------------------

    return {
        "total_patients": total_patients,
        "revenue": revenue,

        "appointment_volume": {
            "months": months,
            "counts": appointment_counts
        },

        "staff_performance": staff,

        "demographics": demographics
    }

