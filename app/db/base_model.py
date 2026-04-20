
from app.db.base import Base

# import all models here
from app.models.followup import FollowUp
from app.models.followup_template import FollowUpTemplate

app/main.py

from fastapi import FastAPI
from app.routes import appointment
from app.routes import followup_template
from app.db import base_model  # important

app = FastAPI()

app.include_router(appointment.router)
app.include_router(followup_template.router)


# in http://127.0.0.1:8000/docs

# give appointment _id
# to check

# in SQL:: SELECT * FROM followups;

