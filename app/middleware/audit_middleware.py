
from starlette.middleware.base import BaseHTTPMiddleware
from app.db.session import SessionLocal
from app.models.audit_log import AuditLog


class AuditMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        response = await call_next(request)

        db = SessionLocal()
        try:
            log = AuditLog(
                user_id=None,
                action="API_CALL",
                endpoint=str(request.url.path),
                method=request.method,
                ip_address=request.client.host
            )
            db.add(log)
            db.commit()
        finally:
            db.close()

        return response

