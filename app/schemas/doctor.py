from typing import Optional

from pydantic import BaseModel

from app.schemas.clinic import ClinicResponse
from app.schemas.license import LicenseResponse


class DoctorCreate(BaseModel):
    doctor_code: str
    salary: float
    clinic_id: int


class DoctorUpdate(BaseModel):
    doctor_code: Optional[str] = None
    salary: Optional[float] = None
    clinic_id: Optional[int] = None


class DoctorResponse(BaseModel):
    id: int
    doctor_code: str
    salary: float
    clinic: ClinicResponse
    license: Optional[LicenseResponse] = None

    model_config = {"from_attributes": True}
