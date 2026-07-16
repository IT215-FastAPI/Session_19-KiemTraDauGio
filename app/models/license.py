from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.doctor import Doctor


class License(Base):
    __tablename__ = "licenses"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    license_number: Mapped[str] = mapped_column(
        String(30), nullable=False, unique=True
    )
    issue_by: Mapped[str] = mapped_column(String(100), nullable=False)
    doctor_id: Mapped[int] = mapped_column(
        ForeignKey("doctors.id"), unique=True, nullable=False
    )

    doctor: Mapped["Doctor"] = relationship("Doctor", back_populates="license")
