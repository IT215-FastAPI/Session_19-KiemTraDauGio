from pydantic import BaseModel


class LicenseResponse(BaseModel):
    id: int
    license_number: str
    issue_by: str
    doctor_id: int

    model_config = {"from_attributes": True}
