from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.exceptions import ClinicNotFoundException, DoctorNotFoundException
from app.response_utils import build_response
from app.schemas import DoctorCreate, DoctorResponse, DoctorUpdate
from app.services import clinic as clinic_service
from app.services import doctor as doctor_service

router = APIRouter(prefix="/doctors", tags=["Doctors"])


@router.post("", status_code=201)
def create_doctor(doctor_data: DoctorCreate, db: Session = Depends(get_db)):
    doctor = doctor_service.create_doctor(db, doctor_data)
    return build_response(
        status_code=201,
        message="Tạo bác sĩ thành công",
        path="/doctors",
        data=DoctorResponse.model_validate(doctor),
    )


@router.get("")
def list_doctors(
    clinic_id: Optional[int] = Query(None), db: Session = Depends(get_db)
):
    if clinic_id is not None:
        clinic = clinic_service.get_clinic_by_id(db, clinic_id)
        if not clinic:
            raise ClinicNotFoundException(clinic_id)
        doctors = doctor_service.get_doctors_by_clinic(db, clinic_id)
    else:
        doctors = doctor_service.get_all_doctors(db)

    return build_response(
        status_code=200,
        message="Lấy danh sách bác sĩ thành công",
        path="/doctors",
        data=[DoctorResponse.model_validate(d) for d in doctors],
    )


@router.get("/{doctor_id}")
def get_doctor(doctor_id: int, db: Session = Depends(get_db)):
    doctor = doctor_service.get_doctor_by_id(db, doctor_id)
    if not doctor:
        raise DoctorNotFoundException(doctor_id)
    return build_response(
        status_code=200,
        message="Lấy chi tiết bác sĩ thành công",
        path=f"/doctors/{doctor_id}",
        data=DoctorResponse.model_validate(doctor),
    )


@router.patch("/{doctor_id}")
def update_doctor(
    doctor_id: int, doctor_update: DoctorUpdate, db: Session = Depends(get_db)
):
    doctor = doctor_service.update_doctor(db, doctor_id, doctor_update)
    if not doctor:
        raise DoctorNotFoundException(doctor_id)
    return build_response(
        status_code=200,
        message="Cập nhật bác sĩ thành công",
        path=f"/doctors/{doctor_id}",
        data=DoctorResponse.model_validate(doctor),
    )
