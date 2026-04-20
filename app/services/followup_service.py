from datetime import datetime, timedelta

from app.db.session import SessionLocal
from app.models.followup import FollowUp
from app.models.followup_template import FollowUpTemplate
from app.services.notification_service import schedule_reminder
from app.models.appointment import Appointment


def create_followup_from_template(patient, appointment_id):
    db = SessionLocal()

    try:
        # 🔴 STEP 1: Prevent duplicate follow-up
        existing = db.query(FollowUp).filter(
            FollowUp.appointment_id == appointment_id
        ).first()

        if existing:
            print("⚠️ Follow-up already exists for this appointment")
            return

        # 🔹 STEP 2: Extract condition
        if hasattr(patient, "conditions") and patient.conditions:
            condition = patient.conditions.split(",")[0].strip().lower()
        else:
            condition = "general"

        print("🔍 Patient condition:", condition)

        # 🔹 STEP 3: Fetch template
        template = db.query(FollowUpTemplate).filter(
            FollowUpTemplate.condition == condition
        ).first()

        # 🔹 STEP 4: Fallback template
        if not template:
            template = db.query(FollowUpTemplate).filter(
                FollowUpTemplate.condition == "general"
            ).first()

            if not template:
                print("❌ No template found")
                return

        print("✅ Template found:", template.name)

        # 🔹 STEP 5: Create follow-up
        followup_date = datetime.utcnow() + timedelta(days=template.days_after)

        followup = FollowUp(
            patient_id=patient.id,
            appointment_id=appointment_id,
            followup_date=followup_date,
            status="pending",
            message=template.message,
            template_id=template.id
        )

        db.add(followup)
        db.commit()
        db.refresh(followup)

        print("✅ Follow-up created")

        # 🔔 STEP 6: Schedule reminder
        reminder_time = followup_date - timedelta(days=1)

        schedule_reminder(
            patient_id=patient.id,
            message=f"Reminder: {template.message}",
            scheduled_time=reminder_time
        )

        # 📅 STEP 7: OPTIONAL - Auto-book appointment
        new_appointment = Appointment(
            patient_id=patient.id,
            appointment_date=followup_date.date(),
            appointment_time="10:00:00",
            status="Scheduled"
        )

        db.add(new_appointment)
        db.commit()

        print("📅 Follow-up appointment auto-booked")

    except Exception as e:
        print("❌ ERROR:", str(e))

    finally:
        db.close()