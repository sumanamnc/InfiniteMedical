import resend
from app.core.config import RESEND_API_KEY, EMAIL_FROM

resend.api_key = RESEND_API_KEY

def send_email(to_email, subject, html_content):
    try:
        response = resend.Emails.send({
            "from": EMAIL_FROM,
            "to": to_email,
            "subject": subject,
            "html": html_content
        })

        print("📩 Resend Response:", response)

        return {"status": "sent", "response": response}

    except Exception as e:
        print("❌ Email Failed:", str(e))
        return {"status": "failed", "error": str(e)}