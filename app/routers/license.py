from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.exceptions import LicenseNotFoundException
from app.response_utils import build_response
from app.services import license as license_service

router = APIRouter(prefix="/licenses", tags=["Licenses"])


@router.delete("/{license_id}")
def delete_license(license_id: int, db: Session = Depends(get_db)):
    deleted = license_service.delete_license(db, license_id)
    if not deleted:
        raise LicenseNotFoundException(license_id)
    return build_response(
        status_code=200,
        message="Deleted",
        path=f"/licenses/{license_id}",
        data={"message": "Deleted"},
    )
