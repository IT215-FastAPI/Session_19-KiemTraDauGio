from typing import List

from app.schemas.clinic import ClinicCreate, ClinicListResponse, ClinicResponse
from app.schemas.doctor import DoctorCreate, DoctorResponse, DoctorUpdate
from app.schemas.license import LicenseResponse


class ClinicDetailResponse(ClinicResponse):
    doctors: List[DoctorResponse] = []

    model_config = {"from_attributes": True}


__all__ = [
    "ClinicCreate",
    "ClinicResponse",
    "ClinicListResponse",
    "ClinicDetailResponse",
    "DoctorCreate",
    "DoctorUpdate",
    "DoctorResponse",
    "LicenseResponse",
]
