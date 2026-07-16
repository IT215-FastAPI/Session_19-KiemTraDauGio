from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import License


def delete_license(db: Session, license_id: int) -> bool:
    license_obj = db.query(License).filter(License.id == license_id).first()
    if not license_obj:
        return False

    try:
        db.delete(license_obj)
        db.commit()
        return True
    except IntegrityError:
        db.rollback()
        raise
