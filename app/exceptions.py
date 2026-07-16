class AppException(Exception):
    """Lớp exception nghiệp vụ gốc, mọi exception tùy chỉnh kế thừa từ đây."""

    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class ClinicNotFoundException(AppException):
    def __init__(self, clinic_id: int):
        super().__init__(f"Không tìm thấy phòng khám với id={clinic_id}", 404)


class ClinicIdNotExistException(AppException):
    def __init__(self, clinic_id: int):
        super().__init__(f"clinic_id={clinic_id} không tồn tại", 400)


class DoctorNotFoundException(AppException):
    def __init__(self, doctor_id: int):
        super().__init__(f"Không tìm thấy bác sĩ với id={doctor_id}", 404)


class DoctorCodeExistsException(AppException):
    def __init__(self, doctor_code: str):
        super().__init__(f"Mã bác sĩ '{doctor_code}' đã tồn tại", 409)


class LicenseNotFoundException(AppException):
    def __init__(self, license_id: int):
        super().__init__(f"Không tìm thấy chứng chỉ với id={license_id}", 404)
