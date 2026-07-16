import math
from typing import List, Optional, Tuple

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import Clinic
from app.schemas import ClinicCreate


def create_clinic(db: Session, clinic_data: ClinicCreate) -> Clinic:
    clinic = Clinic(
        clinic_name=clinic_data.clinic_name,
        specialty=clinic_data.specialty,
    )
    try:
        db.add(clinic)
        db.commit()
        db.refresh(clinic)
        return clinic
    except IntegrityError:
        db.rollback()
        raise


def get_clinic_by_id(db: Session, clinic_id: int) -> Optional[Clinic]:
    return db.query(Clinic).filter(Clinic.id == clinic_id).first()


def get_clinics(
    db: Session, page: int = 1, limit: int = 10, search: Optional[str] = None
) -> Tuple[List[Clinic], int, int]:
    query = db.query(Clinic)
    if search:
        query = query.filter(Clinic.clinic_name.like(f"%{search}%"))

    total = query.count()
    total_pages = math.ceil(total / limit) if limit > 0 else 0

    offset = (page - 1) * limit
    items = query.offset(offset).limit(limit).all()

    return items, total, total_pages
