from datetime import datetime, timedelta
from jose import jwt

# ✅ Hardcode for now (later move to .env)
SECRET_KEY = "super-secret-key"
ALGORITHM = "HS256"


def create_access_token(data: dict, expires_delta: int = 60):
    payload = data.copy()

    expire = datetime.utcnow() + timedelta(minutes=expires_delta)
    payload.update({"exp": expire})

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token