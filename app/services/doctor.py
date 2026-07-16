from typing import List, Optional

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.exceptions import ClinicIdNotExistException, DoctorCodeExistsException
from app.models import Doctor
from app.schemas import DoctorCreate, DoctorUpdate
from app.services.clinic import get_clinic_by_id


def create_doctor(db: Session, doctor_data: DoctorCreate) -> Doctor:
    clinic = get_clinic_by_id(db, doctor_data.clinic_id)
    if not clinic:
        raise ClinicIdNotExistException(doctor_data.clinic_id)

    existed = (
        db.query(Doctor)
        .filter(Doctor.doctor_code == doctor_data.doctor_code)
        .first()
    )
    if existed:
        raise DoctorCodeExistsException(doctor_data.doctor_code)

    doctor = Doctor(
        doctor_code=doctor_data.doctor_code,
        salary=doctor_data.salary,
        clinic_id=doctor_data.clinic_id,
    )
    try:
        db.add(doctor)
        db.commit()
        db.refresh(doctor)
        return doctor
    except IntegrityError:
        db.rollback()
        raise


def get_doctor_by_id(db: Session, doctor_id: int) -> Optional[Doctor]:
    return db.query(Doctor).filter(Doctor.id == doctor_id).first()


def get_doctors_by_clinic(db: Session, clinic_id: int) -> List[Doctor]:
    return db.query(Doctor).filter(Doctor.clinic_id == clinic_id).all()


def get_all_doctors(db: Session) -> List[Doctor]:
    return db.query(Doctor).all()


def update_doctor(
    db: Session, doctor_id: int, doctor_update: DoctorUpdate
) -> Optional[Doctor]:
    doctor = get_doctor_by_id(db, doctor_id)
    if not doctor:
        return None

    update_data = doctor_update.model_dump(exclude_unset=True)

    if "clinic_id" in update_data:
        clinic = get_clinic_by_id(db, update_data["clinic_id"])
        if not clinic:
            raise ClinicIdNotExistException(update_data["clinic_id"])

    if "doctor_code" in update_data:
        existed = (
            db.query(Doctor)
            .filter(
                Doctor.doctor_code == update_data["doctor_code"],
                Doctor.id != doctor_id,
            )
            .first()
        )
        if existed:
            raise DoctorCodeExistsException(update_data["doctor_code"])

    for field, value in update_data.items():
        setattr(doctor, field, value)

    try:
        db.commit()
        db.refresh(doctor)
        return doctor
    except IntegrityError:
        db.rollback()
        raise
