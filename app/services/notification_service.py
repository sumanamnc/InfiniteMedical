def send_reminder(followup):
    print("\n🔔 REMINDER SENT")
    print(f"Patient ID: {followup.patient_id}")
    print(f"Follow-up ID: {followup.id}")
    print(f"Message: {followup.message}")
    print("----------------------------------\n")

