from fastapi import APIRouter, Depends
from app.dependencies.role import require_role

router = APIRouter()


@router.get("/admin")
def admin_route(
    _: None = Depends(require_role(["ADMIN"]))
):
    return {"message": "Welcome ADMIN"}


@router.get("/doctor")
def doctor_route(
    _: None = Depends(require_role(["DOCTOR", "ADMIN"]))
):
    return {"message": "Welcome DOCTOR"}


@router.get("/patient")
def patient_route(
    _: None = Depends(require_role(["PATIENT", "DOCTOR", "ADMIN"]))
):
    return {"message": "Welcome PATIENT"}