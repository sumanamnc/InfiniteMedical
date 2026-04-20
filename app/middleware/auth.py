from fastapi import Request
from jose import jwt
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

from app.db.session import SessionLocal
from app.models.user import User

SECRET_KEY = "super-secret-key"
ALGORITHM = "HS256"


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):

        request.state.user = None
        auth = request.headers.get("Authorization")

        if not auth or not auth.startswith("Bearer "):
            return await call_next(request)

        token = auth.split(" ", 1)[1]

        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            user_id = int(payload["sub"])
        except Exception as e:
            return JSONResponse(
                status_code=401,
                content={"detail": f"JWT error: {str(e)}"}
            )

        db = SessionLocal()
        try:
            user = db.query(User).filter(User.id == user_id).first()
        except Exception as e:
            return JSONResponse(
                status_code=500,
                content={"detail": f"DB error in middleware: {str(e)}"}
            )
        finally:
            db.close()

        if not user:
            return JSONResponse(status_code=401, content={"detail": "User not found"})

        request.state.user = {
            "id": user.id,
            "email": user.email,
            "role": user.role
        }

        return await call_next(request)