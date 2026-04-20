from fastapi import Depends, HTTPException
from app.dependencies.auth import get_current_user


def require_role(allowed_roles: list):
    def checker(user=Depends(get_current_user)):
        if user["role"] not in allowed_roles:
            raise HTTPException(
                status_code=403,
                detail="Not enough permissions"
            )
        return user

    return checker
