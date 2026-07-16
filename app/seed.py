from app.database import SessionLocal, init_db
from app.models import Clinic, Doctor, License


def seed():
    init_db()
    db = SessionLocal()
    try:
        if db.query(Clinic).first():
            print("Dữ liệu đã tồn tại, bỏ qua seed.")
            return

        noi_khoa = Clinic(clinic_name="Phòng khám Nội tổng quát", specialty="Nội khoa")
        ngoai_khoa = Clinic(clinic_name="Phòng khám Ngoại tổng quát", specialty="Ngoại khoa")
        db.add_all([noi_khoa, ngoai_khoa])
        db.commit()
        db.refresh(noi_khoa)
        db.refresh(ngoai_khoa)

        bs1 = Doctor(doctor_code="BS001", salary=18000000, clinic_id=noi_khoa.id)
        bs2 = Doctor(doctor_code="BS002", salary=20000000, clinic_id=ngoai_khoa.id)
        db.add_all([bs1, bs2])
        db.commit()
        db.refresh(bs1)
        db.refresh(bs2)

        cc1 = License(
            license_number="CCHN-000123",
            issue_by="Bộ Y tế",
            doctor_id=bs1.id,
        )
        db.add(cc1)
        db.commit()

        print("Seed dữ liệu mẫu thành công.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
