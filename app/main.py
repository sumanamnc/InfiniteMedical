from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.followup import router as followup_router
from app.routes.monitoring import router as monitoring_router
from app.routes import health
from app.middleware.audit_middleware import AuditMiddleware

app = FastAPI(
    title="Mediflow API",
    version="1.0.0"
)

# CORS (React connection)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(AuditMiddleware)

# Routes
app.include_router(health.router)
app.include_router(monitoring_router)
app.include_router(followup_router)

@app.get("/")
def root():
    return {"message": "API running 🚀"}

