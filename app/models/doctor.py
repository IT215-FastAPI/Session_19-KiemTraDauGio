from typing import TYPE_CHECKING, Optional

from sqlalchemy import Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base

if TYPE_CHECKING:
    from app.models.clinic import Clinic
    from app.models.license import License


class Doctor(Base):
    __tablename__ = "doctors"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    doctor_code: Mapped[str] = mapped_column(
        String(20), nullable=False, unique=True
    )
    salary: Mapped[float] = mapped_column(Float, nullable=False)
    clinic_id: Mapped[int] = mapped_column(
        ForeignKey("clinics.id"), nullable=False
    )

    clinic: Mapped["Clinic"] = relationship("Clinic", back_populates="doctors")
    license: Mapped[Optional["License"]] = relationship(
        "License", uselist=False, back_populates="doctor"
    )
