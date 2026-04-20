
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.db.database import get_db
import csv
import io
import os

router = APIRouter()

# -----------------------------
# CREATE STORAGE FOLDER
# -----------------------------

REPORT_FOLDER = "reports_storage"

if not os.path.exists(REPORT_FOLDER):
    os.makedirs(REPORT_FOLDER)


@router.get("/reports/generate")
def generate_report(
    template: str,
    start_date: str = None,
    end_date: str = None,
    doctor_id: int = None,
    format: str = "csv",
    db: Session = Depends(get_db)
):

    # -----------------------------
    # QUERY SELECTION
    # -----------------------------

    if template == "appointments":

        query = """
            SELECT doctor_id, patient_name, appointment_date, status
            FROM appointments
            WHERE appointment_date BETWEEN :start_date AND :end_date
        """

        params = {
            "start_date": start_date,
            "end_date": end_date
        }

        if doctor_id:
            query += " AND doctor_id = :doctor_id"
            params["doctor_id"] = doctor_id


    elif template == "patients":

        query = """
            SELECT id, full_name, gender, dob, phone
            FROM patients
        """

        params = {}


    elif template == "revenue":

        query = """
            SELECT patient_id, amount
            FROM billing
        """

        params = {}

    else:
        return {"error": "Invalid template"}

    result = db.execute(text(query), params).fetchall()

    if not result:
        return {"message": "No data found"}

    headers = list(result[0]._mapping.keys())

    # SAFE DATA (important for PDF)
    rows = [[str(x) if x is not None else "" for x in row] for row in result]

    # -----------------------------
    # CSV GENERATION
    # -----------------------------

    if format == "csv":

        file_name = f"{template}_report.csv"
        file_path = os.path.join(REPORT_FOLDER, file_name)

        with open(file_path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            writer.writerows(rows)

        # Save metadata
        db.execute(text("""
            INSERT INTO reports (file_name, file_path, file_type, template, created_by, role)
            VALUES (:file_name, :file_path, :file_type, :template, :created_by, :role)
        """), {
            "file_name": file_name,
            "file_path": file_path,
            "file_type": "csv",
            "template": template,
            "created_by": 1,
            "role": "admin"
        })

        db.commit()

        return {
            "message": "CSV report saved",
            "file": file_name
        }

    # -----------------------------
    # PDF GENERATION (FIXED)
    # -----------------------------

    elif format == "pdf":

        try:
            from reportlab.platypus import SimpleDocTemplate, Table, Paragraph
            from reportlab.lib.pagesizes import letter
            from reportlab.lib import colors
            from reportlab.lib.styles import getSampleStyleSheet

            file_name = f"{template}_report.pdf"
            file_path = os.path.join(REPORT_FOLDER, file_name)

            doc = SimpleDocTemplate(file_path, pagesize=letter)

            styles = getSampleStyleSheet()
            elements = []

            # Title
            elements.append(Paragraph(f"{template.upper()} REPORT", styles["Title"]))

            # Table
            table_data = [headers] + rows
            table = Table(table_data)

            table.setStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 1, colors.black),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold")
            ])

            elements.append(table)

            doc.build(elements)

            # Save metadata
            db.execute(text("""
                INSERT INTO reports (file_name, file_path, file_type, template, created_by, role)
                VALUES (:file_name, :file_path, :file_type, :template, :created_by, :role)
            """), {
                "file_name": file_name,
                "file_path": file_path,
                "file_type": "pdf",
                "template": template,
                "created_by": 1,
                "role": "admin"
            })

            db.commit()

            return {
                "message": "PDF report saved",
                "file": file_name
            }

        except Exception as e:
            return {"error": str(e)}

    # -----------------------------
    # INVALID FORMAT
    # -----------------------------

    else:
        return {"error": "Invalid format"}
    



    
# in PostgreSQL

# CREATE TABLE reports (
# id SERIAL PRIMARY KEY,
# file_name TEXT,
# file_path TEXT,
# file_type TEXT,        -- csv / pdf
# template TEXT,
# created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
# created_by INT,
# role TEXT              -- admin / doctor
# );
