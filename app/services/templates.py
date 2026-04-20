def confirmation_template(patient, doctor, date):
    return f"""
    <h2>Appointment Confirmed</h2>
    <p>Hello {patient},</p>
    <p>Your appointment with Dr. {doctor} is confirmed on <b>{date}</b>.</p>
    """


def reminder_template(patient, doctor, date):
    nice_date = date.strftime("%d %b %Y at %I:%M %p IST")

    return f"""
    <h2>Appointment Reminder</h2>
    <p>Hi {patient},</p>
    <p>This is a reminder for your appointment with Dr. {doctor} on <b>{nice_date}</b>.</p>
    """


def cancellation_template(patient, doctor, date):
    nice_date = date.strftime("%d %b %Y at %I:%M %p IST")

    return f"""
    <h2>Appointment Cancelled</h2>
    <p>Hello {patient},</p>
    <p>Your appointment with Dr. {doctor} scheduled on <b>{nice_date}</b> has been cancelled.</p>
    """