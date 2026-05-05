from apscheduler.schedulers.background import BackgroundScheduler
from app.services.adherence_service import check_followup_adherence

scheduler = BackgroundScheduler()


def start_scheduler():
    """Start scheduler and add adherence tracking job"""

    if not scheduler.running:
        print("🚀 Adding adherence job...")

        scheduler.add_job(
            check_followup_adherence,
            "interval",
            seconds=10   # 🔥 FAST TESTING
        )

        #scheduler.start()
        print("✅ Scheduler started")
