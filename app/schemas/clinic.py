from typing import List

from pydantic import BaseModel


class ClinicCreate(BaseModel):
    clinic_name: str
    specialty: str


class ClinicResponse(BaseModel):
    id: int
    clinic_name: str
    specialty: str

    model_config = {"from_attributes": True}


class ClinicListResponse(BaseModel):
    total: int
    page: int
    limit: int
    total_pages: int
    items: List[ClinicResponse]

    model_config = {"from_attributes": True}
