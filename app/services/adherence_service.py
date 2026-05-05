from datetime import datetime
from app.db.session import SessionLocal
from app.models.followup import FollowUpTemplate
from app.services.notification_service import send_reminder


def check_followup_adherence():
    print("\n🔄 Scheduler running...")

    db = SessionLocal()

    try:
        followups = db.query(FollowUp).all()
        print("Total followups:", len(followups))

        current_time = datetime.utcnow()

        for f in followups:
            print("Checking:", f.id, f.followup_date)

            if not f.followup_date:
                continue

            # ✅ FIX timezone issue
            followup_time = f.followup_date
            if followup_time.tzinfo is not None:
                followup_time = followup_time.replace(tzinfo=None)

            # 🔴 OVERDUE CONDITION
            if followup_time < current_time and f.status != "completed":

                print(f"⚠️ Overdue follow-up for patient {f.patient_id}")

                # 🔔 SEND REMINDER
                send_reminder(f)

                # ✅ UPDATE reminder_count (SAFE WAY)
                f.reminder_count = (f.reminder_count or 0) + 1

                print("Updated reminder_count:", f.reminder_count)

                # 🚨 ESCALATION LOGIC
                if f.reminder_count == 1:
                    print("🔔 Gentle Reminder")
                elif f.reminder_count == 2:
                    print("⚠️ Urgent Reminder")
                elif f.reminder_count >= 3:
                    print("🚨 Final Reminder")
                    f.status = "missed"

        db.commit()
        print("✅ DB COMMITTED")

    except Exception as e:
        print("❌ ERROR:", e)
        db.rollback()

    finally:
        db.close()