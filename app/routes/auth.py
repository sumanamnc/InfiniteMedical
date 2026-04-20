from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm

from app.dependencies.jwt import create_access_token

router = APIRouter(tags=["Auth"])


@router.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):

    username = form_data.username
    password = form_data.password

    # Dummy login
    if username != "admin" or password != "admin":
        raise HTTPException(status_code=401, detail="Invalid credentials")

    role = "ADMIN"

    token = create_access_token({"sub": username, "role": role})

    return {
        "access_token": token,
        "token_type": "bearer"
    }
