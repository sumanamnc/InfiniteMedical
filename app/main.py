
from fastapi import FastAPI

from app.routes.followup import router as followup_router
from app.core.scheduler import start_scheduler
from app.routes import monitoring
from app.middleware.audit_middleware import AuditMiddleware

app = FastAPI(
    title="Mediflow API",
    description="MCP-based Healthcare Workflow Orchestration System for managing follow-ups, reminders, and monitoring patient adherence.",
    version="1.0.0",
    contact={
        "name": "Mediflow Team",
        "email": "support@mediflow.com",
    },
)

# ✅ include routes with tags
app.include_router(followup_router, tags=["Follow-Up Management"])
app.include_router(monitoring.router, prefix="/monitor", tags=["Monitoring"])

# ✅ middleware
app.add_middleware(AuditMiddleware)

# ✅ (OPTIONAL - enable later)
# @app.on_event("startup")
# def startup_event():
#     start_scheduler()