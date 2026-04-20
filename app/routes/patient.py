from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.patient import PatientCreate, PatientResponse, PatientUpdate
from app.services.patient_service import (
    create_patient,
    get_patient,
    get_patients,
    update_patient,
    delete_patient
)
from app.db.deps import get_db

router = APIRouter(prefix="/patients", tags=["Patients"])


@router.post("/", response_model=PatientResponse)
def create(db: Session = Depends(get_db), patient: PatientCreate = None):
    return create_patient(db, patient)


@router.get("/", response_model=list[PatientResponse])
def read_all(db: Session = Depends(get_db)):
    return get_patients(db)


@router.get("/{patient_id}", response_model=PatientResponse)
def read_one(patient_id: int, db: Session = Depends(get_db)):
    patient = get_patient(db, patient_id)
    if not patient:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patient


@router.put("/{patient_id}", response_model=PatientResponse)
def update(patient_id: int, patient: PatientUpdate, db: Session = Depends(get_db)):
    updated = update_patient(db, patient_id, patient)
    if not updated:
        raise HTTPException(status_code=404, detail="Patient not found")
    return updated


@router.delete("/{patient_id}")
def delete(patient_id: int, db: Session = Depends(get_db)):
    deleted = delete_patient(db, patient_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Patient not found")
    return {"message": "Patient deleted successfully"}