from typing import Optional

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.exceptions import ClinicNotFoundException
from app.response_utils import build_response
from app.schemas import (
    ClinicCreate,
    ClinicDetailResponse,
    ClinicListResponse,
    ClinicResponse,
)
from app.services import clinic as clinic_service

router = APIRouter(prefix="/clinics", tags=["Clinics"])


@router.post("", status_code=201)
def create_clinic(clinic_data: ClinicCreate, db: Session = Depends(get_db)):
    clinic = clinic_service.create_clinic(db, clinic_data)
    return build_response(
        status_code=201,
        message="Tạo phòng khám thành công",
        path="/clinics",
        data=ClinicResponse.model_validate(clinic),
    )


@router.get("")
def list_clinics(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    db: Session = Depends(get_db),
):
    items, total, total_pages = clinic_service.get_clinics(db, page, limit, search)
    result = ClinicListResponse(
        total=total,
        page=page,
        limit=limit,
        total_pages=total_pages,
        items=[ClinicResponse.model_validate(c) for c in items],
    )
    return build_response(
        status_code=200,
        message="Lấy danh sách phòng khám thành công",
        path="/clinics",
        data=result,
    )


@router.get("/{clinic_id}")
def get_clinic(clinic_id: int, db: Session = Depends(get_db)):
    clinic = clinic_service.get_clinic_by_id(db, clinic_id)
    if not clinic:
        raise ClinicNotFoundException(clinic_id)
    return build_response(
        status_code=200,
        message="Lấy chi tiết phòng khám thành công",
        path=f"/clinics/{clinic_id}",
        data=ClinicDetailResponse.model_validate(clinic),
    )
