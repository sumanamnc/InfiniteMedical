from twilio.rest import Client
from app.core.config import TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE

client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

def send_sms(to_phone: str, message: str):
    try:
        sms = client.messages.create(
            body=message,
            from_=TWILIO_PHONE,
            to=to_phone
        )

        print("✅ SMS Sent Successfully")
        print("SID:", sms.sid)
        print("Status:", sms.status)

        return {"status": "sent", "sid": sms.sid}

    except Exception as e:
        print("❌ SMS Failed:", str(e))
        return {"status": "failed", "error": str(e)}
